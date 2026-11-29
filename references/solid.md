# SOLID — 5 Principles

Origin **[secondary-only for the dates]**: introduced by Robert C. Martin in his 2000 paper "Design Principles and Design Patterns"; Michael Feathers later coined the SOLID acronym. Source: https://www.freecodecamp.org/news/solid-principles-for-better-software-design . OCP originates with Bertrand Meyer (1988) and LSP with Barbara Liskov (1987) — https://kindatechnical.com/programming-paradigms/solid-and-dependency-inversion.html **[secondary-only]**.

Note: `https://refactoring.guru/design-patterns/solid` returned **404** during research (29 Nov 2026); SOLID here is sourced from freeCodeCamp/dev.to, not refactoring.guru.

## S — Single Responsibility Principle

*A class/module should have one, and only one, reason to change* (Martin's later restatement: responsible to one, and only one, actor).

```python
# BAD: one class, three reasons to change (rules, persistence, output)
class Invoice:
    def total(self): ...
    def save_to_db(self): ...
    def print(self): ...

# GOOD: one reason to change each
class Invoice:            # data + pricing rules
    def total(self): ...

class InvoiceRepository:  # persistence
    def save(self, invoice): ...

class InvoicePrinter:     # output
    def print(self, invoice): ...
```

Source: https://www.freecodecamp.org/news/solid-principles-for-better-software-design

## O — Open/Closed Principle

*Software entities should be open for extension, but closed for modification* — add behavior by adding code, not editing tested code.

```python
# BAD: every new shape edits the calculator
class AreaCalculator:
    def total(self, shapes):
        total = 0
        for s in shapes:
            if isinstance(s, Circle):
                total += 3.14159 * s.radius ** 2
            elif isinstance(s, Square):
                total += s.side ** 2
        return total

# GOOD: each shape is a new class; the calculator never changes
class Shape(Protocol):
    def area(self) -> float: ...

class AreaCalculator:
    def total(self, shapes: list[Shape]) -> float:
        return sum(s.area() for s in shapes)
```

Source: https://www.freecodecamp.org/news/solid-principles-for-better-software-design

## L — Liskov Substitution Principle

*Objects of a superclass must be replaceable by objects of a subclass without affecting correctness.*

```python
# BAD: Square extends Rectangle — setWidth() also changes height,
# so code written against Rectangle breaks.
class Rectangle:
    def set_width(self, w): self.width = w

class Square(Rectangle):
    def set_width(self, w):
        self.width = w
        self.height = w  # violates Rectangle's contract

# GOOD: both implement a Shape with area() only — no false is-a.
class Shape(Protocol):
    def area(self) -> float: ...
```

Same smell, different shape: `Bird` with `fly()` forced on `Ostrich`, which throws `UnsupportedOperationException`. If a subclass must throw "not supported" for a parent method, the hierarchy is wrong — split the contract (ISP).

Source: https://www.freecodecamp.org/news/solid-principles-for-better-software-design ; Bird/Ostrich framing: https://codesignal.com/learn/courses/applying-clean-code-principles/lessons/understanding-and-implementing-solid-principles

## I — Interface Segregation Principle

*No client should be forced to depend on methods it does not use* — prefer several small, role-specific interfaces over one fat interface.

```python
# BAD: Robot must stub eat()
class Worker(Protocol):
    def work(self): ...
    def eat(self): ...
    def attend_meeting(self): ...

# GOOD: small, role-specific interfaces
class Workable(Protocol):
    def work(self): ...

class Eatable(Protocol):
    def eat(self): ...

class Robot(Workable):  # implements only what it does
    def work(self): ...
```

Source: https://www.freecodecamp.org/news/solid-principles-for-better-software-design

## D — Dependency Inversion Principle

*High-level modules should not depend on low-level modules; both should depend on abstractions. Abstractions should not depend on details.*

```python
# BAD: OrderService builds its own dependencies — untestable, unswappable
class OrderService:
    def __init__(self):
        self.gateway = StripeClient()
        self.repo = MySQLRepository()

# GOOD: dependencies arrive through the constructor as abstractions
class OrderService:
    def __init__(self, gateway: PaymentGateway, repo: OrderRepository):
        self.gateway = gateway
        self.repo = repo
```

The concrete (Stripe, Postgres, a fake for tests) is wired outside the class, at the composition root.

Fix summary source: https://dev.to/architect_bytes/solid-principles-cheat-sheet-33oc **[secondary-only]**

## How SOLID fits together

SRP keeps each class small. OCP keeps tested code untouched when behavior grows. LSP keeps hierarchies honest. ISP keeps contracts small. DIP keeps high-level logic independent of low-level details. Together they push a design toward: small classes, depending on small interfaces, wired together at the top. Warning from practice: SOLID is the most over-applied idea in design — a one-off script does not need five interfaces. Apply it where change is actually expected; see `paradigm-choice.md`.
