import json
import tempfile
import unittest
from pathlib import Path

from PaperFetcher.models.Task import Task, InputType
from PaperFetcher.models.Bib import Bib
from PaperFetcher.models.PaperRecord import PaperRecord
from PaperFetcher.providers.base import BaseProvider
from PaperFetcher.providers.registry import ProviderRegistry
from PaperFetcher.providers.OpenAlex import OpenAlexProvider
from PaperFetcher.downloader import StreamDownloader


class TestTaskIngestion(unittest.TestCase):
    def test_import_json_formats(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            f1 = Path(tmpdir) / "tasks_list.json"
            f1.write_text(json.dumps([
                {"input-type": "doi_url", "value": "https://doi.org/10.1016/j.is.2025.102537"},
                {"input_type": "doi", "value": "10.1007/s11280-025-01336-0"},
                {"type": "search_query", "value": "JSON query optimization"},
            ]), encoding="utf-8")

            tasks = Task.import_from_json(f1)
            self.assertEqual(len(tasks), 3)
            self.assertEqual(tasks[0].input_type, InputType.DOI_URL)
            self.assertEqual(tasks[0].get_clean_doi(), "10.1016/j.is.2025.102537")
            self.assertEqual(tasks[1].input_type, InputType.DOI)
            self.assertEqual(tasks[1].get_clean_doi(), "10.1007/s11280-025-01336-0")
            self.assertEqual(tasks[2].input_type, InputType.SEARCH_QUERY)

    def test_import_single_object(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            f2 = Path(tmpdir) / "task_single.json"
            f2.write_text(json.dumps(
                {"input_type": "doi", "value": "10.1234/test"}
            ), encoding="utf-8")

            tasks = Task.import_from_json(f2)
            self.assertEqual(len(tasks), 1)
            self.assertEqual(tasks[0].value, "10.1234/test")


class TestBibModel(unittest.TestCase):
    def test_generate_cite_key_and_bibtex(self):
        bib = Bib(
            title="A JSON document algebra for query optimization",
            doi="10.1016/j.is.2025.102537",
            url="https://doi.org/10.1016/j.is.2025.102537",
            year="2025",
            author=["Llano-Ríos, Tomás F.", "Badia, Antonio"],
            journal="Information Systems",
            volume="132",
            pages="102537",
            keywords=["json", "database"]
        )
        cite_key = bib.generate_cite_key()
        self.assertTrue(cite_key.startswith("LlanoRos2025JSON") or "Llano" in cite_key)

        bibtex = bib.to_bibtex()
        self.assertIn("@article{", bibtex)
        self.assertIn("title = {{A JSON document algebra for query optimization}}", bibtex)
        self.assertIn("doi = {10.1016/j.is.2025.102537}", bibtex)


class TestProviderRegistry(unittest.TestCase):
    def test_openalex_registered(self):
        providers = ProviderRegistry.list_providers()
        self.assertIn("openalex", providers)
        prov = ProviderRegistry.get("openalex")
        self.assertIsInstance(prov, OpenAlexProvider)


class TestOpenAlexParser(unittest.TestCase):
    def test_parse_work_json(self):
        prov = OpenAlexProvider(api_key="test")
        sample_data = {
            "id": "https://openalex.org/W123",
            "doi": "https://doi.org/10.1007/test",
            "title": "Sample Paper",
            "publication_year": 2024,
            "authorships": [{"author": {"display_name": "Alice Smith"}}],
            "primary_location": {
                "source": {"display_name": "Journal of Testing", "host_organization_name": "Test Org"},
                "pdf_url": "https://example.com/test.pdf"
            },
            "best_oa_location": {
                "pdf_url": "https://example.com/test.pdf",
                "landing_page_url": "https://example.com/landing"
            }
        }
        rec = prov._parse_work_json(sample_data)
        self.assertIsNotNone(rec)
        self.assertEqual(rec.title, "Sample Paper")
        self.assertEqual(rec.pdf_url, "https://example.com/test.pdf")
        self.assertEqual(rec.bib.year, "2024")
        self.assertEqual(rec.bib.journal, "Journal of Testing")


class TestDownloaderValidation(unittest.TestCase):
    def test_pdf_magic_bytes_check(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            valid_pdf = Path(tmpdir) / "valid.pdf"
            valid_pdf.write_bytes(b"%PDF-1.7\n" + b"x" * 200)

            invalid_html = Path(tmpdir) / "invalid.pdf"
            invalid_html.write_bytes(b"<!DOCTYPE html><html><body>Error</body></html>" + b"x" * 200)

            self.assertTrue(StreamDownloader.is_valid_pdf_file(valid_pdf))
            self.assertFalse(StreamDownloader.is_valid_pdf_file(invalid_html))


if __name__ == "__main__":
    unittest.main()
