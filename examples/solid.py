"""SOLID — all 5 principles, before/after in one runnable file.

Run:  python3 examples/solid.py
Each check prints PASS; any failure raises AssertionError.
"""

from dataclasses import dataclass, field
from typing import Protocol


# --- S — Single Responsibility: one reason to change each.
@dataclass
class Invoice:
    items: list[float] = field(default_factory=list)

    def total(self) -> float:
        return sum(self.items)


class InvoiceRepository:
    def __init__(self) -> None:
        self.saved: list[Invoice] = []

    def save(self, invoice: Invoice) -> None:
        self.saved.append(invoice)


class InvoicePrinter:
    def render(self, invoice: Invoice) -> str:
        return f"TOTAL: {invoice.total():.2f}"


# --- O — Open/Closed + L — Liskov: new shapes are new classes; the
# --- calculator never changes. Square and Rectangle are siblings, NOT
# --- parent/child — Square is not a Rectangle (set_width contract).
class Shape(Protocol):
    def area(self) -> float:
        ...


class Circle:
    def __init__(self, radius: float) -> None:
        self.radius = radius

    def area(self) -> float:
        return 3.14159 * self.radius ** 2


class Square:
    def __init__(self, side: float) -> None:
        self.side = side

    def area(self) -> float:
        return self.side ** 2


class Rectangle:
    def __init__(self, width: float, height: float) -> None:
        self.width = width
        self.height = height

    def area(self) -> float:
        return self.width * self.height


class AreaCalculator:
    def total(self, shapes: list[Shape]) -> float:
        return sum(s.area() for s in shapes)


# --- I — Interface Segregation: small, role-specific protocols.
class Workable(Protocol):
    def work(self) -> str:
        ...


class Eatable(Protocol):
    def eat(self) -> str:
        ...


class Human:
    def work(self) -> str:
        return "human works"

    def eat(self) -> str:
        return "human eats"


class Robot:
    def work(self) -> str:
        return "robot works"
    # No eat() — Robot is not forced to implement what it does not do.


# --- D — Dependency Inversion: high-level OrderService depends on
# --- abstractions, injected through the constructor.
class PaymentGateway(Protocol):
    def charge(self, amount: float) -> bool:
        ...


class OrderRepository(Protocol):
    def save(self, order_id: str) -> None:
        ...


class FakeGateway:
    def __init__(self) -> None:
        self.charged: list[float] = []

    def charge(self, amount: float) -> bool:
        self.charged.append(amount)
        return True


class MemoryOrderRepository:
    def __init__(self) -> None:
        self.saved: list[str] = []

    def save(self, order_id: str) -> None:
        self.saved.append(order_id)


class OrderService:
    def __init__(self, gateway: PaymentGateway, repo: OrderRepository) -> None:
        self.gateway = gateway
        self.repo = repo

    def place_order(self, order_id: str, amount: float) -> bool:
        if not self.gateway.charge(amount):
            return False
        self.repo.save(order_id)
        return True


def main() -> None:
    # SRP
    invoice = Invoice([10.0, 20.0, 5.0])
    repo = InvoiceRepository()
    repo.save(invoice)
    assert invoice.total() == 35.0
    assert InvoicePrinter().render(invoice) == "TOTAL: 35.00"
    assert len(repo.saved) == 1
    print("PASS: SRP — Invoice (rules), InvoiceRepository (persistence), "
          "InvoicePrinter (output) each have one reason to change")

    # OCP + LSP
    calc = AreaCalculator()
    assert abs(calc.total([Circle(1.0), Square(2.0), Rectangle(2.0, 3.0)])
               - (3.14159 + 4.0 + 6.0)) < 0.001
    # Adding a new shape means adding a class — the calculator is untouched.
    print("PASS: OCP/LSP — new shapes are new classes; Square and Rectangle "
          "are siblings, both substitutable as Shape")

    # ISP
    assert Human().eat() == "human eats"
    assert Robot().work() == "robot works"
    assert not hasattr(Robot(), "eat")
    print("PASS: ISP — Robot implements Workable only, never stubs eat()")

    # DIP
    gateway = FakeGateway()
    order_repo = MemoryOrderRepository()
    service = OrderService(gateway, order_repo)
    assert service.place_order("ORD-1", 49.99) is True
    assert gateway.charged == [49.99] and order_repo.saved == ["ORD-1"]
    print("PASS: DIP — OrderService depends on injected abstractions; "
          "testable with fakes, no concrete Stripe/MySQL inside")


if __name__ == "__main__":
    main()
