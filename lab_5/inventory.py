"""Small stock management application with structured logging."""

import json
import logging
from dataclasses import asdict, dataclass
from pathlib import Path

LOGGER = logging.getLogger("inventory")


def configure_logging(level: int = logging.INFO) -> None:
    """Configure console logging once, without duplicate handlers."""
    if LOGGER.handlers:
        return
    handler = logging.StreamHandler()
    handler.setFormatter(
        logging.Formatter(
            "%(asctime)s %(levelname)s %(name)s %(message)s"
        )
    )
    LOGGER.addHandler(handler)
    LOGGER.setLevel(level)
    LOGGER.propagate = False


@dataclass
class StockItem:
    sku: str
    title: str
    quantity: int
    unit_price: int

    def __post_init__(self) -> None:
        if not self.sku.strip():
            raise ValueError("SKU required")
        if self.quantity < 0 or self.unit_price < 0:
            raise ValueError("Negative stock or price is not permitted")


class Inventory:
    def __init__(self) -> None:
        self._items: dict[str, StockItem] = {}
        LOGGER.info("inventory_initialized")

    def add_item(self, item: StockItem) -> None:
        if item.sku in self._items:
            LOGGER.warning("duplicate_sku sku=%s", item.sku)
            raise ValueError(f"SKU already exists: {item.sku}")
        self._items[item.sku] = item
        LOGGER.info("item_added sku=%s qty=%d", item.sku, item.quantity)

    def receive(self, sku: str, amount: int) -> None:
        if amount <= 0:
            LOGGER.warning("invalid_receive sku=%s amount=%d", sku, amount)
            raise ValueError("Amount must be positive")
        item = self.get_item(sku)
        item.quantity += amount
        LOGGER.info(
            "stock_received sku=%s amount=%d balance=%d",
            sku, amount, item.quantity,
        )

    def ship(self, sku: str, amount: int) -> None:
        if amount <= 0:
            LOGGER.warning("invalid_ship sku=%s amount=%d", sku, amount)
            raise ValueError("Amount must be positive")
        item = self.get_item(sku)
        if item.quantity < amount:
            LOGGER.error(
                "insufficient_stock sku=%s requested=%d available=%d",
                sku, amount, item.quantity,
            )
            raise ValueError("Insufficient stock")
        item.quantity -= amount
        LOGGER.info(
            "stock_shipped sku=%s amount=%d balance=%d",
            sku, amount, item.quantity,
        )
        if item.quantity < 5:
            LOGGER.warning("low_stock sku=%s balance=%d", sku, item.quantity)

    def get_item(self, sku: str) -> StockItem:
        try:
            return self._items[sku]
        except KeyError:
            LOGGER.error("unknown_sku sku=%s", sku)
            raise KeyError(f"Unknown SKU: {sku}") from None

    def inventory_value(self) -> int:
        value = sum(
            item.quantity * item.unit_price for item in self._items.values()
        )
        LOGGER.debug("inventory_value_calculated amount=%d", value)
        return value

    def export_json(self, path: Path) -> None:
        data = [asdict(item) for item in self._items.values()]
        path.write_text(
            json.dumps(data, ensure_ascii=False, indent=2),
            encoding="utf-8",
        )
        LOGGER.info("inventory_exported path=%s count=%d", path, len(data))

    def import_json(self, path: Path) -> None:
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
            items = [StockItem(**row) for row in data]
            if len({item.sku for item in items}) != len(items):
                raise ValueError("Duplicate SKUs in input file")
        except (OSError, ValueError, TypeError, KeyError) as error:
            LOGGER.exception("inventory_import_failed path=%s", path)
            raise ValueError("Cannot load inventory") from error
        self._items = {item.sku: item for item in items}
        LOGGER.info("inventory_imported path=%s count=%d", path, len(items))


def run_demo() -> None:
    configure_logging()
    inventory = Inventory()
    inventory.add_item(StockItem("PHONE-01", "Phone", 10, 25000))
    inventory.add_item(StockItem("CASE-01", "Case", 4, 800))
    inventory.receive("CASE-01", 3)
    inventory.ship("CASE-01", 4)
    print(f"Inventory value: {inventory.inventory_value()}")
    inventory.export_json(Path("inventory-output.json"))


if __name__ == "__main__":
    run_demo()
