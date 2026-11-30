import re
from dataclasses import dataclass, field
from pathlib import Path
from typing import List


@dataclass
class Bib:
    title: str
    doi: str
    url: str
    year: str
    author: List[str]
    keywords: List[str] = field(default_factory=list)
    type: str = "article"
    cite_key: str = ""
    journal: str = ""
    volume: str = ""
    number: str = ""
    pages: str = ""
    publisher: str = ""
    issn: str = ""

    def generate_cite_key(self) -> str:
        """Generate a unique citation key like AuthorYearTitleWord."""
        if self.cite_key:
            return self.cite_key

        # First author last name
        author_part = "Unknown"
        if self.author:
            first_author = self.author[0]
            # If "Last, First"
            if "," in first_author:
                author_part = first_author.split(",")[0].strip()
            else:
                author_part = first_author.split()[-1].strip()
        author_part = re.sub(r"[^A-Za-z0-9]", "", author_part)

        # Year part
        year_part = re.sub(r"[^0-9]", "", str(self.year)) if self.year else ""

        # First meaningful word from title
        title_words = [
            w for w in re.sub(r"[^A-Za-z0-9\s]", "", self.title).split()
            if w.lower() not in ("a", "an", "the", "on", "in", "for", "and", "of", "to")
        ]
        title_part = title_words[0].capitalize() if title_words else "Paper"

        self.cite_key = f"{author_part}{year_part}{title_part}"
        return self.cite_key

    def to_bibtex(self) -> str:
        """Render to valid BibTeX entry string."""
        cite_key = self.generate_cite_key()
        entry_type = self.type.lower() if self.type else "article"

        # Format authors: "Author One and Author Two"
        authors_str = " and ".join(self.author) if self.author else "Unknown"

        fields = [
            ("title", f"{{{{{self.title}}}}}"),
            ("author", f"{{{authors_str}}}"),
        ]

        if self.year:
            fields.append(("year", f"{{{self.year}}}"))
        if self.journal:
            fields.append(("journal", f"{{{self.journal}}}"))
        if self.volume:
            fields.append(("volume", f"{{{self.volume}}}"))
        if self.number:
            fields.append(("number", f"{{{self.number}}}"))
        if self.pages:
            fields.append(("pages", f"{{{self.pages}}}"))
        if self.publisher:
            fields.append(("publisher", f"{{{self.publisher}}}"))
        if self.doi:
            fields.append(("doi", f"{{{self.doi}}}"))
        if self.url:
            fields.append(("url", f"{{{self.url}}}"))
        if self.issn:
            fields.append(("issn", f"{{{self.issn}}}"))
        if self.keywords:
            fields.append(("keywords", f"{{{', '.join(self.keywords)}}}"))

        lines = [f"@{entry_type}{{{cite_key},"]
        for k, v in fields:
            lines.append(f"  {k} = {v},")
        lines.append("}\n")

        return "\n".join(lines)

    def save(self, filepath: Path) -> Path:
        """Save this Bib entry to a .bib file."""
        filepath.parent.mkdir(parents=True, exist_ok=True)
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(self.to_bibtex())
        return filepath

    def append_to(self, filepath: Path) -> Path:
        """Append this Bib entry to an existing references .bib file."""
        filepath.parent.mkdir(parents=True, exist_ok=True)
        with open(filepath, "a", encoding="utf-8") as f:
            f.write(self.to_bibtex())
        return filepath
