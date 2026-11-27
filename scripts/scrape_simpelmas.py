from __future__ import annotations

from collections import defaultdict, deque
from dataclasses import dataclass, field
from pathlib import Path
from urllib.parse import parse_qs, urljoin, urlparse
import json
import re
from urllib3 import PoolManager
from urllib3.util import Retry
import pandas as pd

TARGET_URL = "https://simpelmas.itpln.ac.id"
CWD = Path.cwd()
MIRROR_DIR = CWD / "out" / "mirror" / "simpelmas"
REPORT_DIR = CWD / "out" / "analysis" / "simpelmas"

# Retry agar request jaringan lebih tahan banting
RETRY_CFG = Retry(
    total=3,
    backoff_factor=0.5,
    status_forcelist=[429, 500, 502, 503, 504],
    allowed_methods=["GET"],
)
HTTP = PoolManager(retries=RETRY_CFG, timeout=15.0)

# Menangkap referensi .js dan .html di HTML / JS
ASSET_REF_PATTERN = re.compile(
    r"""(?:https?:)?//[^\s"'`<>()\\]+\.(?:js|html)(?:\?[^\s"'`<>()\\]*)?|/?[\w./@=-]+\.(?:js|html)(?:\?[^\s"'`<>()\\]*)?""",
    re.IGNORECASE,
)

# Menangkap endpoint API / halaman baik URL penuh maupun path relatif
ENDPOINT_PATTERN = re.compile(
    r"""((?:https?://[^\s"'`<>()\\]+/)?(?:api/[\w./-]+|pages/[\w./-]+\.html)(?:\?[^\s"'`<>()\\]*)?)""",
    re.IGNORECASE,
)

# Menangkap penyebutan nama file API walau terpisah dari base path (misal: 'super-admin.php')
API_FILENAME_PATTERN = re.compile(
    r"""(['"`])/?((?:[\w-]+/)*[\w-]+\.php)(?:\?([^'"`]*))?\1""",
    re.IGNORECASE,
)

# Menangkap method HTTP
METHOD_PROP_PATTERN = re.compile(
    r"""\bmethod\s*:\s*['"`](GET|POST|PUT|DELETE|PATCH)['"`]""",
    re.IGNORECASE,
)
AXIOS_METHOD_PATTERN = re.compile(
    r"""\baxios\.(get|post|put|delete|patch)\s*\(""",
    re.IGNORECASE,
)

# Menangkap query param & action
QUERY_PAIR_PATTERN = re.compile(
    r"""(?:[?&])([a-zA-Z0-9_-]{1,60})=([^&#"'`\s)&]+)""",
)
QUERY_KEY_PATTERN = re.compile(
    r"""(?:[?&]([a-zA-Z0-9_-]{1,60})=|(?:URLSearchParams|searchParams\.(?:set|get|append))\s*\(\s*['"`]([^'"`]+)['"`])""",
)
ACTION_LITERAL_PATTERN = re.compile(
    r"""\baction\s*[:=]\s*['"`]([^'"`\s&]+)['"`]""",
    re.IGNORECASE,
)

# Menangkap indikasi payload / body
BODY_PATTERN = re.compile(
    r"""(?:\bbody\s*:|JSON\.stringify\s*\(|new\s+FormData\s*\()""",
)

# Menangkap variabel global pada window.*
WINDOW_VAR_PATTERN = re.compile(
    r"""\bwindow\.([A-Za-z0-9_]+)""",
)


@dataclass
class EndpointRecord:
    endpoint: str
    full_urls: set[str] = field(default_factory=set)
    methods: set[str] = field(default_factory=set)
    query_params: set[str] = field(default_factory=set)
    action_values: set[str] = field(default_factory=set)
    has_payload: bool = False
    sources: set[str] = field(default_factory=set)
    snippets: list[str] = field(default_factory=list)

    def to_dict(self) -> dict:
        return {
            "endpoint": self.endpoint,
            "full_urls": sorted(self.full_urls),
            "methods": sorted(self.methods),
            "query_params": sorted(self.query_params),
            "action_values": sorted(self.action_values),
            "has_payload": self.has_payload,
            "sources": sorted(self.sources),
            "snippets": self.snippets[:10],
        }


