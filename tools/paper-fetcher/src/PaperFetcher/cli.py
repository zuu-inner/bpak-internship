import argparse
import sys
from pathlib import Path
from typing import List

import PaperFetcher.config as config
from PaperFetcher.config import (
    DEFAULT_BIB_DIR,
    DEFAULT_MANIFEST_FILE,
    DEFAULT_OUTPUT_DIR,
    DEFAULT_RATE_LIMIT,
    DEFAULT_TIMEOUT,
    DEFAULT_WORKERS,
)
from PaperFetcher.engine import FetchEngine
from PaperFetcher.logger import write_log
from PaperFetcher.models.LogLevel import LogLevel
from PaperFetcher.models.Task import InputType, Task
from PaperFetcher.providers.registry import ProviderRegistry


def parse_args(argv: List[str] = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        prog="paper-fetcher",
        description="Scalable and extensible research paper search, BibTeX generator, and PDF downloader.",
    )

    parser.add_argument(
        "inputs",
        nargs="*",
        help="Input files (JSON queues), directories containing JSON queues, DOIs, or queries.",
    )
    parser.add_argument(
        "--doi",
        type=str,
        help="Direct DOI to fetch (e.g. 10.1016/j.is.2025.102537)",
    )
    parser.add_argument(
        "--doi-url",
        type=str,
        help="Direct DOI URL to fetch (e.g. https://doi.org/10.1016/j.is.2025.102537)",
    )
    parser.add_argument(
        "--query",
        type=str,
        help="Search query to execute against provider(s)",
    )
    parser.add_argument(
        "--query-limit",
        type=int,
        default=1,
        help="Maximum papers to download per search query (default: 1)",
    )
    parser.add_argument(
        "--out-dir",
        type=Path,
        default=DEFAULT_OUTPUT_DIR,
        help=f"Directory to save PDF papers (default: {DEFAULT_OUTPUT_DIR})",
    )
    parser.add_argument(
        "--bib-dir",
        type=Path,
        default=DEFAULT_BIB_DIR,
        help=f"Directory to save BibTeX entries (default: {DEFAULT_BIB_DIR})",
    )
    parser.add_argument(
        "--manifest",
        type=Path,
        default=DEFAULT_MANIFEST_FILE,
        help=f"Path to write download manifest report (default: {DEFAULT_MANIFEST_FILE})",
    )
    parser.add_argument(
        "-j", "--workers",
        type=int,
        default=DEFAULT_WORKERS,
        help=f"Number of concurrent worker threads (default: {DEFAULT_WORKERS})",
    )
    parser.add_argument(
        "--rate-limit",
        type=float,
        default=DEFAULT_RATE_LIMIT,
        help=f"Maximum requests per second across all workers (default: {DEFAULT_RATE_LIMIT})",
    )
    parser.add_argument(
        "--timeout",
        type=int,
        default=DEFAULT_TIMEOUT,
        help=f"Request timeout in seconds (default: {DEFAULT_TIMEOUT})",
    )
    parser.add_argument(
        "--provider",
        type=str,
        default="all",
        help="Specify provider to use (default: 'all', or e.g. 'openalex')",
    )
    parser.add_argument(
        "--list-providers",
        action="store_true",
        help="List all registered providers and exit",
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="Force re-download even if valid PDF already exists",
    )
    parser.add_argument(
        "-v", "--verbose",
        action="store_true",
        help="Enable verbose logging output to console",
    )

    return parser.parse_args(argv)


def collect_tasks(args: argparse.Namespace) -> List[Task]:
    tasks: List[Task] = []
    seen = set()

    def add_task(t: Task):
        key = (t.input_type, t.value)
        if key not in seen:
            seen.add(key)
            tasks.append(t)

    # 1. Direct flags
    if args.doi:
        add_task(Task(input_type=InputType.DOI, value=args.doi.strip()))
    if args.doi_url:
        add_task(Task(input_type=InputType.DOI_URL, value=args.doi_url.strip()))
    if args.query:
        add_task(Task(input_type=InputType.SEARCH_QUERY, value=args.query.strip()))

    # 2. Positional inputs
    for item_str in args.inputs:
        path = Path(item_str)
        if path.is_file():
            if path.suffix.lower() == ".json":
                for t in Task.import_from_json(path):
                    add_task(t)
            else:
                write_log(LogLevel.WARNING, f"Skipping non-JSON file: {path}")
        elif path.is_dir():
            for json_file in sorted(path.glob("*.json")):
                for t in Task.import_from_json(json_file):
                    add_task(t)
        else:
            # Check if it looks like a DOI URL or DOI
            val = item_str.strip()
            if val.startswith("http://") or val.startswith("https://doi.org/"):
                add_task(Task(input_type=InputType.DOI_URL, value=val))
            elif val.startswith("10.") and "/" in val:
                add_task(Task(input_type=InputType.DOI, value=val))
            else:
                # Treat as query
                add_task(Task(input_type=InputType.SEARCH_QUERY, value=val))

    return tasks


def main(argv: List[str] = None) -> int:
    args = parse_args(argv)

    if args.verbose:
        config.VERBOSE = True

    if args.list_providers:
        providers = ProviderRegistry.list_providers()
        print(f"Registered Providers: {', '.join(providers)}")
        return 0

    tasks = collect_tasks(args)

    if not tasks:
        print("No tasks provided. Use 'paper-fetcher --help' for usage instructions.")
        return 1

    print(f"=== Paper Fetcher ===")
    print(f"Total Tasks: {len(tasks)}")
    print(f"Output PDFs: {args.out_dir}")
    print(f"Output Bib:  {args.bib_dir}")
    print(f"Workers:     {args.workers} | Rate Limit: {args.rate_limit} req/s")
    print(f"Provider:    {args.provider}")
    print("=" * 21)

    engine = FetchEngine(
        output_dir=args.out_dir,
        bib_dir=args.bib_dir,
        manifest_file=args.manifest,
        workers=args.workers,
        rate_limit=args.rate_limit,
        timeout=args.timeout,
        force=args.force,
    )

    manifest = engine.run_batch(
        tasks=tasks,
        provider_name=args.provider,
        query_limit=args.query_limit,
    )

    summary = manifest.get("summary", {})
    print("\n=== Execution Summary ===")
    print(f"Total tasks processed: {summary.get('total_tasks', 0)}")
    print(f"Papers downloaded:     {summary.get('success', 0)}")
    print(f"Already downloaded:    {summary.get('skipped', 0)}")
    print(f"No direct PDF:         {summary.get('no_pdf', 0)}")
    print(f"Not found:             {summary.get('not_found', 0)}")
    print(f"Errors/Failed:         {summary.get('failed', 0)}")
    print(f"Elapsed time:          {summary.get('duration_seconds', 0)}s")
    print(f"Manifest written to:   {args.manifest}")

    return 0 if summary.get("failed", 0) == 0 else 2


if __name__ == "__main__":
    sys.exit(main())
