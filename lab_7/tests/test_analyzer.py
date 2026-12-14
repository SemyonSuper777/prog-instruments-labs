import pytest

from analyzer import Event, category_totals, totals_fast, totals_slow


@pytest.mark.parametrize("users", [[], [1], [1, 3], [3, 3]])
def test_algorithms_agree(users: list[int]) -> None:
    events = [
        Event(1, 10, "food"),
        Event(2, 20, "travel"),
        Event(1, -3, "food"),
    ]
    assert totals_fast(events, users) == totals_slow(events, users)


def test_category_totals() -> None:
    assert category_totals([Event(1, 4, "A"), Event(2, 2, "A")]) == {"A": 6}