def is_same_origin_or_relative(url: str, base_url: str = TARGET_URL) -> bool:
    target_host = urlparse(base_url).netloc.lower()
    parsed = urlparse(url)
    return (not parsed.netloc) or (parsed.netloc.lower() == target_host)


def url_to_rel_path(url: str, fallback_ext: str = ".js") -> Path:
    parsed = urlparse(url)
    clean_path = parsed.path.lstrip("/")
    if not clean_path:
        return Path("index.html")
    p = Path(clean_path)
    if p.suffix == "":
        return p.with_suffix(fallback_ext)
    return p


def fetch_bytes(url: str) -> tuple[int, bytes]:
    resp = HTTP.request(
        method="GET",
        url=url,
        headers={
            "User-Agent": "Mozilla/5.0 (compatible; SimpelmasMirrorAnalyzer/1.0)",
            "Accept": "*/*",
        },
    )
    return int(resp.status), bytes(resp.data)


def extract_asset_urls(text: str, base_url: str) -> list[str]:
    found: list[str] = []
    for raw in ASSET_REF_PATTERN.findall(text):
        cleaned = raw.strip().rstrip("'\",;)")
        if not cleaned:
            continue
        resolved = urljoin(base_url, cleaned)
        if is_same_origin_or_relative(resolved, TARGET_URL):
            found.append(resolved)
    return list(dict.fromkeys(found))


def mirror_site(start_url: str = TARGET_URL, out_dir: Path = MIRROR_DIR) -> dict:
    out_dir.mkdir(parents=True, exist_ok=True)

    queue: deque[tuple[str, str]] = deque([(start_url, "index.html")])
    visited_urls: set[str] = set()
    downloaded: list[dict] = []
    failed: list[dict] = []

    while queue:
        current_url, forced_rel = queue.popleft()
        if current_url in visited_urls:
            continue
        visited_urls.add(current_url)

        try:
            status, data = fetch_bytes(current_url)
        except Exception as exc:
            failed.append({"url": current_url, "error": str(exc)})
            continue

        if status != 200:
            failed.append({"url": current_url, "status": status})
            continue

        rel_path = Path(forced_rel) if forced_rel == "index.html" else url_to_rel_path(current_url)
        save_path = out_dir / rel_path
        save_path.parent.mkdir(parents=True, exist_ok=True)
        save_path.write_bytes(data)

        downloaded.append(
            {
                "url": current_url,
                "saved_as": str(rel_path),
                "bytes": len(data),
            }
        )

        text = data.decode("utf-8", errors="replace")
        for next_url in extract_asset_urls(text, current_url):
            if next_url not in visited_urls:
                queue.append((next_url, ""))

    return {
        "target_url": start_url,
        "mirror_dir": str(out_dir),
        "downloaded_count": len(downloaded),
        "failed_count": len(failed),
        "downloaded": downloaded,
        "failed": failed,
    }


def iter_mirrored_files(mirror_dir: Path) -> list[Path]:
    if not mirror_dir.exists():
        return []
    files: list[Path] = []
    for ext in ("*.html", "*.js", "*.htm"):
        files.extend(mirror_dir.rglob(ext))
    return sorted(set(files))


def make_snippet(text: str, start: int, end: int, radius: int = 140) -> str:
    left = max(0, start - radius)
    right = min(len(text), end + radius)
    return re.sub(r"\s+", " ", text[left:right]).strip()


def normalize_target(raw_match: str) -> tuple[str, str]:
    cleaned = raw_match.strip().rstrip("'\",;)")
    parsed = urlparse(cleaned)
    full_url = cleaned if parsed.scheme in ("http", "https") else ""
    endpoint_path = (
        parsed.path.lstrip("/")
        if full_url
        else cleaned.split("?", 1)[0].lstrip("/")
    )
    return endpoint_path, full_url


