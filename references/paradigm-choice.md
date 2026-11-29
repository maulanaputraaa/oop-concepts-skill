# When OOP Fits vs Procedural / Functional

Choose the paradigm per subsystem — by service shape, data flow, concurrency, and team skill — not by ideology.

## OOP fits when

- State and behavior belong together and must change together (a long-lived entity with invariants, e.g. `Account` enforcing non-negative balance).
- Several interchangeable implementations share a contract (polymorphism / Strategy).
- A rich domain model with many interacting entities (GUI, games, enterprise CRUD, ORMs/frameworks).

Source: http://umatechnology.org/when-to-use-object-oriented-programming-and-when-not-to/ **[secondary-only]**; https://mcp.nerdleveltech.com/programming-paradigms-compared-from-oop-to-functional-thinking **[secondary-only]**

## Procedural fits when

- The task is a straightforward, sequential transformation with clear inputs/outputs — small scripts, utilities, data pipelines, embedded/CLI tools.
- Less indirection, easier to trace.
- It degrades into "spaghetti code" as state and relationships grow — that is the point where objects start paying off.

Source: https://mcp.nerdleveltech.com/programming-paradigms-compared-from-oop-to-functional-thinking **[secondary-only]**

## Functional fits when

- The work is mostly transforming values/collections (map/filter/reduce), concurrency matters, or correctness benefits from pure functions + immutability.
- Easier to test, compose, parallelize, and retry.
- Steeper learning curve and awkward for heavily stateful, identity-based domains.

Source: http://umatechnology.org/when-to-use-object-oriented-programming-and-when-not-to/ **[secondary-only]**

## Honest trade-offs

- **OOP's costs are real** — over-engineering (deep hierarchies, one-method classes, interfaces with one implementation), hidden mutable state making reasoning/testing harder, and indirection that obscures a simple algorithm.
- **FP's costs are real too** — abstraction that confuses a team debugging at 2 a.m., and poor fit where identity/lifecycle matter.
- **Modern practice is hybrid:** objects at stateful domain/integration boundaries, pure functions for calculations inside them.

Source: https://backendapplication.com/latest-article/object-oriented-vs-functional/ **[secondary-only]**; http://umatechnology.org/when-to-use-object-oriented-programming-and-when-not-to/ **[secondary-only]**

## Decision shortcut

| Situation | Default |
|---|---|
| One-off script, data pipeline, CLI tool | Procedural (functions + data) |
| Long-lived entity with invariants + rules | OOP (class owns data + behavior) |
| Many interchangeable variants of one behavior | OOP (Strategy / polymorphism) |
| Mostly transforming collections, concurrency-heavy | Functional (pure functions, immutable data) |
| Calculations inside an object | Pure functions / static methods — no state needed |
| Unsure, small scope | Simplest thing that works; refactor when the second variant appears |

The last row matters most: premature abstraction is worse than a simple function. Add the interface when the second implementation actually shows up, not when you imagine it might.
