import json
import re
import threading
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any, Dict, List, Optional

from PaperFetcher.config import (
    DEFAULT_BIB_DIR,
    DEFAULT_MANIFEST_FILE,
    DEFAULT_OUTPUT_DIR,
    DEFAULT_RATE_LIMIT,
    DEFAULT_TIMEOUT,
    DEFAULT_WORKERS,
)
from PaperFetcher.downloader import StreamDownloader
from PaperFetcher.logger import write_log
from PaperFetcher.models.LogLevel import LogLevel
from PaperFetcher.models.PaperRecord import PaperRecord
from PaperFetcher.models.Task import Task
from PaperFetcher.providers.registry import ProviderRegistry


class TokenBucketRateLimiter:
    """Thread-safe rate limiter implementing the token bucket algorithm."""

    def __init__(self, rate: float = DEFAULT_RATE_LIMIT, capacity: Optional[float] = None):
        self.rate = max(0.1, float(rate))
        self.capacity = float(capacity) if capacity else self.rate
        self.tokens = self.capacity
        self.last_check = time.monotonic()
        self.lock = threading.Lock()

    def acquire(self, tokens: float = 1.0) -> None:
        while True:
            with self.lock:
                now = time.monotonic()
                elapsed = now - self.last_check
                self.last_check = now
                self.tokens = min(self.capacity, self.tokens + elapsed * self.rate)

                if self.tokens >= tokens:
                    self.tokens -= tokens
                    return

                sleep_time = (tokens - self.tokens) / self.rate
            time.sleep(sleep_time)


@dataclass
class TaskResult:
    task_type: str
    task_value: str
    status: str  # SUCCESS, NO_PDF, NOT_FOUND, FAILED, SKIPPED
    cite_key: Optional[str] = None
    title: Optional[str] = None
    pdf_path: Optional[str] = None
    bib_path: Optional[str] = None
    pdf_url: Optional[str] = None
    landing_page_url: Optional[str] = None
    message: Optional[str] = None


