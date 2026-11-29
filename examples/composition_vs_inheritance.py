"""Composition vs inheritance — runnable example.

Run:  python3 examples/composition_vs_inheritance.py
Each check prints PASS; any failure raises AssertionError.
"""


# --- Composition: a Car HAS an Engine; the engine is swappable at runtime.
class Engine:
    def start(self) -> str:
        raise NotImplementedError


class PetrolEngine(Engine):
    def start(self) -> str:
        return "petrol engine started"


class ElectricEngine(Engine):
    def start(self) -> str:
        return "electric engine started"


class Car:
    def __init__(self, engine: Engine) -> None:
        self.engine = engine  # has-a, injected — swappable

    def start(self) -> str:
        return self.engine.start()


# --- The inheritance trap: Stack IS a list, so callers can break it.
class ListStack(list):
    def push(self, item):  # type: ignore[no-untyped-def]
        self.append(item)

    def pop(self):  # type: ignore[no-untyped-def]
        return super().pop()


# --- Composition fix: only the intended operations exist.
class Stack:
    def __init__(self) -> None:
        self._items: list = []  # has-a list

    def push(self, item) -> None:  # type: ignore[no-untyped-def]
        self._items.append(item)

    def pop(self):  # type: ignore[no-untyped-def]
        return self._items.pop()

    def __len__(self) -> int:
        return len(self._items)


def main() -> None:
    # Composition: swap the collaborator, the Car never changes
    car = Car(PetrolEngine())
    assert car.start() == "petrol engine started"
    car.engine = ElectricEngine()
    assert car.start() == "electric engine started"
    print("PASS: composition — engine swapped at runtime, Car class untouched")

    # Inheritance trap: insert() bypasses push/pop and breaks the invariant
    bad = ListStack()
    bad.push("a")
    bad.insert(0, "cheat")  # inherited from list — no Stack should allow this
    assert bad[0] == "cheat"
    print("PASS (trap shown): inheritance — ListStack exposes list.insert(), "
          "so the stack invariant can be broken from outside")

    # Composition fix: no insert() exists at all
    good = Stack()
    good.push("a")
    good.push("b")
    assert good.pop() == "b" and len(good) == 1
    assert not hasattr(good, "insert")
    print("PASS: composition — Stack exposes only push/pop; the invariant "
          "cannot be bypassed")


if __name__ == "__main__":
    main()
