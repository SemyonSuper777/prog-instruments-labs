from decimal import Decimal
from unittest.mock import Mock

import pytest

from shipping import Parcel, StaticRates, calculate_shipping, total_for_packages


@pytest.fixture
def rates() -> StaticRates:
    return StaticRates({"local": Decimal("5"), "far": Decimal("20")})


def test_regular_shipment(rates: StaticRates) -> None:
    parcel = Parcel(Decimal("2"), Decimal("100"))
    assert calculate_shipping(parcel, "local", rates) == Decimal("10.00")


def test_fragile_surcharge(rates: StaticRates) -> None:
    parcel = Parcel(Decimal("1"), Decimal("10"), fragile=True)
    assert calculate_shipping(parcel, "local", rates) == Decimal("10.50")


def test_insurance(rates: StaticRates) -> None:
    parcel = Parcel(Decimal("1"), Decimal("100"), fragile=False)
    assert calculate_shipping(parcel, "local", rates, insurance=True) == Decimal("9.50")


@pytest.mark.parametrize(
    ("weight", "value"),
    [
        (Decimal("0"), Decimal("10")),
        (Decimal("-1"), Decimal("10")),
        (Decimal("1"), Decimal("-10")),
    ],
)
def test_invalid_parcel(weight: Decimal, value: Decimal) -> None:
    with pytest.raises(ValueError):
        Parcel(weight, value)


def test_unknown_zone(rates: StaticRates) -> None:
    with pytest.raises(ValueError, match="Unknown zone"):
        calculate_shipping(Parcel(Decimal("1"), Decimal("0")), "moon", rates)


def test_negative_rate() -> None:
    rates = StaticRates({"bad": Decimal("-1")})
    with pytest.raises(ValueError, match="rate"):
        calculate_shipping(Parcel(Decimal("1"), Decimal("0")), "bad", rates)


def test_total_multiple_parcels(rates: StaticRates) -> None:
    parcels = [Parcel(Decimal("1"), Decimal("0")) for _ in range(3)]
    assert total_for_packages(parcels, "local", rates) == Decimal("22.50")


def test_empty_list(rates: StaticRates) -> None:
    assert total_for_packages([], "local", rates) == Decimal("0.00")


def test_rate_provider_is_mocked() -> None:
    provider = Mock()
    provider.rate_for.return_value = Decimal("7")
    parcel = Parcel(Decimal("2"), Decimal("0"))
    assert calculate_shipping(parcel, "any", provider) == Decimal("12.00")
    provider.rate_for.assert_called_once_with("any")
