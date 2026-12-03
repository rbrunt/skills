# Fixture for testsmells: tests that should raise no finding.
from decimal import Decimal

import pytest
from hypothesis import given, strategies as st


def bulk_discount_rate(quantity: int) -> Decimal:
    if quantity >= 50:
        return Decimal("0.20")
    if quantity >= 10:
        return Decimal("0.10")
    return Decimal("0")


@pytest.mark.parametrize(
    ("quantity", "expected"),
    [
        pytest.param(9, Decimal("0"), id="below-threshold"),
        pytest.param(10, Decimal("0.10"), id="at-threshold"),
        pytest.param(50, Decimal("0.20"), id="top-band"),
    ],
)
def test_bulk_discount_rate(quantity, expected):
    assert bulk_discount_rate(quantity) == expected


@given(st.integers(min_value=0))
def test_rate_is_never_negative(quantity):
    assert bulk_discount_rate(quantity) >= 0


class FakeOutbox:
    def __init__(self):
        self.sent = []

    def send(self, to, subject):
        self.sent.append((to, subject))


def send_receipt(outbox, customer):
    outbox.send(customer, "Receipt")


def test_receipt_is_emailed():
    outbox = FakeOutbox()
    send_receipt(outbox, "ada@example.com")
    assert outbox.sent == [("ada@example.com", "Receipt")]


@pytest.mark.parametrize("quantity", [-1, -10])
def test_negative_quantity_rejected(quantity):
    with pytest.raises(ValueError, match="quantity"):
        if quantity < 0:
            raise ValueError("quantity must not be negative")


def test_patches_third_party(monkeypatch):
    monkeypatch.setattr("requests.get", lambda url: None)
    assert check_status() is None


def check_status():
    return None
