# AGENTS.md

## Project Purpose

`book-tracker` is a Python project for the FDE Week 7 assignment. It maps and scrapes book category pages from `https://books.toscrape.com/` using the connected Firecrawl MCP server, stores the extracted book records in `books.json`, and generates simple reports via `report.py`.

## Project Structure

- `AGENTS.md` — Agent instructions, common commands, and project rules.
- `CLAUDE.md` — Instructor's required project brief for assignment submission.
- `README.md` — Project overview and usage guide.
- `books.json` — Stored book data scraped from `books.toscrape.com` (empty until scraping is requested).
- `report.py` — Python script/module to load `books.json` and produce reports.
- `tests/test_report.py` — `pytest` unit tests for `report.py`.

## Common Commands

Run all commands from the `book-tracker/` directory:

- Install/sync dependencies:
  ```powershell
  uv sync
  ```
- Run the report script:
  ```powershell
  uv run python report.py
  ```
- Run tests:
  ```powershell
  uv run pytest
  ```

## Rules & Constraints

1. **Real data only**: Do not use dummy or manually invented book data.
2. **Target site restriction**: Do not scrape any website other than `https://books.toscrape.com/`.
3. **Firecrawl workflow**: Do not use Firecrawl Crawl. Always use Firecrawl Map first, then scrape only the required category pages.
4. **Secrets hygiene**: Never expose, log, commit, or save the Firecrawl API key.
5. **Numeric prices**: Store prices as numeric values in pounds (e.g., `float`), never as strings (e.g., `"£51.77"`).
6. **Keep it simple**: Do not build a frontend, dashboard, API, or database. Keep the implementation simple and understandable.
7. **Tooling**: Use Python with `uv` for dependency management, `pytest` for testing, and the existing connected Firecrawl MCP server (do not reinstall or reconfigure it).
