"""Index and query event histories: baseline and optimized variants."""

from collections import defaultdict
from dataclasses import dataclass


@dataclass(frozen=True)
class Event:
    user_id: int
    amount: int
    category: str


def totals_slow(events: list[Event], users: list[int]) -> dict[int, int]:
    """Baseline O(users * events) implementation."""
    result = {}
    for user in users:
        result[user] = sum(event.amount for event in events if event.user_id == user)
    return result


def totals_fast(events: list[Event], users: list[int]) -> dict[int, int]:
    """O(events + users) implementation, aggregating once."""
    totals: dict[int, int] = defaultdict(int)
    for event in events:
        totals[event.user_id] += event.amount
    return {user: totals[user] for user in users}


def category_totals(events: list[Event]) -> dict[str, int]:
    totals: dict[str, int] = defaultdict(int)
    for event in events:
        totals[event.category] += event.amount
    return dict(totals)
