# UML Class Diagrams — Essential Notation

A class is a rectangle in three compartments: name (top), attributes (middle), operations (bottom); abstract class names are italicized; a stereotype such as `<<interface>>` may appear above the name. Attribute syntax: `visibility name : Type [multiplicity] = default`; operation: `visibility name(params) : ReturnType`.

Source: https://www.visual-paradigm.com/guide/comprehensive-guide-to-uml-class-diagrams/ ; https://university.kurz.fyi/computer-science/software-distributed/software-engineering/class-and-object-diagrams

## Visibility

| Symbol | Meaning |
|---|---|
| `+` | public (all) |
| `-` | private (only the class) |
| `#` | protected (class + subclasses) |
| `~` | package (same package) |

`/` = derived value; underlining = static / classifier-scoped.

Source: https://lucid.co/diagram/uml/class-diagram-tutorial ; https://www.visual-paradigm.com/guide/comprehensive-guide-to-uml-class-diagrams/

## Relationships (line + arrowhead)

| Relationship | Notation | Meaning |
|---|---|---|
| **Association** | Solid line (open arrowhead if navigable) | Instances know each other over time; a field/reference. Source: https://engineering-atlas.hogivano.dev/l/lld/class-diagram/ **[secondary-only]** |
| **Dependency** | Dashed line, open arrowhead | Brief use (parameter, local, return type). |
| **Aggregation** | Solid line, **hollow diamond** at the whole's end | Whole groups parts that can live independently (e.g. `Team ◇— Player`). |
| **Composition** | Solid line, **filled diamond** at the whole's end | The whole owns the parts; parts die with it and belong to at most one composite (e.g. `Order ◆— OrderLine`). |
| **Inheritance / generalization** | Solid line, **hollow triangle** pointing to the parent | Subclass extends superclass. |
| **Realization** | Dashed line, hollow triangle pointing to the interface | A class implements an interface. |

Source for all six: https://www.visual-paradigm.com/guide/comprehensive-guide-to-uml-class-diagrams/ ; https://creately.com/guides/class-diagram-symbols/

## Multiplicity

At each association end, `lower..upper` (`*` = unlimited):

| Notation | Meaning |
|---|---|
| `1` | exactly one |
| `0..1` | zero or one |
| `*` / `0..*` | zero or more |
| `1..*` | one or more |
| `2..5` | a range |

Multiplicity is a rule about the object graph, not decoration: lower bound 1 ⇒ the constructor receives it; upper `*` ⇒ a collection. If no multiplicity is shown, UML 2.5.1 draws no conclusion.

Source: https://university.kurz.fyi/computer-science/software-distributed/software-engineering/class-and-object-diagrams ; https://www.visual-paradigm.com/guide/comprehensive-guide-to-uml-class-diagrams/

## Worked example (text form)

```
┌──────────────────┐          1        0..* ┌──────────────────┐
│ Member           │◆───────────────────────│ Rental           │
├──────────────────┤                         ├──────────────────┤
│ - id: int        │                         │ - start: date    │
│ - name: str      │                         │ - end: date      │
├──────────────────┤                         ├──────────────────┤
│ + rent(item)     │                         │ + is_overdue(): bool
└──────────────────┘                         └──────────────────┘
        │ 1
        │ uses
        ▼
┌──────────────────┐
│ Item             │
├──────────────────┤
│ - sku: str       │
│ - daily_rate: Money
└──────────────────┘
```

Reading it: a `Member` *owns* (`◆`, composition) zero or more `Rental`s; a `Rental` references exactly one `Member` and one `Item` (association). A `Rental` cannot exist without its `Member`; an `Item` can exist on its own.

A Mermaid version of this diagram, ready to paste into a README or GitHub: `templates/class-diagram.mmd`.

## When to draw

Draw the diagram **after** CRC cards and scenario walks (see `design-process.md`), not before. A diagram drawn first freezes guesses; a diagram drawn after the cards records decisions that already survived a walk-through. Keep it small: 5–9 classes per diagram. If it needs more, split by subsystem.
