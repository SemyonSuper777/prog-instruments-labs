"""Refactored order pricing: explicit domain model and small pure functions."""

from dataclasses import dataclass
from decimal import Decimal
from typing import Literal

CustomerType = Literal["regular", "vip", "employee"]
ShippingRegion = Literal["local", "national", "international"]

MULTIPLIER: dict[CustomerType, Decimal] = {
    "regular": Decimal("1.00"),
    "vip": Decimal("0.90"),
    "employee": Decimal("0.80"),
}
SHIPPING: dict[ShippingRegion, Decimal] = {
    "local": Decimal("5.00"),
    "national": Decimal("15.00"),
    "international": Decimal("40.00"),
}
CENTS = Decimal("0.01")


@dataclass(frozen=True)
class OrderLine:
    unit_price: Decimal
    quantity: int

    def __post_init__(self) -> None:
        if self.unit_price < 0 or self.quantity < 0:
            raise ValueError("Price and quantity must be non-negative")

    @property
    def amount(self) -> Decimal:
        return self.unit_price * self.quantity


def subtotal(lines: list[OrderLine]) -> Decimal:
    return sum((line.amount for line in lines), Decimal("0"))


def discounted_subtotal(
    amount: Decimal,
    customer: CustomerType,
    voucher: Decimal = Decimal("0"),
) -> Decimal:
    if voucher < 0:
        raise ValueError("Voucher must not be negative")
    return max(Decimal("0"), amount * MULTIPLIER[customer] - voucher)


def order_total(
    lines: list[OrderLine],
    customer: CustomerType,
    voucher: Decimal,
    region: ShippingRegion,
) -> Decimal:
    return (
        discounted_subtotal(subtotal(lines), customer, voucher) + SHIPPING[region]
    ).quantize(CENTS)


if __name__ == "__main__":
    print(order_total([OrderLine(Decimal("19.99"), 2)], "vip",
                      Decimal("5.00"), "national"))