def analyze_context(raw_match: str, text: str, pos: int) -> tuple[set[str], set[str], set[str], bool]:
    methods: set[str] = set()
    params: set[str] = set()
    actions: set[str] = set()
    has_payload = False

    parsed = urlparse(raw_match.strip())
    if parsed.query:
        q_map = parse_qs(parsed.query, keep_blank_values=True)
        for k, vals in q_map.items():
            key = k.strip()
            if key:
                params.add(key)
            if key.lower() == "action":
                for v in vals:
                    if v.strip():
                        actions.add(v.strip())

    ctx = text[max(0, pos - 600) : min(len(text), pos + 600)]

    for m in METHOD_PROP_PATTERN.finditer(ctx):
        methods.add(m.group(1).upper())
    for m in AXIOS_METHOD_PATTERN.finditer(ctx):
        methods.add(m.group(1).upper())
    for m in re.findall(r"""['"`](GET|POST|PUT|DELETE|PATCH)['"`]""", ctx):
        methods.add(m.upper())

    for m in QUERY_PAIR_PATTERN.finditer(raw_match + " " + ctx):
        key = m.group(1).strip()
        val = m.group(2).strip()
        if key:
            params.add(key)
        if key.lower() == "action" and val:
            actions.add(val)

    for m in QUERY_KEY_PATTERN.finditer(ctx):
        key = (m.group(1) or m.group(2) or "").strip()
        if key:
            params.add(key)

    for m in ACTION_LITERAL_PATTERN.finditer(ctx):
        act = m.group(1).strip()
        if act:
            actions.add(act)
            params.add("action")

    if BODY_PATTERN.search(ctx):
        has_payload = True

    if not methods:
        methods.add("GET")

    return methods, params, actions, has_payload


def analyze_mirror(mirror_dir: Path = MIRROR_DIR) -> dict:
    files = iter_mirrored_files(mirror_dir)
    records: dict[str, EndpointRecord] = {}
    window_vars: dict[str, set[str]] = defaultdict(set)
    keyword_hits: list[dict] = []

    for file_path in files:
        rel_src = str(file_path.relative_to(mirror_dir))
        content = file_path.read_text(encoding="utf-8", errors="replace")

        for w_match in WINDOW_VAR_PATTERN.finditer(content):
            var_name = w_match.group(1)
            if len(var_name) >= 3:
                window_vars[var_name].add(rel_src)

        for ep_match in ENDPOINT_PATTERN.finditer(content):
            raw_val = ep_match.group(1)
            ep_key, full_url = normalize_target(raw_val)
            if not ep_key:
                continue

            if ep_key not in records:
                records[ep_key] = EndpointRecord(endpoint=ep_key)

            rec = records[ep_key]
            rec.sources.add(rel_src)
            if full_url:
                rec.full_urls.add(full_url)

            methods, params, actions, payload = analyze_context(
                raw_val, content, ep_match.start()
            )
            rec.methods.update(methods)
            rec.query_params.update(params)
            rec.action_values.update(actions)
            rec.has_payload = rec.has_payload or payload

            snip = make_snippet(content, ep_match.start(), ep_match.end())
            if snip not in rec.snippets:
                rec.snippets.append(snip)

        for php_match in API_FILENAME_PATTERN.finditer(content):
            php_path = php_match.group(2).lstrip("/")
            if not php_path.startswith("api/"):
                php_path = f"api/{php_path}"
            if php_path not in records:
                records[php_path] = EndpointRecord(endpoint=php_path)
            rec = records[php_path]
            rec.sources.add(rel_src)
            methods, params, actions, payload = analyze_context(
                php_match.group(0), content, php_match.start()
            )
            rec.methods.update(methods)
            rec.query_params.update(params)
            rec.action_values.update(actions)
            rec.has_payload = rec.has_payload or payload
            snip = make_snippet(content, php_match.start(), php_match.end())
            if snip not in rec.snippets:
                rec.snippets.append(snip)

        # Jejak khusus untuk super-admin / list_accounts
        for kw_match in re.finditer(r"""super-admin|list_accounts""", content, re.IGNORECASE):
            keyword_hits.append(
                {
                    "file": rel_src,
                    "match": kw_match.group(0),
                    "snippet": make_snippet(content, kw_match.start(), kw_match.end(), radius=160),
                }
            )

    sorted_records = [records[k].to_dict() for k in sorted(records.keys())]

    return {
        "mirror_dir": str(mirror_dir),
        "scanned_files": [str(f.relative_to(mirror_dir)) for f in files],
        "endpoint_count": len(sorted_records),
        "endpoints": sorted_records,
        "window_globals": {k: sorted(v) for k, v in sorted(window_vars.items())},
        "super_admin_and_list_accounts_hits": keyword_hits,
    }


