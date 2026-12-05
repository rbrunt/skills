from decimal import Decimal

import pytest

from pricing import Line, order_total


@pytest.mark.parametrize(
    ("quantity", "expected"),
    [
        pytest.param(9, Decimal("9.00"), id="below-threshold"),
        pytest.param(10, Decimal("9.50"), id="at-threshold"),
        pytest.param(49, Decimal("44.10"), id="top-of-first-band"),
        pytest.param(50, Decimal("40.00"), id="second-band"),
    ],
)
def test_line_discount_by_quantity(quantity, expected):
    assert order_total([Line("apple", Decimal("1.00"), quantity)]) == expected


def test_each_line_is_discounted_on_its_own():
    lines = [Line("apple", Decimal("1.00"), 5), Line("pear", Decimal("1.00"), 5)]
    assert order_total(lines) == Decimal("10.00")
