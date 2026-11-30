import json
import re
from dataclasses import dataclass
from enum import Enum, auto
from pathlib import Path
from typing import List, Optional, Union


class InputType(Enum):
    DOI = auto()
    DOI_URL = auto()
    SEARCH_QUERY = auto()

    @classmethod
    def from_str(cls, val: str) -> "InputType":
        normalized = val.strip().lower().replace("-", "_")
        if normalized in ("doi", "id"):
            return cls.DOI
        elif normalized in ("doi_url", "doiurl", "url"):
            return cls.DOI_URL
        elif normalized in ("search_query", "search", "query"):
            return cls.SEARCH_QUERY
        else:
            raise ValueError(f"Unknown InputType: '{val}'")


@dataclass(frozen=True)
class Task:
    input_type: InputType
    value: str

    def get_clean_doi(self) -> Optional[str]:
        """Extract clean DOI without URL prefix if applicable."""
        val = self.value.strip()
        if self.input_type in (InputType.DOI, InputType.DOI_URL):
            match = re.search(r"10\.\d{4,9}/[-._;()/:A-Za-z0-9]+", val)
            if match:
                return match.group(0).rstrip(".,;")
            return val
        return None

    @staticmethod
    def import_from_json(filepath: Union[str, Path]) -> List["Task"]:
        path = Path(filepath)
        if not path.is_file():
            raise FileNotFoundError(f"Queue file not found: {path}")

        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)

        if isinstance(data, dict):
            items = [data]
        elif isinstance(data, list):
            items = data
        else:
            raise ValueError(f"Invalid JSON content in {path}: expected object or array")

        tasks: List[Task] = []
        seen = set()

        for item in items:
            if not isinstance(item, dict):
                continue

            raw_type = item.get("input_type") or item.get("input-type") or item.get("type")
            val = item.get("value") or item.get("query") or item.get("doi") or ""

            if not raw_type or not str(val).strip():
                continue

            try:
                itype = InputType.from_str(str(raw_type))
                clean_val = str(val).strip()
                task = Task(input_type=itype, value=clean_val)
                key = (task.input_type, task.value)
                if key not in seen:
                    seen.add(key)
                    tasks.append(task)
            except ValueError:
                continue

        return tasks
