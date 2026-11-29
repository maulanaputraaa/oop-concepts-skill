"""Four pillars of OOP — runnable example.

Run:  python3 examples/four_pillars.py
Each check prints PASS; any failure raises AssertionError.
"""

from abc import ABC, abstractmethod


# --- 1. Encapsulation: state changes only through methods that enforce
# --- invariants. Nothing outside can set the balance directly.
class BankAccount:
    def __init__(self, balance: float = 0.0) -> None:
        self._balance = balance  # convention: private

    def deposit(self, amount: float) -> None:
        if amount <= 0:
            raise ValueError("amount must be positive")
        self._balance += amount

    def withdraw(self, amount: float) -> None:
        if amount <= 0:
            raise ValueError("amount must be positive")
        if amount > self._balance:
            raise ValueError("insufficient funds")
        self._balance -= amount

    @property
    def balance(self) -> float:
        return self._balance


# --- 2. Abstraction: callers depend on the contract (Shape), not on how
# --- each shape computes its area.
class Shape(ABC):
    @abstractmethod
    def area(self) -> float:
        ...


class Circle(Shape):
    def __init__(self, radius: float) -> None:
        self.radius = radius

    def area(self) -> float:
        return 3.14159 * self.radius ** 2


class Rectangle(Shape):
    def __init__(self, width: float, height: float) -> None:
        self.width = width
        self.height = height

    def area(self) -> float:
        return self.width * self.height


# --- 3. Inheritance: Dog reuses Animal's behavior and adds its own.
class Animal:
    def __init__(self, name: str) -> None:
        self.name = name

    def eat(self) -> str:
        return f"{self.name} eats"


class Dog(Animal):
    def bark(self) -> str:
        return f"{self.name} barks"


# --- 4. Polymorphism: the same call behaves differently per object.
def total_area(shapes: list[Shape]) -> float:
    return sum(s.area() for s in shapes)


def main() -> None:
    # Encapsulation
    account = BankAccount(100.0)
    account.deposit(50.0)
    account.withdraw(30.0)
    assert account.balance == 120.0
    try:
        account.withdraw(999.0)
        raise SystemExit("FAIL: overdraft was allowed")
    except ValueError:
        pass  # expected: invariant enforced
    print("PASS: encapsulation — withdraw() enforces the balance invariant")

    # Abstraction: Shape cannot be instantiated; only concrete shapes can
    try:
        Shape()  # type: ignore[abstract]
        raise SystemExit("FAIL: abstract Shape was instantiated")
    except TypeError:
        pass
    print("PASS: abstraction — Shape is abstract, Circle/Rectangle implement area()")

    # Inheritance
    dog = Dog("Rex")
    assert dog.eat() == "Rex eats"      # reused from Animal
    assert dog.bark() == "Rex barks"    # Dog's own behavior
    print("PASS: inheritance — Dog reuses Animal.eat() and adds bark()")

    # Polymorphism
    shapes: list[Shape] = [Circle(2.0), Rectangle(3.0, 4.0)]
    assert abs(total_area(shapes) - (3.14159 * 4 + 12.0)) < 0.001
    print("PASS: polymorphism — one total_area() call, each shape computes its own area")


if __name__ == "__main__":
    main()
