# Interface vs Abstract Class

## Java / C# (Oracle guidance)

Both cannot be instantiated and may contain abstract methods. Abstract classes can declare non-static/non-final fields and define public, protected, and private concrete methods; interfaces have only public static final fields and public methods (default/static since Java 8). A class extends only one class (abstract or not) but can implement any number of interfaces.

Oracle's rule: use an **abstract class** to share code among closely related classes, when subclasses share many common methods/fields, need non-public access, or need mutable state; use an **interface** when unrelated classes will implement it (e.g. `Comparable`, `Cloneable`), when specifying a data type's behavior without caring who implements it, or to get multiple inheritance of type. Many libraries use both (`HashMap` implements several interfaces and extends abstract `AbstractMap`).

Source: https://docs.oracle.com/javase/tutorial/java/IandI/abstract.html

| | Abstract class | Interface |
|---|---|---|
| Instantiation | No | No |
| Multiple inheritance | No (one base class) | Yes (any number) |
| Fields | Any (incl. mutable, non-public) | Only public static final (constants) |
| Concrete methods | Yes, any visibility | Java 8+: `default`/`static` only |
| Use when | Closely related classes share code/state | Unrelated classes share a contract |

**C# note:** same single-inheritance rule and `interface` keyword; since C# 8 interfaces can carry default implementations, so the "pure contract" line is less absolute than in older Java — this C# 8 detail was not verified against a primary source in this pass **[secondary-only / unverified]**.

**Rule of thumb (secondary):** start with an interface — it costs nothing and doesn't spend the one inheritance slot; add an abstract class only when there is real shared, non-trivial implementation to deduplicate. Source: https://www.vasupatel.dev/learn/oop-fundamentals/chapter-8-interfaces-and-abstract-classes-when-to-use-which **[secondary-only]**

## Python: no `interface` keyword

Two mechanisms — https://realpython.com/python-interface/?ref=hackernoon.com

### `abc.ABC` + `@abstractmethod` (nominal subtyping)

A class counts only if it explicitly inherits (or is `register()`ed as a virtual subclass); the contract is enforced at *instantiation* time with `TypeError` if abstract methods are missing. Use when you own the implementations, need runtime guarantees, or want shared default code.

```python
from abc import ABC, abstractmethod

class PaymentGateway(ABC):
    @abstractmethod
    def charge(self, amount: float) -> bool: ...

    def refund(self, amount: float) -> bool:  # shared default code
        return self.charge(-amount)

class StripeGateway(PaymentGateway):
    def charge(self, amount: float) -> bool:
        return True  # call Stripe here
```

PEP 3119 / Python 2.6 origin — https://codegym.cc/groups/posts/python-abstract-base-classes-abc **[secondary-only for the PEP/date]**.

### `typing.Protocol` (structural subtyping)

Any class with matching methods satisfies it, with no inheritance required — duck typing with static checking, verified by type checkers (mypy/pyright), not at runtime (except `@runtime_checkable`, which checks only method *names* with `isinstance`). Use for libraries / third-party types you don't own.

```python
from typing import Protocol

class PaymentGateway(Protocol):
    def charge(self, amount: float) -> bool: ...

# No inheritance needed — any class with charge() satisfies the Protocol
# for a type checker. Runtime enforcement does NOT happen.
class FakeGateway:
    def charge(self, amount: float) -> bool:
        return True
```

PEP 544 / Python 3.8 origin — https://codegym.cc/groups/posts/python-abstract-base-classes-abc **[secondary-only for the PEP/date]**.

Python classes also support multiple base classes and always-dynamic dispatch, and privacy is by convention (`_name`) — https://docs.python.org/3/tutorial/classes.html

## Decision summary

1. Need a contract only → interface / `Protocol`.
2. Contract + shared implementation among closely related classes → abstract class / `ABC`.
3. Need both (common in libraries) → interface for the contract, abstract class as a convenience base that implements it.
4. In Python, prefer `Protocol` for boundaries you don't own, `ABC` when you need runtime enforcement or shared code.
