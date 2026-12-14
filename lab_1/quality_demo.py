"""Inventory price calculator used to demonstrate static quality checks."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Product:
    sku: str
    price: int
    quantity: int

    def __post_init__(self) -> None:
        if not self.sku.strip():
            raise ValueError("SKU cannot be empty")
        if self.price < 0 or self.quantity < 0:
            raise ValueError("Price and quantity must be non-negative")


def inventory_value(products: list[Product]) -> int:
    """Return value in minor currency units, avoiding float arithmetic."""
    return sum(product.price * product.quantity for product in products)


def low_stock(products: list[Product], threshold: int = 5) -> list[str]:
    if threshold < 0:
        raise ValueError("Threshold must not be negative")
    return sorted(item.sku for item in products if item.quantity <= threshold)


def main() -> None:
    products = [Product("A-01", 1999, 3), Product("B-02", 549, 12)]
    print(f"Inventory value: {inventory_value(products)}")
    print(f"Low stock: {', '.join(low_stock(products))}")


if __name__ == "__main__":
    main()