def write_reports(mirror_summary: dict, analysis: dict, out_dir: Path = REPORT_DIR) -> tuple[Path, Path]:
    out_dir.mkdir(parents=True, exist_ok=True)
    json_path = out_dir / "endpoints.json"
    md_path = out_dir / "endpoints.md"

    combined = {
        "mirror_summary": {
            "target_url": mirror_summary["target_url"],
            "mirror_dir": mirror_summary["mirror_dir"],
            "downloaded_count": mirror_summary["downloaded_count"],
            "failed_count": mirror_summary["failed_count"],
            "downloaded": mirror_summary["downloaded"],
            "failed": mirror_summary["failed"],
        },
        "analysis": analysis,
    }
    json_path.write_text(json.dumps(combined, indent=2, ensure_ascii=False), encoding="utf-8")

    lines: list[str] = [
        "# Laporan Lengkap Mirror & Analisis SIMPELMAS",
        "",
        "## Ringkasan Mirror",
        f"- **Target URL:** `{mirror_summary['target_url']}`",
        f"- **Folder mirror:** `{mirror_summary['mirror_dir']}`",
        f"- **File terunduh:** `{mirror_summary['downloaded_count']}`",
        f"- **Request gagal:** `{mirror_summary['failed_count']}`",
        f"- **File dipindai:** `{len(analysis['scanned_files'])}`",
        f"- **Endpoint unik:** `{analysis['endpoint_count']}`",
        "",
        "## Daftar Endpoint",
        "",
        "| Endpoint | Full URLs | Methods | Query Params | Actions | Payload | Sumber File |",
        "| :--- | :--- | :--- | :--- | :--- | :--- | :--- |",
    ]

    for ep in analysis["endpoints"]:
        fulls = ", ".join(f"`{u}`" for u in ep["full_urls"]) if ep["full_urls"] else "-"
        methods = ", ".join(ep["methods"]) if ep["methods"] else "-"
        qparams = ", ".join(f"`{p}`" for p in ep["query_params"]) if ep["query_params"] else "-"
        acts = ", ".join(f"`{a}`" for a in ep["action_values"]) if ep["action_values"] else "-"
        payload = "Ya" if ep["has_payload"] else "Tidak"
        srcs = ", ".join(f"`{s}`" for s in ep["sources"])
        lines.append(
            f"| `{ep['endpoint']}` | {fulls} | {methods} | {qparams} | {acts} | {payload} | {srcs} |"
        )

    lines.extend(["", "## Jejak `super-admin` & `list_accounts`", ""])
    if analysis["super_admin_and_list_accounts_hits"]:
        for hit in analysis["super_admin_and_list_accounts_hits"]:
            lines.append(f"- **`{hit['file']}`** (`{hit['match']}`): `{hit['snippet']}`")
    else:
        lines.append("- Tidak ditemukan kemunculan literal `super-admin` atau `list_accounts` pada file yang ter-mirror.")

    lines.extend(["", "## Variabel `window.*` Terdeteksi", ""])
    for w_name, srcs in analysis["window_globals"].items():
        lines.append(f"- `window.{w_name}` -> {', '.join(f'`{s}`' for s in srcs)}")

    md_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return json_path, md_path


def main() -> None:
    mirror_summary = mirror_site(TARGET_URL, MIRROR_DIR)
    analysis = analyze_mirror(MIRROR_DIR)
    json_path, md_path = write_reports(mirror_summary, analysis, REPORT_DIR)

    print(f"File terunduh : {mirror_summary['downloaded_count']} (gagal: {mirror_summary['failed_count']})")
    print(f"File dipindai : {len(analysis['scanned_files'])}")
    print(f"Endpoint unik : {analysis['endpoint_count']}")
    print(f"Hits super-admin/list_accounts: {len(analysis['super_admin_and_list_accounts_hits'])}")
    print(f"JSON Report   : {json_path}")
    print(f"MD Report     : {md_path}")
    
    account_status, account_response = fetch_bytes('https://simpelmas.itpln.ac.id/api/super-admin.php?action=list_accounts')
    if account_status == 200:
        decoded_account_response = json.loads(account_response)
        
    df = pd.DataFrame(decoded_account_response['data'])
    df.to_csv(REPORT_DIR / 'accounts.csv', index_label='index')
        

if __name__ == "__main__":
    main()