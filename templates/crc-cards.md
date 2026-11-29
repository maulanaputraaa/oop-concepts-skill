# CRC Cards — Template + Worked Example

CRC = Class–Responsibility–Collaborator (Kent Beck & Ward Cunningham, 1989). One card per candidate class. A responsibility is written in **active voice** — what the class *knows* and *does* — never "stores data". A collaborator is another class this class needs to fulfil a responsibility.

## Blank template

Copy one card per candidate class.

```
┌─────────────────────────────────────────┐
│ CLASS: <Name>                           │
├───────────────────────┬─────────────────┤
│ RESPONSIBILITIES      │ COLLABORATORS   │
│                       │                 │
│ - <does/knows ...>    │ - <Class>       │
│ - <does/knows ...>    │ - <Class>       │
│                       │                 │
│ SUPERCLASS: <name or —>                │
│ SUBCLASSES: <names or —>               │
└─────────────────────────────────────────┘
```

Rules:

- **Max 5 responsibilities per card.** More means the class is doing too much — split it (SRP).
- Responsibilities in active voice: "calculates total", "rejects overdue returns", "notifies observers". Not "holds data" / "stores X".
- If a card has no collaborators, it is either a value object or it is doing everything itself — check both.
- If two cards list each other as collaborators for the same responsibility, one of them owns it — decide, and remove it from the other.

## Worked example — item rental

Requirements: "Members rent items for days; a rental cannot end before it starts; a late return costs a fee; a member with an overdue rental cannot rent again."

```
┌─────────────────────────────────────────┐
│ CLASS: Member                           │
├───────────────────────┬─────────────────┤
│ RESPONSIBILITIES      │ COLLABORATORS   │
│ - knows if it may rent│ - Rental        │
│   (no overdue rental) │                 │
│ - rents an item       │ - Rental, Item  │
│ - returns an item     │ - Rental        │
│ SUPERCLASS: —                           │
│ SUBCLASSES: —                           │
└─────────────────────────────────────────┘

┌─────────────────────────────────────────┐
│ CLASS: Rental                           │
├───────────────────────┬─────────────────┤
│ RESPONSIBILITIES      │ COLLABORATORS   │
│ - knows its period    │ - DateRange     │
│   (end cannot precede │                 │
│    start)             │                 │
│ - knows if overdue    │ - (none)        │
│ - calculates late fee │ - Money         │
│ SUPERCLASS: —                           │
│ SUBCLASSES: —                           │
└─────────────────────────────────────────┘

┌─────────────────────────────────────────┐
│ CLASS: Item                             │
├───────────────────────┬─────────────────┤
│ RESPONSIBILITIES      │ COLLABORATORS   │
│ - knows its daily rate│ - Money         │
│ - knows if available  │ - Rental        │
│ SUPERCLASS: —                           │
│ SUBCLASSES: —                           │
└─────────────────────────────────────────┘

┌─────────────────────────────────────────┐
│ CLASS: DateRange (value object)         │
├───────────────────────┬─────────────────┤
│ RESPONSIBILITIES      │ COLLABORATORS   │
│ - rejects end < start │ - (none)        │
│ - counts days         │ - (none)        │
│ SUPERCLASS: —                           │
│ SUBCLASSES: —                           │
└─────────────────────────────────────────┘

┌─────────────────────────────────────────┐
│ CLASS: Money (value object)             │
├───────────────────────┬─────────────────┤
│ RESPONSIBILITIES      │ COLLABORATORS   │
│ - holds amount +      │ - (none)        │
│   currency (immutable)│                 │
│ - adds / multiplies   │ - Money         │
│ SUPERCLASS: —                           │
│ SUBCLASSES: —                           │
└─────────────────────────────────────────┘
```

## After the cards: scenario walk

Role-play one use case out loud, moving the cards as the conversation flows:

1. **Member rents an item:** Member asks Rental to start → Rental asks DateRange to validate the period → Rental asks Item if it is available.
2. **Member returns late:** Rental checks overdue → Rental calculates the late fee via Money.
3. **Member with an overdue rental tries to rent again:** Member asks its Rentals → one is overdue → Member refuses.

Missing collaborators and misplaced responsibilities show up immediately. Rename/merge/split freely — that is the process working. Draw the class diagram only after the walk (`templates/class-diagram.mmd`, notation in `references/uml-class-diagram.md`).
