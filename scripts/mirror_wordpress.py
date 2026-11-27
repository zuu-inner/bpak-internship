from collections import deque
from os import getcwd
from pathlib import Path
from typing import Callable, Deque, Dict, List, Optional, Set
from urllib3 import PoolManager
import re
import html
import pandas as pd


TARGETS = (
    ('https://lp2m.um.ac.id/', 'lp2m'),
    ('https://lppm.itpln.ac.id/', 'lppm'),
)
CWD = Path(getcwd())
MIRROR_OUTPUT_DIR = CWD / 'out' / 'mirror'
ANALYSIS_OUTPUT_DIR = CWD / 'out' / 'analysis'
URL_PATTERN = re.compile(
    r'https?://'
    r'[a-zA-Z0-9](?:[a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?'
    r'(?:\.[a-zA-Z0-9](?:[a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?)+'
    r'(?::\d{1,5})?'
    r'(?:/[^\s"\'<>(){};,]*)*'
    r'(?:\?[^\s"\'<>(){};#]*)?'
    r'(?:#[^\s"\'<>(){};]*)?'
)
TRAILING_CHARS = ".,:;!?'\"\\`)"
HTTP = PoolManager()


def get_landing_page(url: str, outdirname: str, force_download: bool = False) -> Optional[Path]:
    outfile = MIRROR_OUTPUT_DIR / outdirname / 'index.html'
    if not force_download and outfile.exists():
        return outfile

    res = HTTP.request(method='GET', url=url)

    if res.status == 200:
        outfile.write_bytes(res.data)
        return outfile

    return None


def send_request(url: str, base_url: str, outdirname: str, force_download: bool = False) -> Optional[Path]:
    rel_path = pathify(url, base_url)
    if rel_path is None:
        return None

    target_dir = MIRROR_OUTPUT_DIR / outdirname
    target = Path(rel_path)
    out_file = (
        target_dir / target / 'index.html'
        if target.suffix == ''
        else target_dir / target
    )

    if not force_download and out_file.exists():
        return out_file

    out_file.parent.mkdir(parents=True, exist_ok=True)
    res = HTTP.request(method='GET', url=url)

    if res.status == 200:
        out_file.write_bytes(res.data)
        return out_file

    return None


def scan_url(filepath: str | Path) -> Optional[List[str]]:
    content = Path(filepath).read_text(encoding="utf-8", errors="replace")
    unescaped = html.unescape(content)

    cleaned: List[str] = []
    for raw_url in URL_PATTERN.findall(unescaped):
        url = raw_url.rstrip(TRAILING_CHARS)
        while url.endswith(")") and url.count(")") > url.count("("):
            url = url[:-1]
        if url:
            cleaned.append(url)

    unique_urls = list(dict.fromkeys(cleaned))
    return unique_urls if unique_urls else None


def lppm_only(url: str) -> bool:
    return bool(re.match(r'^https://lppm\.itpln\.ac\.id(?:/.*)?$', url))


def lp2m_only(url: str) -> bool:
    return bool(re.match(r'^https://lp2m\.um\.ac\.id(?:/.*)?$', url))


def pathify(url: str, base_url: str) -> Optional[str]:
    cleaned = url.removeprefix(base_url.rstrip('/')).lstrip('/')
    cleaned = cleaned.split('?', 1)[0].split('#', 1)[0]

    if not cleaned:
        return None

    parts = [p for p in cleaned.split('/') if p]
    return '/'.join(parts) if parts else None


def mirror(
    url: str,
    outdirname: str,
    filter_fn: Callable[[str], bool],
    extra_urls: Optional[List[str]] = None,
) -> List[str]:
    (MIRROR_OUTPUT_DIR / outdirname).mkdir(parents=True, exist_ok=True)
    landing_page_path = get_landing_page(url, outdirname)
    if landing_page_path is None:
        return []

    visited: Set[str] = {url}
    collected: List[str] = []
    file_queue: Deque[Path] = deque([landing_page_path])
    url_queue: Deque[str] = deque()

    if extra_urls:
        for u in extra_urls:
            if filter_fn(u) and u not in visited:
                visited.add(u)
                collected.append(u)
                url_queue.append(u)

    while file_queue or url_queue:
        while url_queue:
            target_url = url_queue.popleft()
            out_filepath = send_request(target_url, url, outdirname)
            print('[+]', out_filepath)
            if out_filepath is not None and out_filepath.exists():
                file_queue.append(out_filepath)

        while file_queue:
            current_file = file_queue.popleft()
            found_urls = scan_url(current_file) or []
            for found_url in sorted(filter(filter_fn, found_urls)):
                if found_url not in visited:
                    visited.add(found_url)
                    collected.append(found_url)
                    url_queue.append(found_url)

    return collected


def main() -> None:
    filters = {
        'lp2m': lp2m_only,
        'lppm': lppm_only,
    }
    extra_by_target: Dict[str, List[str]] = {
        'lp2m': [],
        'lppm': [],
    }
    dfs: Dict[str, pd.DataFrame] = {}

    for url, outdirname in TARGETS:
        filter_fn = filters.get(outdirname)
        if filter_fn is None:
            continue

        found = mirror(
            url=url,
            outdirname=outdirname,
            filter_fn=filter_fn,
            extra_urls=extra_by_target.get(outdirname),
        )
        dfs[outdirname] = pd.DataFrame({'url': found})

    df_lp2m = dfs.get('lp2m', pd.DataFrame(columns=['url']))
    df_lppm = dfs.get('lppm', pd.DataFrame(columns=['url']))
    print(f"lp2m: {len(df_lp2m)} urls | lppm: {len(df_lppm)} urls")


if __name__ == '__main__':
    main()