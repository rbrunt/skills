from decimal import Decimal

from pricing import Line, order_total


def test_empty_order_costs_nothing():
    assert order_total([]) == Decimal("0")


def test_order_total_sums_each_line():
    lines = [Line("apple", Decimal("0.50"), 3), Line("pear", Decimal("0.75"), 2)]
    assert order_total(lines) == Decimal("3.00")
