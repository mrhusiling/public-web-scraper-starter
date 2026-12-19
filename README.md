# Public Web Directory Scraper Starter

**Author:** Raymond Hu ([github.com/mrhusiling](https://github.com/mrhusiling)) | **Interactive Demo:** [mrhusiling.github.io/#demo-scraper](https://mrhusiling.github.io/#demo-scraper)

Clean, ethical web-data extraction starter demonstrating pagination structure, domain-level deduplication, numeric price normalization, and Excel-safe CSV/JSON exports.

## Compliance & Policy

- Targets **publicly accessible, non-gated web pages only**
- Respects polite request pacing and retry backoff
- Never bypasses authentication walls, paywalls, or CAPTCHAs

## Quick Start

```bash
python scraper.py
# Outputs deduplicated rows to sample_data/clean_listings.csv and .json
```
