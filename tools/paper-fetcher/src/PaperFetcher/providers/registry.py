from typing import Dict, List, Optional, Type
from PaperFetcher.models.Task import Task
from PaperFetcher.models.PaperRecord import PaperRecord
from PaperFetcher.providers.base import BaseProvider


class ProviderRegistry:
    _providers: Dict[str, BaseProvider] = {}

    @classmethod
    def register(cls, provider_cls: Type[BaseProvider]) -> Type[BaseProvider]:
        """Decorator or method to register a provider instance."""
        instance = provider_cls()
        cls._providers[instance.name.lower()] = instance
        return provider_cls

    @classmethod
    def get(cls, name: str) -> Optional[BaseProvider]:
        return cls._providers.get(name.lower())

    @classmethod
    def list_providers(cls) -> List[str]:
        return sorted(cls._providers.keys())

    @classmethod
    def get_providers_for_task(cls, task: Task) -> List[BaseProvider]:
        """Return all registered providers capable of handling task, sorted by priority."""
        capable = [p for p in cls._providers.values() if p.can_handle(task)]
        return sorted(capable, key=lambda p: p.priority)

    @classmethod
    def resolve(
        cls,
        task: Task,
        provider_name: Optional[str] = None,
        limit: int = 5
    ) -> List[PaperRecord]:
        """
        Execute search across chosen or all capable providers.
        If provider_name is provided, use only that provider.
        """
        if provider_name and provider_name.lower() != "all":
            provider = cls.get(provider_name)
            if not provider:
                raise ValueError(f"Provider '{provider_name}' is not registered. Available: {cls.list_providers()}")
            return provider.search(task, limit=limit)

        results: List[PaperRecord] = []
        providers = cls.get_providers_for_task(task)
        
        for p in providers:
            try:
                records = p.search(task, limit=limit)
                if records:
                    results.extend(records)
                    # For DOI tasks, first matching provider that returns record is sufficient
                    if task.input_type.name in ("DOI", "DOI_URL") and any(r.pdf_url for r in records):
                        break
            except Exception:
                continue

        return results
