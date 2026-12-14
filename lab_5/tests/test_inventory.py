import logging

import pytest

from inventory import Inventory, StockItem, configure_logging


def test_receive_and_ship(caplog: pytest.LogCaptureFixture) -> None:
    configure_logging(logging.DEBUG)
    stock = Inventory()
    stock.add_item(StockItem("A", "Apple", 5, 50))
    stock.receive("A", 2)
    stock.ship("A", 3)
    assert stock.get_item("A").quantity == 4


def test_insufficient_stock() -> None:
    stock = Inventory()
    stock.add_item(StockItem("A", "Apple", 1, 50))
    with pytest.raises(ValueError, match="Insufficient"):
        stock.ship("A", 5)


def test_duplicate_sku() -> None:
    stock = Inventory()
    stock.add_item(StockItem("A", "Apple", 1, 50))
    with pytest.raises(ValueError, match="exists"):
        stock.add_item(StockItem("A", "Apple", 1, 50))
