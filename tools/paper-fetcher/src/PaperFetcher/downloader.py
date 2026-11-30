from pathlib import Path
from typing import Optional, Tuple
import urllib3
from urllib3.util import Retry
from PaperFetcher.logger import write_log
from PaperFetcher.models.LogLevel import LogLevel


class StreamDownloader:
    PDF_MAGIC_BYTES = b"%PDF-"

    def __init__(self, timeout: int = 30, chunk_size: int = 65536):
        self.chunk_size = chunk_size
        self.timeout = timeout
        retries = Retry(
            total=3,
            backoff_factor=1.0,
            status_forcelist=[500, 502, 503, 504],
            raise_on_status=False
        )
        self.http = urllib3.PoolManager(
            retries=retries,
            timeout=urllib3.Timeout(connect=10.0, read=float(timeout))
        )

    def _get_header_candidates(self) -> list:
        return [
            # 1. Honest academic research user-agent (widely accepted by institutional repos)
            {
                "User-Agent": "PaperFetcher/0.1.0 (academic-research; mailto:researcher@example.org)",
                "Accept": "*/*",
            },
            # 2. Modern browser user-agent
            {
                "User-Agent": (
                    "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:126.0) "
                    "Gecko/20100101 Firefox/126.0"
                ),
                "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,application/pdf,*/*;q=0.8",
            },
            # 3. Minimal headers (python/urllib default)
            {
                "Accept": "*/*",
            }
        ]

    @classmethod
    def is_valid_pdf_file(cls, filepath: Path) -> bool:
        """Check if file exists, is non-empty, and starts with %PDF- magic bytes."""
        if not filepath.is_file() or filepath.stat().st_size < 100:
            return False
        try:
            with open(filepath, "rb") as f:
                header = f.read(10)
                return cls.PDF_MAGIC_BYTES in header
        except Exception:
            return False

    def download(
        self,
        url: str,
        target_path: Path,
        force: bool = False
    ) -> Tuple[bool, str]:
        """
        Stream download PDF to target_path with atomic rename and fallback headers.
        Returns (success: bool, info_or_error_msg: str).
        """
        target_path.parent.mkdir(parents=True, exist_ok=True)

        if not force and self.is_valid_pdf_file(target_path):
            return True, f"Already exists: {target_path.name}"

        part_path = target_path.with_suffix(f"{target_path.suffix}.part")
        last_error = "Unknown error"

        for headers in self._get_header_candidates():
            try:
                write_log(LogLevel.INFO, f"Downloading PDF from {url} to {target_path.name}")
                resp = self.http.request(
                    "GET",
                    url,
                    headers=headers,
                    decode_content=True,
                    preload_content=False,
                    redirect=True
                )

                if resp.status not in (200, 206):
                    last_error = f"HTTP status {resp.status}"
                    resp.release_conn()
                    # If 403 or 401, try next candidate header
                    if resp.status in (401, 403):
                        continue
                    return False, last_error

                total_bytes = 0
                is_valid_pdf = False

                with open(part_path, "wb") as f:
                    first_chunk = True
                    while True:
                        chunk = resp.read(self.chunk_size)
                        if not chunk:
                            break
                        if first_chunk:
                            first_chunk = False
                            if self.PDF_MAGIC_BYTES in chunk[:32]:
                                is_valid_pdf = True
                        f.write(chunk)
                        total_bytes += len(chunk)

                resp.release_conn()

                if not is_valid_pdf:
                    if part_path.exists():
                        part_path.unlink()
                    last_error = "Downloaded content does not start with %PDF- header"
                    continue

                if total_bytes < 100:
                    if part_path.exists():
                        part_path.unlink()
                    last_error = f"File too small ({total_bytes} bytes)"
                    continue

                # Atomically replace final file
                if target_path.exists():
                    target_path.unlink()
                part_path.rename(target_path)

                write_log(LogLevel.INFO, f"Successfully saved {target_path.name} ({total_bytes} bytes)")
                return True, str(target_path)

            except Exception as e:
                if part_path.exists():
                    try:
                        part_path.unlink()
                    except Exception:
                        pass
                last_error = str(e)
                write_log(LogLevel.WARNING, f"Attempt with headers failed for {url}: {e}")

        return False, f"All download attempts failed: {last_error}"
