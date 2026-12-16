"""Price analysis report generator for book-tracker."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

DEFAULT_DATA_PATH = Path(__file__).parent / "books.json"


def load_books(path: Path = DEFAULT_DATA_PATH) -> list[dict[str, Any]]:
    """Load book records from a JSON file."""
    with path.open("r", encoding="utf-8") as file:
        data = json.load(file)
    if not isinstance(data, list):
        raise ValueError("Expected books.json to contain a JSON list.")
    return data


def calculate_average_price(books: list[dict[str, Any]]) -> float:
    """Return the average price of the given books, or 0.0 if empty."""
    if not books:
        return 0.0
    total_price = sum(float(book["price"]) for book in books)
    return total_price / len(books)


def find_cheapest_book(books: list[dict[str, Any]]) -> dict[str, Any] | None:
    """Return the cheapest book record, or None if the list is empty."""
    if not books:
        return None
    return min(books, key=lambda book: float(book["price"]))


def count_five_star_books(books: list[dict[str, Any]]) -> int:
    """Return the number of books with a 5-star rating."""
    return sum(1 for book in books if book["rating"] == 5)


def get_category_statistics(
    books: list[dict[str, Any]],
) -> dict[str, dict[str, int | float]]:
    """Return book count and average price for each category."""
    grouped: dict[str, list[dict[str, Any]]] = {}
    for book in books:
        category = str(book["category"])
        grouped.setdefault(category, []).append(book)

    stats: dict[str, dict[str, int | float]] = {}
    for category, category_books in grouped.items():
        stats[category] = {
            "count": len(category_books),
            "average_price": calculate_average_price(category_books),
        }
    return stats


def format_price(price: float) -> str:
    """Format a numeric GBP price with the pound symbol and two decimals."""
    return f"£{price:.2f}"


def generate_report(books: list[dict[str, Any]]) -> str:
    """Build a human-readable price analysis report from a list of books."""
    total_books = len(books)
    average_price = calculate_average_price(books)
    cheapest_book = find_cheapest_book(books)
    five_star_count = count_five_star_books(books)
    category_stats = get_category_statistics(books)

    lines = [
        "Book Tracker Price Analysis Report",
        "=" * 34,
        f"Total books: {total_books}",
        f"Average price: {format_price(average_price)}",
    ]

    if cheapest_book is not None:
        lines.append(
            f"Cheapest book: {cheapest_book['title']} "
            f"({format_price(float(cheapest_book['price']))})"
        )
    else:
        lines.append("Cheapest book: N/A")

    lines.append(f"5-star books: {five_star_count}")
    lines.append("")
    lines.append("Category Breakdown:")

    if category_stats:
        for category, stats in category_stats.items():
            count = stats["count"]
            avg = float(stats["average_price"])
            lines.append(
                f"  - {category}: {count} books | Average price: {format_price(avg)}"
            )
    else:
        lines.append("  No categories found.")

    return "\n".join(lines)


def main(data_path: Path = DEFAULT_DATA_PATH) -> int:
    """Load books.json, print the report, and return an exit status code."""
    try:
        books = load_books(data_path)
    except FileNotFoundError:
        print(
            f"Error: '{data_path.name}' was not found. "
            "Please collect the book data first before running the report."
        )
        return 1

    print(generate_report(books))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
