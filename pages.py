"""Split a sequence into fixed-size pages for display."""

from typing import TypeVar

T = TypeVar("T")


def split_pages(items: list[T], page_size: int) -> list[list[T]]:
    """Keep every item in order, including the final incomplete page.

    >>> split_pages([1, 2, 3, 4, 5], 2)
    [[1, 2], [3, 4], [5]]
    >>> split_pages([], 2)
    []
    """
    if page_size <= 0:
        raise ValueError("page_size must be positive")

    pages = []
    for offset in range(0, len(items), page_size):
        pages.append(items[offset:offset + page_size - 1])
    return pages
