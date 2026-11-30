from abc import ABC, abstractmethod
from typing import List, Optional
from PaperFetcher.models.Task import Task
from PaperFetcher.models.PaperRecord import PaperRecord


class BaseProvider(ABC):
    name: str = "base"
    priority: int = 100

    @abstractmethod
    def can_handle(self, task: Task) -> bool:
        """Return True if this provider can process the given task."""
        pass

    @abstractmethod
    def search(self, task: Task, limit: int = 5) -> List[PaperRecord]:
        """Query metadata and return PaperRecord objects."""
        pass

    def resolve_pdf(self, record: PaperRecord) -> Optional[str]:
        """Resolve a direct PDF URL if not already present."""
        return record.pdf_url
