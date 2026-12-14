from decimal import Decimal

import pytest

from orders import OrderLine, order_total, subtotal


def test_regular_total() -> None:
    assert order_total([OrderLine(Decimal("20"), 2)], "regular",
                       Decimal("0"), "local") == Decimal("45.00")


def test_vip_and_voucher() -> None:
    assert order_total([OrderLine(Decimal("100"), 1)], "vip",
                       Decimal("15"), "national") == Decimal("90.00")


def test_nonnegative_discounted_subtotal() -> None:
    assert order_total([OrderLine(Decimal("1"), 1)], "employee",
                       Decimal("50"), "local") == Decimal("5.00")


def test_invalid_line() -> None:
    with pytest.raises(ValueError):
        OrderLine(Decimal("-1"), 2)


def test_empty_subtotal() -> None:
    assert subtotal([]) == Decimal("0")
