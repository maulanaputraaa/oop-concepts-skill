---
name: oop-concepts
description: Design object-oriented software from requirements: the 4 pillars, SOLID, GoF design patterns, composition vs inheritance, interface vs abstract class, coupling and cohesion, UML class diagrams, OOP anti-patterns, and when OOP fits vs procedural/functional. Use when the user asks for an OOP design, a class review, choosing between inheritance and composition, applying SOLID or a design pattern, or learning OOP concepts.
---

# oop-concepts

## Overview

This skill guides object-oriented design from requirements to implementation-ready classes: mine requirements for candidate classes → assign responsibilities (CRC cards) → choose relationships (composition first) → define contracts (interfaces/abstract classes) → draw the class diagram → implement a thin slice → check against SOLID, coupling/cohesion, and the anti-pattern list → refactor. The primary language is Python; TypeScript and Java examples are included where they add value.

## When to Use

- The user asks for a new object-oriented design (application, library, game, etc.).
- The user asks for a review or fix of existing classes.
- The user is unsure whether to use inheritance or composition.
- The user asks about SOLID, a design pattern, coupling/cohesion, or UML.
- The user asks when OOP is the right choice vs procedural or functional style.
- The user asks for example code demonstrating an OOP concept.

## Workflow — 8 steps

1. **Gather requirements** — user stories and use cases, in the domain's own words. Write down what must be stored, done, and enforced.
2. **Identify candidate classes** — nouns/noun phrases are candidate classes or attributes; verbs are candidate responsibilities. Cut the list hard: keep only what has rules of its own or an identity that changes over time. A relationship carrying its own data/status (e.g. *enrollment* between student and course) is usually promoted to a class.
3. **Assign responsibilities with CRC cards** — one card per candidate class: name, what it *knows* and *does* (active voice, not "stores data"), and the collaborators it needs. Assign by Information Expert: give a responsibility to the class that already has the information needed to fulfil it.
4. **Walk scenarios through the cards** — role-play a use case out loud ("member rents an item, extends it, returns it late") and move the cards as the conversation flows. Missing collaborators and misplaced responsibilities show up immediately. Rename/merge/split freely.
5. **Choose relationships** — composition first (has-a, swappable at runtime); inheritance only for a genuine, stable is-a with a small, shallow hierarchy. Mark association vs aggregation vs composition in the diagram (ownership decides).
6. **Define contracts** — start with an interface (or `Protocol` in Python); add an abstract class only when there is real shared, non-trivial implementation to deduplicate. Keep interfaces small and role-specific (ISP). Inject dependencies through constructors (DIP).
7. **Draw the class diagram** — UML notation, only now. Multiplicity is a rule about the object graph, not decoration: lower bound 1 means the constructor receives it; upper `*` means a collection.
8. **Implement a thin slice, then check and refactor** — one use case end to end, then check: one reason to change per class (SRP), low coupling + high cohesion, no anti-pattern (god object, anemic model, feature envy, primitive obsession, circular dependency). The design is a draft, not a contract.

Details for each step: `references/design-process.md`. Template: `templates/crc-cards.md`.

## Default rules (decision rules)

- **Favor composition over inheritance.** Inheritance is white-box reuse: the subclass is coupled to the parent's implementation, not just its interface. Composition is black-box reuse: collaborators can be swapped at runtime. See `references/composition-vs-inheritance.md`.
- **One reason to change per class (SRP).** A class that calculates totals, saves to the DB, and prints itself has three reasons to change — split it. See `references/solid.md`.
- **Program to an interface, not an implementation.** Depend on abstractions (DIP); inject them through the constructor. A class that does `new MySQLRepository()` inside its own code cannot be tested or swapped. See `references/solid.md` and `references/interface-vs-abstract-class.md`.
- **Encapsulate: private by default.** State changes only through methods that can enforce invariants (`withdraw` rejects overdrafts; nothing sets `balance` directly). In Python, privacy is a convention (`_name`); enforce the invariant in the method, not by hoping callers behave. See `references/four-pillars.md`.
- **Inheritance only for a stable is-a, shallow hierarchy** (e.g. `FileInputStream extends InputStream`, exception types), or where a framework requires it. Never inherit just to reuse code. Never make a subclass that cannot substitute for its parent (LSP: `Square extends Rectangle` is the classic violation). See `references/solid.md`.
- **Prefer immutable value objects** for concepts defined entirely by their values (`Money(amount, currency)`, `Email`, `DateRange`) — they kill primitive obsession and make validation live in one place. See `references/anti-patterns.md`.
- **Low coupling, high cohesion.** A change should land inside one module. If one small change requires edits in many classes, the concept lives in the wrong place (shotgun surgery). See `references/coupling-cohesion.md`.
- **No god objects.** A class with 20+ methods spanning unrelated concerns is a split waiting to happen — split by reason to change. See `references/anti-patterns.md`.
- **Choose the paradigm per subsystem, not by ideology.** Objects at stateful domain/integration boundaries, pure functions for calculations inside them; procedural for straight-line scripts and pipelines. See `references/paradigm-choice.md`.

## File map

Read the detail file for the topic — do not repeat its contents here.

| Topic | File |
|---|---|
| The 4 pillars (encapsulation, abstraction, inheritance, polymorphism) | `references/four-pillars.md` |
| SOLID — 5 principles with bad/good examples | `references/solid.md` |
| GoF design patterns — all 23, grouped | `references/design-patterns.md` |
| Composition vs inheritance | `references/composition-vs-inheritance.md` |
| Interface vs abstract class (Java/C#/Python) | `references/interface-vs-abstract-class.md` |
| Coupling & cohesion — types, ranked | `references/coupling-cohesion.md` |
| UML class diagrams — notation | `references/uml-class-diagram.md` |
| OOP anti-patterns | `references/anti-patterns.md` |
| When OOP fits vs procedural/functional | `references/paradigm-choice.md` |
| Designing classes from requirements (CRC, GRASP) | `references/design-process.md` |
| Official documentation, tutorials, YouTube | `references/resources.md` |
| Four pillars example, Python (executed) | `examples/four_pillars.py` |
| SOLID example, Python (executed) | `examples/solid.py` |
| Design patterns example, Python (executed) | `examples/design_patterns.py` |
| Composition vs inheritance example, Python (executed) | `examples/composition_vs_inheritance.py` |
| Four pillars example, TypeScript (executed with Node 24 type stripping) | `examples/four_pillars.ts` |
| Four pillars example, Java (illustrative only — no JDK on this machine) | `examples/FourPillars.java` |
| CRC card template + worked example | `templates/crc-cards.md` |
| Class diagram template (Mermaid, renders on GitHub) | `templates/class-diagram.mmd` |

## Validation status

The Python examples in this repo **have been executed with Python 3.12.3 (29 Nov 2026, 0 errors)** and the TypeScript example **with Node.js 24.22.1 type stripping (29 Nov 2026, 0 errors)**. The Java example **has not been compiled** — no JDK is installed on this machine; it is illustrative only. The Mermaid class diagram template **has not been rendered** in this pass. Details: `README.md`.
