# Public Web Directory Scraper Starter

[![CI](https://github.com/mrhusiling/public-web-scraper-starter/actions/workflows/ci.yml/badge.svg)](https://github.com/mrhusiling/public-web-scraper-starter/actions/workflows/ci.yml)

**Author:** Raymond Hu ([github.com/mrhusiling](https://github.com/mrhusiling)) | **Interactive Demo:** [mrhusiling.github.io/#demo-scraper](https://mrhusiling.github.io/#demo-scraper)

Clean, ethical web-data extraction starter demonstrating pagination structure, domain-level deduplication, numeric price normalization, and styled Excel (`.xlsx`) + `utf-8-sig` CSV/JSON exports.

## Compliance & Policy

- Targets **publicly accessible, non-gated web pages only**
- Respects polite request pacing and retry backoff
- Never bypasses authentication walls, paywalls, or CAPTCHAs
- Sample entities and domains are masked with `**` for NDA-grade privacy demonstration

## Quick Start

```bash
pip install -r requirements.txt
python scraper.py
python -m unittest discover -s tests -v
```
