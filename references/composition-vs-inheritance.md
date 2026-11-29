# Composition vs Inheritance

- **Inheritance** = is-a, static/compile-time reuse: subclass gets the parent's code, but is coupled to the parent's *implementation*, not just its interface.
- **Composition** = has-a, dynamic reuse: an object holds references to collaborators and delegates to them; collaborators can be swapped at runtime.

Source: https://cstopics.com/encyclopedia/programming/programming-paradigms/object-oriented-programming/composition-vs-inheritance **[secondary-only]**

## Origin of the rule

"Favor object composition over class inheritance" is the GoF's first design rule, in Chapter 1 of *Design Patterns* (1994). The GoF call inheritance "white-box reuse" and composition "black-box reuse," and state "inheritance breaks encapsulation." Source: https://ben-chen.com/notes/composite-reuse-inheritance-publishes-invariants/ **[secondary-only for the exact quotation]**; corroborated by https://engineering-atlas.hogivano.dev/l/lld/composing-objects/ **[secondary-only]**. Joshua Bloch repeats it as Item 18, "Favor composition over inheritance," in *Effective Java* — https://cstopics.com/encyclopedia/software-engineering/design-principles/other-design-principles/composition-over-inheritance **[secondary-only]**

## Why it matters

1. **Fragile base class.** A behavior-preserving change to a base class can break subclasses, because `this` dispatches into overridden methods (formalized by Mikhajlov & Sekerinski, ECOOP 1998 — https://ben-chen.com/notes/composite-reuse-inheritance-publishes-invariants/ **[secondary-only]**). Bloch's `HashSet` counting example is the canonical case: a subclass that counts `add()` calls breaks when the parent's `addAll()` changes how it calls `add()` internally — https://www.compilenrun.com/docs/fundamental/architecture/arch-design-principles/arch-composition-over-inheritance/ **[secondary-only]**.
2. **Class explosion.** N axes of variation need a *product* of subclasses with inheritance, a *sum* of components with composition. Car × engine × transmission × color as subclasses is unmanageable; as composed parts it is trivial.
3. **Behavior is fixed at class-definition time with inheritance, swappable at runtime with composition.** A `Car` holding an `Engine` can switch from petrol to electric at runtime; a `PetrolCar` subclass cannot.

## When to use each

- **Inheritance:** a genuine, stable is-a relationship with a small, shallow hierarchy (e.g. `FileInputStream extends InputStream`, exception types), or where a framework requires it.
- **Composition (default):** swappable behavior, cross-cutting concerns, runtime configuration, and combining independent features.

The is-a/has-a test is a heuristic, not airtight. A `Stack` arguably *is* a list, but composing (holding a list, exposing only `push`/`pop`) prevents callers reaching `insert()` — which would break the stack's invariant. Source: https://codegym.cc/groups/posts/python-composition-vs-inheritance **[secondary-only]**

```python
# Inheritance trap: Stack IS a list, so callers can break it
class Stack(list):
    def push(self, item): self.append(item)
    def pop(self): return super().pop()

s = Stack()
s.insert(0, "cheat")  # bypasses push/pop — the stack invariant is gone

# Composition: only the intended operations exist
class Stack:
    def __init__(self):
        self._items = []  # has-a list

    def push(self, item): self._items.append(item)
    def pop(self): return self._items.pop()
    def __len__(self): return len(self._items)
```

## The decision test

Before inheriting, ask three questions. A "no" to any of them means compose:

1. Is it a genuine is-a that will stay true forever? (`Square` is *not* a `Rectangle` — see LSP in `solid.md`.)
2. Will the hierarchy stay shallow (1–2 levels) and small?
3. Does the subclass need the parent's *implementation*, or only its *interface*? If only the interface, depend on the interface and compose.

Runnable example: `examples/composition_vs_inheritance.py` (Car/Engine swap + the Stack trap above).
