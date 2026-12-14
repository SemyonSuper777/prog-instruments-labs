import pytest

from quality_demo import Product, inventory_value, low_stock


def test_inventory_value() -> None:
    assert inventory_value([Product("A", 125, 3), Product("B", 20, 2)]) == 415


def test_low_stock_is_sorted() -> None:
    assert low_stock([Product("Z", 5, 1), Product("A", 7, 1)]) == ["A", "Z"]


def test_invalid_product() -> None:
    with pytest.raises(ValueError):
        Product("", 100, 1)
