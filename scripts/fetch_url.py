import json
import re
from typing import Optional
from urllib3 import PoolManager
from urllib.parse import urljoin, urlparse, urlsplit, urlencode, parse_qsl, urlunsplit
from pathlib import Path
from csv import QUOTE_STRINGS
import pandas as pd


CWD = Path.cwd()
ANALYSIS_DIR = CWD / 'out' / 'analysis' / 'simpelmas'
BASE_URL = 'https://simpelmas.itpln.ac.id'
http = PoolManager()
DEFAULT_PARAM_VALUES = {
    'nidn': '0',
    'nama': 'a',
    'id': '1',
    'module': 'penelitian',
}

def fetch_url_bytes(url: str) -> Optional[bytes]:
    res = http.request(
        method='GET',
        url=url,
    )

    if res.status != 200:
        print(f"[-] HTTP {res.status} for {url}")
        return None

    return res.data

def read_endpoints(include_multi_method: bool = False):
    with open(ANALYSIS_DIR / "endpoints.json", "r", encoding="utf-8") as f:
        raw = json.load(f)

    endpoints = raw["analysis"]["endpoints"]
    selected_keys = ["endpoint", "action_values", "methods", 'query_params']

    def match_get(item: dict) -> bool:
        methods = item.get("methods") or []
        if include_multi_method:
            return "GET" in methods
        return methods == ["GET"]

    filtered_entries = [
        {k: item.get(k) for k in selected_keys}
        for item in endpoints
        if match_get(item)
    ]

    return pd.DataFrame(filtered_entries)

def clean_query_params(raw_params) -> list[str]:
    if not isinstance(raw_params, list):
        return []
    cleaned = []
    for p in raw_params:
        if not isinstance(p, str):
            continue
        name = p.strip()
        if not name or '$' in name or '{' in name or '}' in name or '`' in name:
            continue
        if not re.fullmatch(r'[A-Za-z0-9_-]+', name):
            continue
        if name not in cleaned:
            cleaned.append(name)
    return cleaned

def append_query_params(url: str, params: list[str]) -> str:
    if not params:
        return url
    parts = urlsplit(url)
    existing = dict(parse_qsl(parts.query, keep_blank_values=True))
    for k in params:
        if k not in existing:
            existing[k] = DEFAULT_PARAM_VALUES.get(k, '')
    query = urlencode(existing)
    return urlunsplit((parts.scheme, parts.netloc, parts.path, query, parts.fragment))

def process(df: pd.DataFrame):
    for _, it in df.iterrows():
        cleaned_params = clean_query_params(it.get('query_params'))
        target_url = append_query_params(urljoin(BASE_URL, it['endpoint']), cleaned_params)
        
        print(f"[+] Fetching url from {target_url}")
        
        data = fetch_url_bytes(target_url)
        parsed_path = Path(urlsplit(target_url).path.lstrip('/'))
        outfile = "_".join(parsed_path.with_suffix('').parts) + '.csv'
        print(f"    outpath: {ANALYSIS_DIR / outfile}")
        
        try:
            parsed = json.loads(data)
            rows = parsed['data'] if isinstance(parsed, dict) and 'data' in parsed else parsed
            if isinstance(rows, dict):
                rows = [rows]
            csv_file = pd.DataFrame(rows)
            csv_file.to_csv(ANALYSIS_DIR / outfile, index_label='idx', quoting=QUOTE_STRINGS)
            
        except TypeError as e:
            print(f"[-] {e}")
        except KeyError as e:
            print(f"[-] {e}")
        except json.JSONDecodeError as e:
            print(f"[-] {e}")
        except RuntimeError as e:
            print(f"[-] {e}")
        except ValueError as e:
            print(f"[-] {e}")

def main():
    df = read_endpoints(True)
    print(df.head(10))
    process(df)

if __name__ == '__main__':
    main()