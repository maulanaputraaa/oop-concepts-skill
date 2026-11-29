# Designing Classes from Requirements

A practical process: nouns/verbs → CRC cards → scenario walks → diagram → thin slice → check → refactor. The design is a draft, not a contract.

## 1. Mine the requirements for nouns and verbs

Nouns/noun phrases are candidate classes or attributes; verbs are candidate responsibilities.

> "Members *rent* **items** for **days**; a **rental** cannot end before it starts"
> → candidates: Member, Item, Rental, days/period, price.

Source: https://kindatechnical.com/object-oriented-programming/domain-modeling-objects.html **[secondary-only]**

## 2. Cut the list hard

For each candidate ask:

- Does it have rules of its own? (If no rules and no behavior, it is probably an attribute.)
- Does it change over time while staying the same thing — i.e. does it have **identity**? (Yes → entity/class. No → it is defined entirely by its values → value object / attribute.)
- Is it a synonym/duplicate of another candidate? (Merge; use the domain's own word — ubiquitous language.)
- Is it a relationship carrying its own data/status? (E.g. *enrollment* between student and course — usually promoted to a class.)

Source: https://kindatechnical.com/object-oriented-programming/domain-modeling-objects.html **[secondary-only]**; https://diagoo.vercel.app/learn/course-management **[secondary-only]**

## 3. Assign responsibilities with CRC cards

CRC (Class–Responsibility–Collaborator), introduced by Kent Beck and Ward Cunningham in 1989, is a 15-minute exercise: one index card per candidate class listing its name, what it *knows* and *does* (responsibilities, in active voice — not "stores data"), and the other classes it needs (collaborators). This is responsibility-driven design (Rebecca Wirfs-Brock): define a class by what it does, not what it stores.

Source: https://www.archimetric.com/a-comprehensive-guide-to-the-crc-card-approach-in-software-development/ **[secondary-only]**; https://kindatechnical.com/object-oriented-programming/domain-modeling-objects.html **[secondary-only]**

Template + worked example: `templates/crc-cards.md`.

## 4. Assign by Information Expert (GRASP)

Give a responsibility to the class that already has the information needed to fulfil it. The class that holds the data does the work — this is the rule that kills feature envy before it starts.

Source: https://diagoo.vercel.app/learn/course-management **[secondary-only]**

## 5. Walk scenarios through the cards

Role-play a use case out loud ("member rents an item, extends it, returns it late") and move the cards as the conversation flows; missing collaborators and misplaced responsibilities show up immediately. Rename/merge/split freely — that is the process working.

Source: https://kindatechnical.com/object-oriented-programming/domain-modeling-objects.html **[secondary-only]**

## 6. Draw the class diagram only now

Use the notation in `uml-class-diagram.md`, then iterate: implement a thin slice, check it against SRP / low coupling + high cohesion / the anti-pattern list (`solid.md`, `coupling-cohesion.md`, `anti-patterns.md`), and refactor.

## Common mistakes at each step

| Step | Mistake | Fix |
|---|---|---|
| Nouns/verbs | Every noun becomes a class (`Days`, `Price` as classes) | Value objects only when they carry rules; otherwise attributes |
| Cutting | Keeping synonyms (`Customer` + `Client`) | Pick the domain's word, delete the other |
| CRC | Responsibilities written as "stores X" | Rewrite in active voice: "calculates total", "rejects overdue returns" |
| Scenarios | Walking the happy path only | Walk the late return, the double booking, the failed payment |
| Diagram | Drawing before the cards | Diagram last — it records decisions, it does not make them |
| Implementation | Building the whole model before the first test | One use case end to end, then check and refactor |
