# The 4 Pillars of OOP

Oracle's Java tutorial frames an object as "a software bundle of related state and behavior." Source: https://docs.oracle.com/javase/tutorial/java/concepts/object.html ; overview: https://docs.oracle.com/javase/tutorial/java/concepts/

Python's tutorial gives the same core model in language-neutral terms: "Classes provide a means of bundling data and functionality together," instances carry state, methods modify it, and inheritance allows overriding. Source: https://docs.python.org/3/tutorial/classes.html

## 1. Encapsulation

Bundling data + the methods that operate on it into one unit (a class) and restricting direct access to internals, typically via access modifiers, so the object controls how its state changes.

- Hiding internal state and requiring all interaction through methods "is known as *data encapsulation*" (Oracle).
- The point is not secrecy — it is **control**: the object enforces its own invariants.
- *Example:* `BankAccount` keeps `balance` private; `withdraw(amount)` rejects amounts that would make it negative. No caller can set the balance directly.

```python
class BankAccount:
    def __init__(self, balance: float = 0.0) -> None:
        self._balance = balance  # convention: private

    def withdraw(self, amount: float) -> None:
        if amount <= 0:
            raise ValueError("amount must be positive")
        if amount > self._balance:
            raise ValueError("insufficient funds")
        self._balance -= amount

    @property
    def balance(self) -> float:
        return self._balance
```

In Python, privacy is a convention (`_name`); the invariant is enforced in the method, not by the language. In Java/C#, `private` is enforced by the compiler.

## 2. Abstraction

Exposing only the essential features — *what* an operation does — hiding *how* it works.

- *Example:* calling `car.start()` / `list.sort()` without knowing the engine or sorting algorithm inside.
- In Java, achieved via abstract classes and interfaces; in Python, via `abc.ABC` + `@abstractmethod` or `typing.Protocol`.
- Abstraction is what makes polymorphism possible: callers depend on the contract, not the implementation.
- Do not confuse abstraction with encapsulation: encapsulation hides *state*, abstraction hides *implementation details* behind a simplified interface.

```python
from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def area(self) -> float: ...

class Circle(Shape):
    def __init__(self, radius: float) -> None:
        self.radius = radius

    def area(self) -> float:
        return 3.14159 * self.radius ** 2
```

## 3. Inheritance

A subclass acquires state/behavior of a superclass, enabling reuse and an is-a hierarchy.

- *Example:* `Dog extends Animal` reuses `Animal.eat()` and adds `bark()`.
- Inheritance is the strongest form of coupling in OOP: the subclass depends on the parent's *implementation*, not just its interface. Use it only for a genuine, stable is-a relationship — see `composition-vs-inheritance.md`.
- Python supports multiple base classes; Java/C# allow one base class + any number of interfaces.

## 4. Polymorphism

"Many forms": the same call behaves differently depending on the actual object.

- **Compile-time (overloading):** same method name, different signatures (Java/C#; Python has no true overloading — use default arguments or `functools.singledispatch`).
- **Runtime (overriding / dynamic dispatch):** a subclass replaces a parent's method; the call resolves to the actual object's type.

```python
shapes = [Circle(2.0), Rectangle(3.0, 4.0)]
for shape in shapes:
    print(shape.area())  # each shape computes its own area
```

The caller does not know or care which shape it holds — that is the whole point. Polymorphism is what makes OCP and Strategy work; without it, every new variant means editing the caller with another `if`.

## How the pillars fit together

Encapsulation protects state. Abstraction hides implementation behind a contract. Inheritance reuses behavior through a hierarchy. Polymorphism lets one contract have many implementations. A design that uses only one pillar is usually missing something: a class with getters/setters and no behavior has encapsulation without abstraction; a deep inheritance tree with no interfaces has inheritance without polymorphism.
