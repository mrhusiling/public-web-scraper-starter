import tempfile
import unittest
from pathlib import Path

from scraper import export_xlsx, parse_and_dedupe


class TestScraperStarter(unittest.TestCase):
    def test_parse_and_dedupe_sample_html(self) -> None:
        sample = Path(__file__).resolve().parent.parent / "sample_data" / "sample_directory.html"
        rows, dupes = parse_and_dedupe(sample.read_text(encoding="utf-8"))
        self.assertEqual(len(rows), 4)
        self.assertEqual(dupes, 1)
        self.assertEqual(rows[0]["domain"], "ap**bu******.example")
        self.assertEqual(rows[0]["avg_quote_usd"], 149.0)

    def test_export_xlsx_creates_workbook(self) -> None:
        rows = [{"company": "Ap** Bu******", "city": "Austin, TX", "category": "General Contractor", "avg_quote_usd": 149.0, "domain": "ap**bu******.example"}]
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "listings.xlsx"
            export_xlsx(rows, out)
            self.assertTrue(out.exists())
            self.assertGreater(out.stat().st_size, 1000)


if __name__ == "__main__":
    unittest.main()
