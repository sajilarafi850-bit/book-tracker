# CLAUDE.md — Project Brief (FDE Week 7 Assignment)

## Overview

`book-tracker` is a lightweight Python backend project that collects book data from `https://books.toscrape.com/` via the Firecrawl MCP server, saves the structured data in `books.json`, and generates reports from that data using `report.py`.

## Technical Requirements

- **Language**: Python
- **Project & Dependency Management**: `uv`
- **Testing**: `pytest` (dev dependency)
- **Scraping**: Existing connected Firecrawl MCP server
- **Target Website**: `https://books.toscrape.com/`

## Repository Layout

```text
book-tracker/
├── AGENTS.md
├── CLAUDE.md
├── README.md
├── books.json
├── report.py
└── tests/
    └── test_report.py
```

## Non-Negotiable Rules

- **No dummy data**: Never use dummy or manually invented book data.
- **Single target domain**: Do not scrape any website other than `https://books.toscrape.com/`.
- **Map before Scrape (no Crawl)**: Do not use Firecrawl Crawl. Use Firecrawl Map first, then scrape only the required category pages.
- **Protect credentials**: Never expose or save the Firecrawl API key in code, docs, logs, or committed files.
- **Numeric prices in GBP**: All book prices must be stored as numeric values in pounds, not strings.
- **Minimal scope**: Do not build a frontend, dashboard, API, or database. Keep the codebase simple, readable, and easy to understand.
- **MCP configuration**: Use the already-connected Firecrawl MCP server without reinstalling or reconfiguring it.

## Common Commands

```powershell
uv sync
uv run python report.py
uv run pytest
```
