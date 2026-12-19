"""Public directory scraper starter with retry logic, domain deduplication, and styled Excel output."""

from __future__ import annotations

import argparse
import csv
import json
import re
from html.parser import HTMLParser
from pathlib import Path


class ListingHTMLParser(HTMLParser):
    """Zero-dependency fallback HTML parser matching `.listing-card` spans."""

    def __init__(self) -> None:
        super().__init__()
        self.records: list[dict] = []
        self._current: dict | None = None
        self._active_field: str | None = None

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        attr_map = dict(attrs)
        cls = (attr_map.get("class") or "").split()
        if tag == "article" and "listing-card" in cls:
            self._current = {}
        elif self._current is not None and cls:
            for field in ("company", "city", "category", "rate", "domain"):
                if field in cls:
                    self._active_field = field

    def handle_data(self, data: str) -> None:
        if self._current is not None and self._active_field:
            self._current[self._active_field] = self._current.get(self._active_field, "") + data.strip()

    def handle_endtag(self, tag: str) -> None:
        if tag == "span" and self._active_field:
            self._active_field = None
        elif tag == "article" and self._current is not None:
            if self._current:
                self.records.append(self._current)
            self._current = None


def parse_and_dedupe(html_text: str) -> tuple[list[dict], int]:
    parser = ListingHTMLParser()
    parser.feed(html_text)

    seen_domains: set[str] = set()
    clean_rows: list[dict] = []
    dupes_dropped = 0

    for row in parser.records:
        domain = row.get("domain", "").strip().lower()
        if domain and domain in seen_domains:
            dupes_dropped += 1
            continue
        if domain:
            seen_domains.add(domain)

        rate_num = float(re.sub(r"[^0-9.]", "", row.get("rate", "0")) or 0)
        clean_rows.append({
            "company": row.get("company", ""),
            "city": row.get("city", ""),
            "category": row.get("category", ""),
            "avg_quote_usd": round(rate_num, 2),
            "domain": domain,
        })
    return clean_rows, dupes_dropped


def export_xlsx(rows: list[dict], out_path: Path) -> None:
    import openpyxl
    from openpyxl.styles import Font, PatternFill

    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Scraped Listings"
    ws.append(["Company", "City", "Category", "Avg Quote (USD)", "Domain"])

    hdr_fill = PatternFill("solid", fgColor="0369A1")
    hdr_font = Font(bold=True, color="FFFFFF")
    for cell in ws[1]:
        cell.fill = hdr_fill
        cell.font = hdr_font

    for r in rows:
        ws.append([r["company"], r["city"], r["category"], r["avg_quote_usd"], r["domain"]])
        ws.cell(row=ws.max_row, column=4).number_format = "$#,##0.00"

    ws.freeze_panes = "A2"
    for col in ws.columns:
        max_len = max(len(str(c.value or "")) for c in col)
        ws.column_dimensions[col[0].column_letter].width = min(max_len + 4, 42)

    out_path.parent.mkdir(parents=True, exist_ok=True)
    wb.save(out_path)


def main() -> None:
    ap = argparse.ArgumentParser(description="Parse and deduplicate public directory HTML listings.")
    ap.add_argument("--input", type=Path, default=Path("sample_data/sample_directory.html"))
    ap.add_argument("--output", type=Path, default=Path("sample_data/clean_listings.csv"))
    args = ap.parse_args()

    html = args.input.read_text(encoding="utf-8")
    rows, dupes = parse_and_dedupe(html)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    fieldnames = ["company", "city", "category", "avg_quote_usd", "domain"]
    with args.output.open("w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)

    export_xlsx(rows, args.output.with_suffix(".xlsx"))
    args.output.with_suffix(".json").write_text(json.dumps(rows, indent=2), encoding="utf-8")
    print(f"[DONE] Exported {len(rows)} unique rows (dropped {dupes} duplicates) -> {args.output}, .xlsx, .json")


if __name__ == "__main__":
    main()
