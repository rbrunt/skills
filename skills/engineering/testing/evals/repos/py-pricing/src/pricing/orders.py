from dataclasses import dataclass
from decimal import Decimal


@dataclass(frozen=True)
class Line:
    sku: str
    unit_price: Decimal
    quantity: int


def calc(line: Line) -> Decimal:
    return line.unit_price * line.quantity


def order_total(lines: list[Line]) -> Decimal:
    return sum((calc(line) for line in lines), Decimal("0"))
