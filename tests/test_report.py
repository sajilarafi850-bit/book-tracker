"""Unit tests for report.py."""

import pytest

from report import (
    calculate_average_price,
    count_five_star_books,
    find_cheapest_book,
    get_category_statistics,
)

SAMPLE_BOOKS = [
    {
        "title": "Mountain Trails",
        "category": "Travel",
        "price": 20.00,
        "rating": 5,
        "in_stock": True,
    },
    {
        "title": "City Walks",
        "category": "Travel",
        "price": 30.00,
        "rating": 3,
        "in_stock": True,
    },
    {
        "title": "Midnight Clue",
        "category": "Mystery",
        "price": 12.50,
        "rating": 5,
        "in_stock": True,
    },
    {
        "title": "Quantum Basics",
        "category": "Science",
        "price": 37.50,
        "rating": 4,
        "in_stock": False,
    },
]


def test_calculate_average_price() -> None:
    """Average price should match the mean of all sample book prices."""
    assert calculate_average_price(SAMPLE_BOOKS) == pytest.approx(25.00)
    # assert check karta hai ke expected aur actual result match karte hain


def test_find_cheapest_book() -> None:
    """Cheapest book should be the record with the lowest numeric price."""
    cheapest = find_cheapest_book(SAMPLE_BOOKS)
    assert cheapest is not None
    assert cheapest["title"] == "Midnight Clue"
    assert cheapest["price"] == 12.50


def test_count_five_star_books() -> None:
    """Five-star count should match the number of books rated 5."""
    assert count_five_star_books(SAMPLE_BOOKS) == 2


def test_count_five_star_books_when_none() -> None:
    """Five-star count should return 0 when no books have a 5-star rating."""
    books_without_five_stars = [
        {
            "title": "Quiet Harbor",
            "category": "Travel",
            "price": 18.00,
            "rating": 4,
            "in_stock": True,
        },
        {
            "title": "Hidden Passage",
            "category": "Mystery",
            "price": 22.00,
            "rating": 2,
            "in_stock": True,
        },
    ]
    assert count_five_star_books(books_without_five_stars) == 0


def test_get_category_statistics() -> None:
    """Category statistics should return accurate counts and average prices."""
    stats = get_category_statistics(SAMPLE_BOOKS)

    assert set(stats.keys()) == {"Travel", "Mystery", "Science"}

    assert stats["Travel"]["count"] == 2
    assert stats["Travel"]["average_price"] == pytest.approx(25.00)

    assert stats["Mystery"]["count"] == 1
    assert stats["Mystery"]["average_price"] == pytest.approx(12.50)

    assert stats["Science"]["count"] == 1
    assert stats["Science"]["average_price"] == pytest.approx(37.50)
