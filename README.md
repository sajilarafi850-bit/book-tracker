# Book Tracker

## 1. Project Overview

**Book Tracker** is a Python project built for the FDE Week 7 assignment. It collects competitor book prices from [Books to Scrape](https://books.toscrape.com/) using the Firecrawl MCP server, stores the structured book records in `books.json`, and generates a Python price analysis report from that data.

## 2. Technologies Used

- **Python** — Core language for data loading, price analysis, and reporting.
- **uv** — Fast Python project and dependency manager.
- **Firecrawl MCP** — Used to map the website and scrape individual category pages.
- **pytest** — Automated unit testing framework.

## 3. Project Structure

```text
book-tracker/
├── AGENTS.md
├── CLAUDE.md
├── README.md
├── books.json
├── pyproject.toml
├── report.py
└── tests/
    └── test_report.py
```

- `AGENTS.md` — Agent instructions, common commands, and project constraints.
- `CLAUDE.md` — Instructor's required project brief and assignment rules.
- `README.md` — Full project documentation, setup instructions, verification notes, and expected results.
- `books.json` — Structured JSON list of the 57 scraped books across Travel, Mystery, and Science.
- `report.py` — Pure Python script that reads `books.json` and calculates price and rating statistics.
- `tests/test_report.py` — `pytest` unit tests verifying the calculation functions in `report.py`.
- `pyproject.toml` — Project metadata, Python version requirement, `pytest` configuration, and `uv` dependencies.

## 4. Installation and Setup

### Install `uv`

If you do not already have `uv` installed, install it following the [official uv installation guide](https://docs.astral.sh/uv/getting-started/installation/):

- **Windows (PowerShell)**:
  ```powershell
  powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
  ```
- **macOS / Linux**:
  ```bash
  curl -LsSf https://astral.sh/uv/install.sh | sh
  ```

### Set Up Project Dependencies

Navigate to the `book-tracker` directory and sync the environment:

```powershell
cd book-tracker
uv sync
```

This creates the local `.venv` virtual environment and installs development dependencies such as `pytest`.

## 5. Run the Report

Run the price analysis report from the `book-tracker` directory:

```powershell
uv run python report.py
```

### What the Report Displays

The report reads `books.json` and prints:

- **Total books** collected across all tracked categories.
- **Average price** across all books (formatted in GBP with `£` and two decimal places).
- **Cheapest book**, including its full title and price.
- **5-star books**, showing how many books have a 5-star rating.
- **Category breakdown**, showing the book count and average price for each category (`Travel`, `Mystery`, and `Science`).

If `books.json` is missing, `report.py` prints a clear message instructing you to collect the book data first and exits gracefully without a traceback.

## 6. Run Tests

Run the automated test suite from the `book-tracker` directory:

```powershell
uv run pytest
```

This runs the unit tests in `tests/test_report.py`, which test `calculate_average_price`, `find_cheapest_book`, `count_five_star_books` (with and without 5-star books), and `get_category_statistics` using small in-memory test records.

## 7. Collect Data Again

To refresh `books.json` from `https://books.toscrape.com/`:

1. **Configure the Firecrawl API key in your shell environment**:
   Set `FIRECRAWL_API_KEY` as an environment variable in your shell or MCP server configuration. Never hardcode, log, or commit your API key to any project file.
2. **Use Firecrawl Map before scraping**:
   Run Firecrawl Map on `https://books.toscrape.com/` to discover the exact category and pagination URLs before fetching any page content.
3. **Scrape only the three required categories**:
   Use Firecrawl Scrape individually on the discovered URLs for **Travel**, **Mystery**, and **Science** only:
   - `https://books.toscrape.com/catalogue/category/books/travel_2/index.html`
   - `https://books.toscrape.com/catalogue/category/books/mystery_3/index.html`
   - `https://books.toscrape.com/catalogue/category/books/mystery_3/page-2.html`
   - `https://books.toscrape.com/catalogue/category/books/science_22/index.html`
4. **Include all pagination pages**:
   Check every category for additional pages (for example, `Mystery` spans `index.html` and `page-2.html`) and scrape each page individually so no books are missed.
5. **Save the collected records in `books.json`**:
   Store all books as a JSON list where each record has exactly five keys:
   - `title` (full untruncated string)
   - `category` (string)
   - `price` (numeric float in pounds, without `£`)
   - `rating` (integer from `1` to `5`)
   - `in_stock` (boolean `true` or `false`)
6. **Verify the data before generating the report**:
   Check counts per category, total count, data types, absence of duplicates, and spot-check individual books against the live site before running `uv run python report.py`.

## 8. Data Verification

`books.json` was verified directly against the live category pages on `https://books.toscrape.com/` opened via Playwright:

- Travel: `https://books.toscrape.com/catalogue/category/books/travel_2/index.html`
- Mystery (Page 1): `https://books.toscrape.com/catalogue/category/books/mystery_3/index.html`
- Mystery (Page 2): `https://books.toscrape.com/catalogue/category/books/mystery_3/page-2.html`
- Science: `https://books.toscrape.com/catalogue/category/books/science_22/index.html`

### What Was Checked

- **Category & total counts**: Confirmed page result headers and rendered book counts match `books.json` exactly.
- **Book titles**: Compared all 57 titles in `books.json` against the full `title` attributes on the live pages to confirm none were truncated or missing.
- **Data types & schema**: Verified every record has numeric `price` values in GBP (no `£` symbol), integer `rating` values from `1` to `5`, and boolean `in_stock` values.
- **Field-by-field spot check**: Selected 3 books per category (9 total) and compared all five fields (`title`, `category`, `price`, `rating`, `in_stock`) individually against the live site.

### Books Checked Per Category

| Category | Pages Checked | Books Checked | Matches Live Site |
| --- | :---: | :---: | :---: |
| Travel | 1 | 11 | Yes (11 / 11) |
| Mystery | 2 | 32 (20 + 12) | Yes (32 / 32) |
| Science | 1 | 14 | Yes (14 / 14) |
| **Total** | **4** | **57** | **Yes (57 / 57)** |

### Field-by-Field Comparison (3 Books Per Category)

#### Travel

| Title | Category | Live Price / JSON `price` | Live Rating / JSON `rating` | Live Stock / JSON `in_stock` | Result |
| --- | --- | :---: | :---: | :---: | :---: |
| It's Only the Himalayas | Travel | £45.17 / `45.17` | Two / `2` | In stock / `true` | Match |
| A Summer In Europe | Travel | £44.34 / `44.34` | Two / `2` | In stock / `true` | Match |
| 1,000 Places to See Before You Die | Travel | £26.08 / `26.08` | Five / `5` | In stock / `true` | Match |

#### Mystery

| Title | Category | Live Price / JSON `price` | Live Rating / JSON `rating` | Live Stock / JSON `in_stock` | Result |
| --- | --- | :---: | :---: | :---: | :---: |
| Sharp Objects *(Page 1)* | Mystery | £47.82 / `47.82` | Four / `4` | In stock / `true` | Match |
| Boar Island (Anna Pigeon #19) *(Page 1)* | Mystery | £59.48 / `59.48` | Three / `3` | In stock / `true` | Match |
| 1st to Die (Women's Murder Club #1) *(Page 2)* | Mystery | £53.98 / `53.98` | One / `1` | In stock / `true` | Match |

#### Science

| Title | Category | Live Price / JSON `price` | Live Rating / JSON `rating` | Live Stock / JSON `in_stock` | Result |
| --- | --- | :---: | :---: | :---: | :---: |
| The Most Perfect Thing: Inside (and Outside) a Bird's Egg | Science | £42.96 / `42.96` | Four / `4` | In stock / `true` | Match |
| The Origin of Species | Science | £10.01 / `10.01` | Four / `4` | In stock / `true` | Match |
| The Selfish Gene | Science | £29.45 / `29.45` | One / `1` | In stock / `true` | Match |

### Errors Found and Corrections Made

- **Errors found**: None (0 discrepancies across all 57 titles, counts, data types, and the 9 field-by-field comparisons).
- **Corrections made**: None required; `books.json` required no edits.

## 9. Expected Results

Running `uv run python report.py` against the verified dataset produces the following expected metrics:

| Category | Books | Average Price |
| --- | :---: | :---: |
| Travel | 11 | £39.79 |
| Mystery | 32 | £31.72 |
| Science | 14 | £33.09 |
| **All** | **57** | **£33.61** |

- **Cheapest book**: `The Origin of Species` — `£10.01`
- **5-star books**: `8`
