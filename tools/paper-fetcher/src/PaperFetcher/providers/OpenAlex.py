import json
import urllib.parse
from typing import Any, Dict, List, Optional
import urllib3
from urllib3.util import Retry

from PaperFetcher.config import OPENALEX_API_KEY, DEFAULT_TIMEOUT
from PaperFetcher.logger import write_log
from PaperFetcher.models.LogLevel import LogLevel
from PaperFetcher.models.Bib import Bib
from PaperFetcher.models.PaperRecord import PaperRecord
from PaperFetcher.models.Task import Task, InputType
from PaperFetcher.providers.base import BaseProvider
from PaperFetcher.providers.registry import ProviderRegistry


@ProviderRegistry.register
class OpenAlexProvider(BaseProvider):
    name: str = "openalex"
    priority: int = 10
    base_url: str = "https://api.openalex.org/works"

    def __init__(self, api_key: Optional[str] = None, timeout: int = DEFAULT_TIMEOUT):
        self.api_key = api_key or OPENALEX_API_KEY
        self.timeout = timeout
        
        # Configure urllib3 connection pool with retries
        retries = Retry(
            total=3,
            backoff_factor=0.5,
            status_forcelist=[429, 500, 502, 503, 504],
            raise_on_status=False
        )
        self.http = urllib3.PoolManager(
            retries=retries,
            timeout=urllib3.Timeout(connect=10.0, read=float(self.timeout))
        )

    def _get_headers(self) -> Dict[str, str]:
        headers = {
            "User-Agent": "PaperFetcher/0.1.0 (mailto:academic-research@example.com)",
            "Accept": "application/json",
        }
        if self.api_key:
            headers["api_key"] = self.api_key
        return headers

    def can_handle(self, task: Task) -> bool:
        return task.input_type in (InputType.DOI, InputType.DOI_URL, InputType.SEARCH_QUERY)

    def search(self, task: Task, limit: int = 5) -> List[PaperRecord]:
        if task.input_type == InputType.DOI:
            clean_doi = task.get_clean_doi() or task.value
            return self.search_by_doi(clean_doi)
        elif task.input_type == InputType.DOI_URL:
            return self.search_by_doi_url(task.value)
        elif task.input_type == InputType.SEARCH_QUERY:
            return self.search_by_query(task.value, limit=limit)
        return []

    def search_by_doi(self, doi: str) -> List[PaperRecord]:
        clean_doi = doi.strip()
        if not clean_doi.startswith("http"):
            clean_doi = f"https://doi.org/{clean_doi}"
        return self._fetch_work(clean_doi)

    def search_by_doi_url(self, url: str) -> List[PaperRecord]:
        return self._fetch_work(url.strip())

    def _fetch_work(self, doi_identifier: str) -> List[PaperRecord]:
        encoded = urllib.parse.quote(doi_identifier, safe="")
        url = f"{self.base_url}/{encoded}"
        try:
            resp = self.http.request("GET", url, headers=self._get_headers())
            if resp.status == 200:
                data = json.loads(resp.data.decode("utf-8"))
                record = self._parse_work_json(data)
                return [record] if record else []
            elif resp.status == 404:
                write_log(LogLevel.WARNING, f"[OpenAlex] DOI not found: {doi_identifier}")
            else:
                write_log(LogLevel.ERROR, f"[OpenAlex] HTTP {resp.status} fetching {doi_identifier}")
        except Exception as e:
            write_log(LogLevel.ERROR, f"[OpenAlex] Error fetching {doi_identifier}: {e}")
        return []

    def search_by_query(self, query: str, limit: int = 5) -> List[PaperRecord]:
        params = {
            "search": query,
            "per_page": min(limit, 50),
        }
        encoded_params = urllib.parse.urlencode(params)
        url = f"{self.base_url}?{encoded_params}"

        try:
            resp = self.http.request("GET", url, headers=self._get_headers())
            if resp.status == 200:
                data = json.loads(resp.data.decode("utf-8"))
                results = data.get("results", [])
                records: List[PaperRecord] = []
                for item in results:
                    rec = self._parse_work_json(item)
                    if rec:
                        records.append(rec)
                return records
            else:
                write_log(LogLevel.ERROR, f"[OpenAlex] HTTP {resp.status} querying '{query}'")
        except Exception as e:
            write_log(LogLevel.ERROR, f"[OpenAlex] Error querying '{query}': {e}")
        return []

    def _parse_work_json(self, data: Dict[str, Any]) -> Optional[PaperRecord]:
        if not data or not isinstance(data, dict):
            return None

        title = data.get("title") or data.get("display_name") or "Untitled"
        doi = data.get("doi") or ""
        openalex_id = data.get("id") or ""
        year = str(data.get("publication_year") or "")

        # Extract authors
        authors: List[str] = []
        for authorship in data.get("authorships", []):
            author_obj = authorship.get("author") or {}
            name = author_obj.get("display_name") or authorship.get("raw_author_name")
            if name:
                authors.append(name.strip())

        # Extract keywords
        keywords: List[str] = []
        for kw in data.get("keywords", []):
            kw_name = kw.get("display_name")
            if kw_name:
                keywords.append(kw_name.strip())

        # Extract primary / source info
        primary_loc = data.get("primary_location") or {}
        source = primary_loc.get("source") or {}
        journal = source.get("display_name") or ""
        publisher = source.get("host_organization_name") or ""
        issn_list = source.get("issn") or []
        issn = issn_list[0] if issn_list else ""

        # Biblio details
        biblio = data.get("biblio") or {}
        volume = str(biblio.get("volume") or "")
        number = str(biblio.get("issue") or "")
        first_page = biblio.get("first_page") or ""
        last_page = biblio.get("last_page") or ""
        pages = f"{first_page}-{last_page}" if (first_page and last_page and first_page != last_page) else str(first_page or last_page or "")

        # Map work type to BibTeX type
        raw_type = data.get("type", "article").lower()
        bib_type = "article"
        if "book" in raw_type:
            bib_type = "book"
        elif "proceedings" in raw_type or "conference" in raw_type:
            bib_type = "inproceedings"

        bib = Bib(
            title=title,
            doi=doi,
            url=doi or openalex_id,
            year=year,
            author=authors,
            keywords=keywords,
            type=bib_type,
            journal=journal,
            volume=volume,
            number=number,
            pages=pages,
            publisher=publisher,
            issn=issn
        )

        # PDF and Landing page resolution
        pdf_url = None
        landing_page_url = None

        best_oa = data.get("best_oa_location") or {}
        if best_oa.get("pdf_url"):
            pdf_url = best_oa.get("pdf_url")
        if best_oa.get("landing_page_url"):
            landing_page_url = best_oa.get("landing_page_url")

        if not pdf_url and primary_loc.get("pdf_url"):
            pdf_url = primary_loc.get("pdf_url")
        if not landing_page_url and primary_loc.get("landing_page_url"):
            landing_page_url = primary_loc.get("landing_page_url")

        # Check all locations if still not found
        if not pdf_url:
            for loc in data.get("locations", []):
                if loc.get("pdf_url"):
                    pdf_url = loc.get("pdf_url")
                    break

        return PaperRecord(
            bib=bib,
            pdf_url=pdf_url,
            landing_page_url=landing_page_url,
            source_provider=self.name,
            extra={"openalex_id": openalex_id}
        )