class FetchEngine:
    def __init__(
        self,
        output_dir: Path = DEFAULT_OUTPUT_DIR,
        bib_dir: Path = DEFAULT_BIB_DIR,
        manifest_file: Path = DEFAULT_MANIFEST_FILE,
        workers: int = DEFAULT_WORKERS,
        rate_limit: float = DEFAULT_RATE_LIMIT,
        timeout: int = DEFAULT_TIMEOUT,
        force: bool = False,
    ):
        self.output_dir = Path(output_dir)
        self.bib_dir = Path(bib_dir)
        self.manifest_file = Path(manifest_file)
        self.workers = max(1, workers)
        self.force = force
        self.rate_limiter = TokenBucketRateLimiter(rate=rate_limit)
        self.downloader = StreamDownloader(timeout=timeout)
        self.combined_bib_path = self.bib_dir / "references.bib"

        # Thread-safe file append lock
        self._bib_lock = threading.Lock()

    def _sanitize_filename(self, name: str) -> str:
        clean = re.sub(r'[\\/*?:"<>|]', "", name).strip()
        clean = re.sub(r"\s+", "_", clean)
        return clean[:120] if clean else "paper"

    def process_task(
        self,
        task: Task,
        provider_name: Optional[str] = None,
        query_limit: int = 1
    ) -> List[TaskResult]:
        """Process a single task (search metadata, generate bib, download PDF)."""
        self.rate_limiter.acquire()
        write_log(LogLevel.INFO, f"Processing [{task.input_type.name}]: {task.value}")

        try:
            records: List[PaperRecord] = ProviderRegistry.resolve(
                task=task,
                provider_name=provider_name,
                limit=query_limit
            )
        except Exception as e:
            write_log(LogLevel.ERROR, f"Error querying provider for {task.value}: {e}")
            return [
                TaskResult(
                    task_type=task.input_type.name,
                    task_value=task.value,
                    status="FAILED",
                    message=str(e),
                )
            ]

        if not records:
            write_log(LogLevel.WARNING, f"No metadata found for {task.value}")
            return [
                TaskResult(
                    task_type=task.input_type.name,
                    task_value=task.value,
                    status="NOT_FOUND",
                    message="Metadata not found across providers",
                )
            ]

        results: List[TaskResult] = []

        for record in records:
            cite_key = record.cite_key
            sanitized_name = self._sanitize_filename(f"{cite_key}_{record.title[:40]}")
            
            # 1. Save BibTeX entry
            bib_filepath = self.bib_dir / f"{cite_key}.bib"
            try:
                record.bib.save(bib_filepath)
                with self._bib_lock:
                    record.bib.append_to(self.combined_bib_path)
            except Exception as e:
                write_log(LogLevel.WARNING, f"Failed saving BibTeX for {cite_key}: {e}")

            # 2. Handle PDF Download
            pdf_path_str: Optional[str] = None
            pdf_url = record.pdf_url
            status = "NO_PDF"
            msg = None

            if pdf_url:
                target_pdf = self.output_dir / f"{sanitized_name}.pdf"
                success, download_info = self.downloader.download(
                    url=pdf_url,
                    target_path=target_pdf,
                    force=self.force
                )
                if success:
                    status = "SUCCESS" if "Already exists" not in download_info else "SKIPPED"
                    pdf_path_str = str(target_pdf)
                    msg = download_info
                else:
                    status = "FAILED"
                    msg = f"PDF download failed: {download_info}"
            else:
                msg = f"No direct PDF available in OpenAlex (landing: {record.landing_page_url})"
                write_log(LogLevel.INFO, f"{cite_key}: {msg}")

            results.append(
                TaskResult(
                    task_type=task.input_type.name,
                    task_value=task.value,
                    status=status,
                    cite_key=cite_key,
                    title=record.title,
                    pdf_path=pdf_path_str,
                    bib_path=str(bib_filepath),
                    pdf_url=pdf_url,
                    landing_page_url=record.landing_page_url,
                    message=msg,
                )
            )

        return results

    def run_batch(
        self,
        tasks: List[Task],
        provider_name: Optional[str] = None,
        query_limit: int = 1
    ) -> Dict[str, Any]:
        """Run batch processing of tasks concurrently."""
        self.output_dir.mkdir(parents=True, exist_ok=True)
        self.bib_dir.mkdir(parents=True, exist_ok=True)
        self.manifest_file.parent.mkdir(parents=True, exist_ok=True)

        start_time = time.time()
        all_results: List[TaskResult] = []

        write_log(LogLevel.INFO, f"Starting batch of {len(tasks)} tasks with {self.workers} workers...")

        with ThreadPoolExecutor(max_workers=self.workers) as executor:
            future_to_task = {
                executor.submit(
                    self.process_task, task, provider_name, query_limit
                ): task
                for task in tasks
            }

            for future in as_completed(future_to_task):
                task = future_to_task[future]
                try:
                    res_list = future.result()
                    all_results.extend(res_list)
                except Exception as exc:
                    write_log(LogLevel.ERROR, f"Task {task.value} generated an exception: {exc}")
                    all_results.append(
                        TaskResult(
                            task_type=task.input_type.name,
                            task_value=task.value,
                            status="FAILED",
                            message=str(exc),
                        )
                    )

        duration = round(time.time() - start_time, 2)
        summary = {
            "total_tasks": len(tasks),
            "total_records": len(all_results),
            "success": sum(1 for r in all_results if r.status == "SUCCESS"),
            "skipped": sum(1 for r in all_results if r.status == "SKIPPED"),
            "no_pdf": sum(1 for r in all_results if r.status == "NO_PDF"),
            "not_found": sum(1 for r in all_results if r.status == "NOT_FOUND"),
            "failed": sum(1 for r in all_results if r.status == "FAILED"),
            "duration_seconds": duration,
        }

        # Save manifest
        manifest_data = {
            "summary": summary,
            "results": [asdict(r) for r in all_results],
        }
        with open(self.manifest_file, "w", encoding="utf-8") as f:
            json.dump(manifest_data, f, indent=2, ensure_ascii=False)

        write_log(LogLevel.INFO, f"Batch completed in {duration}s. Manifest written to {self.manifest_file}")
        return manifest_data
