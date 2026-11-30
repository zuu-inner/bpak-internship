from dataclasses import dataclass, field
from typing import Any, Dict, Optional
from PaperFetcher.models.Bib import Bib


@dataclass
class PaperRecord:
    bib: Bib
    pdf_url: Optional[str] = None
    landing_page_url: Optional[str] = None
    source_provider: str = ""
    extra: Dict[str, Any] = field(default_factory=dict)

    @property
    def title(self) -> str:
        return self.bib.title

    @property
    def doi(self) -> str:
        return self.bib.doi

    @property
    def cite_key(self) -> str:
        return self.bib.generate_cite_key()
