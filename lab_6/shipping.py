"""Shipping calculator designed for isolated pytest unit testing."""

from dataclasses import dataclass
from decimal import Decimal, ROUND_HALF_UP
from typing import Protocol

MONEY = Decimal("0.01")


class RateProvider(Protocol):
    def rate_for(self, zone: str) -> Decimal: ...


@dataclass(frozen=True)
class Parcel:
    weight_kg: Decimal
    declared_value: Decimal
    fragile: bool = False

    def __post_init__(self) -> None:
        if self.weight_kg <= 0:
            raise ValueError("Weight must be positive")
        if self.declared_value < 0:
            raise ValueError("Declared value must be non-negative")


class StaticRates:
    def __init__(self, rates: dict[str, Decimal]) -> None:
        self.rates = rates

    def rate_for(self, zone: str) -> Decimal:
        if zone not in self.rates:
            raise ValueError(f"Unknown zone: {zone}")
        return self.rates[zone]


def calculate_shipping(
    parcel: Parcel,
    zone: str,
    provider: RateProvider,
    *,
    insurance: bool = False,
) -> Decimal:
    base = provider.rate_for(zone)
    if base < 0:
        raise ValueError("Shipping rate must not be negative")
    surcharge = parcel.weight_kg * Decimal("2.50")
    fragile_fee = Decimal("3.00") if parcel.fragile else Decimal("0")
    insurance_fee = (
        parcel.declared_value * Decimal("0.02") if insurance else Decimal("0")
    )
    return (base + surcharge + fragile_fee + insurance_fee).quantize(
        MONEY, rounding=ROUND_HALF_UP
    )


def total_for_packages(
    packages: list[Parcel], zone: str, provider: RateProvider
) -> Decimal:
    if not packages:
        return Decimal("0.00")
    return sum(
        (calculate_shipping(parcel, zone, provider) for parcel in packages),
        Decimal("0.00"),
    )
