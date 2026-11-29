# Coupling & Cohesion

- **Coupling** = degree of interdependence *between* modules.
- **Cohesion** = how closely the elements *inside* one module belong together / serve a single purpose.

Goal: **low coupling, high cohesion** — a change should land inside one module. Origin in Constantine & Yourdon's *Structured Design* — https://www.cslearningportal.com/tutorials/software-engineering/modularity-coupling-cohesion-in-software-engineering **[secondary-only for the attribution]**.

Source: https://www.geeksforgeeks.org/system-design/coupling-and-cohesion-in-system-design/

## Coupling types, best → worst

| Level | Meaning | Example |
|---|---|---|
| **Data** (best) | Only the needed data is passed as parameters | `calculate_tax(amount, rate)` |
| **Stamp** | A whole data structure is passed, callee uses part of it | passing an entire `Order` to a function that only reads `order.total` |
| **Control** | A flag controls the callee's logic | `print_report(detailed=True)` — the caller decides the callee's branch |
| **External** | Shared external format/protocol/device | two modules both reading the same file format |
| **Common** | Shared global data | a global `config` dict mutated by several modules |
| **Content** (worst) | One module reaches into/modifies another's internals | calling a private method, or branching on another class's private state |

## Cohesion types, worst → best

| Level | Meaning | Example |
|---|---|---|
| **Coincidental** (worst) | Grouped arbitrarily | a `Utils` grab-bag |
| **Logical** | Same logical category, one chosen by a flag | `process(mode)` doing unrelated things per mode |
| **Temporal** | Grouped because they run at the same time | an `init()` that opens files, starts threads, and loads config |
| **Procedural** | Grouped because they follow a fixed sequence | a function that must run steps in order but shares no data |
| **Communicational** | Operate on the same data | `validate_order()` + `format_order()` on the same `Order` |
| **Sequential** | Output of one is input to the next | parse → validate → save pipeline steps in one module |
| **Functional** (best) | All elements contribute to one well-defined task | `Money` — every method serves "an amount in a currency" |

Source: https://en.wikipedia.org/wiki/Cohesion_(computer_science)

## Why it matters

- **High coupling** means a change in one module ripples into others (change amplification, harder testing/reuse). Content coupling is the inheritance problem restated: a subclass coupled to its parent's internals.
- **Low cohesion** means a module changes for many unrelated reasons and is hard to understand — the same goal SRP states at class level.
- Low coupling + high cohesion is the same goal SRP states at class level. Source: https://www.geeksforgeeks.org/software-engineering/software-engineering-coupling-and-cohesion/

## Smells that point here

- A change that touches 5 files for one concept → coupling too high / the concept lives in the wrong place (see shotgun surgery in `anti-patterns.md`).
- A class whose methods share no fields → cohesion too low; it is two classes wearing one name.
- A method that takes a flag to choose behavior → control coupling + logical cohesion; split it into two methods (or two Strategy objects).
