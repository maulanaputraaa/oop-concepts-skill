"""GoF design patterns — Strategy, Observer, Decorator, Factory Method,
Singleton. Runnable example.

Run:  python3 examples/design_patterns.py
Each check prints PASS; any failure raises AssertionError.
"""

from abc import ABC, abstractmethod


# --- Strategy: the algorithm is an injectable object behind an interface.
class DiscountStrategy(ABC):
    @abstractmethod
    def apply(self, amount: float) -> float:
        ...


class NoDiscount(DiscountStrategy):
    def apply(self, amount: float) -> float:
        return amount


class PercentageDiscount(DiscountStrategy):
    def __init__(self, percent: float) -> None:
        self.percent = percent

    def apply(self, amount: float) -> float:
        return amount * (1 - self.percent / 100)


class Checkout:
    def __init__(self, discount: DiscountStrategy) -> None:
        self.discount = discount  # swappable at runtime

    def total(self, amount: float) -> float:
        return self.discount.apply(amount)


# --- Observer: a subject notifies all dependents on change.
class Stock:
    def __init__(self, symbol: str, price: float) -> None:
        self.symbol = symbol
        self._price = price
        self._observers: list[object] = []

    def attach(self, observer: object) -> None:
        self._observers.append(observer)

    def set_price(self, price: float) -> None:
        self._price = price
        for observer in self._observers:
            observer.update(self.symbol, self._price)  # type: ignore[attr-defined]


class PriceDisplay:
    def __init__(self) -> None:
        self.seen: list[tuple[str, float]] = []

    def update(self, symbol: str, price: float) -> None:
        self.seen.append((symbol, price))


# --- Decorator: wrap an object with the same interface to add behavior.
class Coffee(ABC):
    @abstractmethod
    def cost(self) -> float:
        ...

    @abstractmethod
    def description(self) -> str:
        ...


class SimpleCoffee(Coffee):
    def cost(self) -> float:
        return 2.00

    def description(self) -> str:
        return "coffee"


class MilkDecorator(Coffee):
    def __init__(self, wrapped: Coffee) -> None:
        self.wrapped = wrapped

    def cost(self) -> float:
        return self.wrapped.cost() + 0.50

    def description(self) -> str:
        return self.wrapped.description() + ", milk"


class SugarDecorator(Coffee):
    def __init__(self, wrapped: Coffee) -> None:
        self.wrapped = wrapped

    def cost(self) -> float:
        return self.wrapped.cost() + 0.25

    def description(self) -> str:
        return self.wrapped.description() + ", sugar"


# --- Factory Method: creation deferred to subclasses.
class Document(ABC):
    @abstractmethod
    def render(self) -> str:
        ...


class PdfDocument(Document):
    def render(self) -> str:
        return "PDF bytes"


class HtmlDocument(Document):
    def render(self) -> str:
        return "<html/>"


class DocumentCreator(ABC):
    @abstractmethod
    def create_document(self) -> Document:
        ...

    def export(self) -> str:
        return self.create_document().render()


class PdfCreator(DocumentCreator):
    def create_document(self) -> Document:
        return PdfDocument()


class HtmlCreator(DocumentCreator):
    def create_document(self) -> Document:
        return HtmlDocument()


# --- Singleton: one instance, via __new__. (In real code, prefer a
# --- module-level instance — a Singleton class is rarely needed.)
class Config:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.settings = {}
        return cls._instance


def main() -> None:
    # Strategy
    checkout = Checkout(PercentageDiscount(10))
    assert checkout.total(100.0) == 90.0
    checkout.discount = NoDiscount()  # swapped without editing Checkout
    assert checkout.total(100.0) == 100.0
    print("PASS: Strategy — discount swapped at runtime, Checkout untouched")

    # Observer
    stock = Stock("ACME", 10.0)
    display = PriceDisplay()
    stock.attach(display)
    stock.set_price(12.5)
    assert display.seen == [("ACME", 12.5)]
    print("PASS: Observer — price change notified all attached observers")

    # Decorator
    coffee: Coffee = SugarDecorator(MilkDecorator(SimpleCoffee()))
    assert coffee.cost() == 2.75
    assert coffee.description() == "coffee, milk, sugar"
    print("PASS: Decorator — behavior added per-instance, composably, "
          "without subclassing")

    # Factory Method
    assert PdfCreator().export() == "PDF bytes"
    assert HtmlCreator().export() == "<html/>"
    print("PASS: Factory Method — creator subclasses decide which Document "
          "is built")

    # Singleton
    a, b = Config(), Config()
    a.settings["debug"] = True
    assert a is b and b.settings["debug"] is True
    print("PASS: Singleton — Config() returns the same instance twice")


if __name__ == "__main__":
    main()
