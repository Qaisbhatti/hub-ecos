# Hub Ecos

Battery / energy storage component catalogue.

## What this is

Python scraper that collects structured data from **Hub Ecos**. Pages are fetched, parsed, and written to a JSON/CSV dataset.

## Script

- `hub_ecos_scraper.py` — entry point.

Run:

```bash
python hub_ecos_scraper.py
```

You may need to `pip install` the libraries the script imports (requests / httpx / playwright / selenium / pandas / beautifulsoup4 — see the top of the script).

## Data

- `hub_ecos_battery.json` — scraped output (~0.0 MB).

## Status

Personal scraping project. Code is provided as-is.

## Notes

- This project was written for educational purposes.
- Respect the target site's `robots.txt` and terms of service before re-running.
