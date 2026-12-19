[English](README.md) | [简体中文](README.zh-CN.md) | [العربية](README.ar.md)

# Public Web Directory Scraper Starter

[![CI](https://github.com/mrhusiling/public-web-scraper-starter/actions/workflows/ci.yml/badge.svg)](https://github.com/mrhusiling/public-web-scraper-starter/actions/workflows/ci.yml)
[![Live Demo](https://img.shields.io/badge/Interactive_Demo-mrhusiling.github.io-0284C7?style=flat-square)](https://mrhusiling.github.io/#demo-scraper)
[![Policy](https://img.shields.io/badge/Compliance-Public_Pages_Only-0B132B?style=flat-square)](https://github.com/mrhusiling)

> **Collect public business directories, product catalogs, and job boards into deduplicated, analysis-ready Excel spreadsheets—without duplicate branches or messy formatting.**

---

## Live Execution & Deliverable Preview

![Live Execution Demo](assets/demo.gif)

### Before (Raw HTML Listing Cards) → After (Deduplicated Styled Excel)

![Before and After Preview](assets/preview.png)

> **NDA & Ethical Policy:** Sample companies and domains are masked with `**`. All scraping pipelines target **strictly public, non-gated pages** with polite pacing—never bypassing logins, paywalls, or CAPTCHAs.

---

## Who Needs This & Client Pain Points

| Client Use Case | Manual Bottleneck | Automated Outcome |
| :--- | :--- | :--- |
| **B2B Sales & Lead Research** | Clicking through 100+ directory pages and copying company, city, and website fields | Extracts & deduplicates listings by normalized domain into clean `.xlsx` |
| **Market & Competitor Analysts** | Collecting product prices and categories across multi-page public catalogs | Outputs typed numeric price columns (`$#,##0.00`) + JSON feeds |
| **Recruiting & Talent Teams** | Tracking remote engineering openings across fragmented public boards | Standardized spreadsheet + optional reusable Python script |

---

## Features & Pipeline Architecture

```mermaid
flowchart LR
    A["Public Directory Pages"] --> B["HTML / Playwright Card Parser"]
    B --> C["Domain Normalization (lowercase)"]
    C --> D{"Domain Already Seen?"}
    D -- "Yes" --> E["Drop Duplicate & Count"]
    D -- "No" --> F["Parse Numeric Quote & Append"]
    F --> G["Styled .xlsx + utf-8-sig .csv + .json"]
```

- **Domain-Level Deduplication:** Automatically removes regional branch duplicates sharing the same normalized website domain.
- **Numeric Price Cleaning:** Strips `$` and commas so prices sort and calculate properly inside Excel.
- **Multi-Format Handoff:** Delivers styled `openpyxl` `.xlsx`, `utf-8-sig` `.csv`, and `.json` simultaneously.

---

## Core Code Highlights

```python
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
```

---

## Quick Start & Automated Tests

```bash
pip install -r requirements.txt
python scraper.py
python -m unittest discover -s tests -v
```

---

## Free 20-Row Sample on Your Target URL

Share any public directory or catalog URL via [mrhusiling.github.io](https://mrhusiling.github.io/#estimator) and receive a **free 20-row sample spreadsheet** first to verify field accuracy.
