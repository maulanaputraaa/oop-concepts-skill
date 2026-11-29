# oop-concepts

A skill for designing **object-oriented software from requirements**: the 4 pillars, SOLID, GoF design patterns, composition vs inheritance, interface vs abstract class, coupling and cohesion, UML class diagrams, OOP anti-patterns, and when OOP fits vs procedural/functional alternatives. For AI agents and junior developers. Primary language: Python, with TypeScript and Java examples where they add value.

Based on web research from 29 Nov 2026 (research report: 4 pillars, SOLID, GoF patterns, composition vs inheritance, interface vs abstract class, coupling & cohesion, UML, anti-patterns, paradigm choice, design process, and YouTube learning resources).

## How to use

### As an AI agent skill

Copy this folder into your agent's skill directory, for example:

```bash
# Claude Code / similar agent
cp -r oop-concepts-skill ~/.claude/skills/oop-concepts

# or custom skill workspace
cp -r oop-concepts-skill ~/workspace/custom-skills/oop-concepts
```

The agent reads `SKILL.md` first (workflow + default rules), then opens files in `references/` for the topic being worked on. Runnable examples are in `examples/`; starter templates are in `templates/`.

### As a human reference

Read `SKILL.md` for the 8-step workflow, then open files in `references/` as needed. All explanations are in English; code follows the conventions of its language.

## Contents

```
oop-concepts-skill/
  README.md                     # this file
  SKILL.md                      # skill map + default rules
  LICENSE                       # MIT
  references/
    four-pillars.md             # encapsulation, abstraction, inheritance, polymorphism
    solid.md                    # SRP, OCP, LSP, ISP, DIP with bad/good examples
    design-patterns.md          # GoF 23 patterns, grouped, with fuller notes on the common ones
    composition-vs-inheritance.md  # favor composition, fragile base class, class explosion
    interface-vs-abstract-class.md # Java/C#/Python (abc, Protocol)
    coupling-cohesion.md        # coupling types best→worst, cohesion types worst→best
    uml-class-diagram.md        # class box, visibility, relationships, multiplicity
    anti-patterns.md            # god object, anemic model, shotgun surgery, feature envy, ...
    paradigm-choice.md          # when OOP fits vs procedural/functional
    design-process.md           # nouns/verbs, CRC cards, Information Expert, scenarios
    resources.md                # official documentation, tutorials, YouTube
  examples/
    four_pillars.py             # encapsulation, abstraction, inheritance, polymorphism
    solid.py                    # all 5 SOLID principles, before/after
    design_patterns.py          # Strategy, Observer, Decorator, Factory Method, Singleton
    composition_vs_inheritance.py  # Car/Engine composition, Stack trap
    four_pillars.ts             # four pillars in TypeScript (erasable syntax only)
    FourPillars.java            # four pillars in Java (illustrative only)
  templates/
    crc-cards.md                # CRC card template + worked example
    class-diagram.mmd           # Mermaid class diagram template
```

## Default decisions (summary)

| Decision | Default |
|---|---|
| Reuse mechanism | **Composition first**; inheritance only for a stable is-a, shallow hierarchy |
| Reasons to change per class | **One** (SRP) |
| Dependencies | **Abstractions, injected via constructor** (DIP) |
| Contracts | **Interface first** (`Protocol` in Python); abstract class only for real shared implementation |
| State | **Private by default**; invariants enforced in methods |
| Concepts defined by their values | **Immutable value objects** (`Money`, `Email`, `DateRange`) |
| Module quality | **Low coupling, high cohesion** |
| Paradigm | **Per subsystem**: objects at stateful boundaries, pure functions for calculations, procedural for straight-line scripts |

The details and reasoning behind each decision are in `SKILL.md` and `references/`.

## Validation status — read this first

- **Python examples executed with Python 3.12.3 on 29 Nov 2026: 0 errors.** Run them yourself with `python3 examples/<name>.py` — each prints a `PASS` line per check.
- **TypeScript example executed with Node.js 24.22.1 type stripping on 29 Nov 2026: 0 errors.** Run with `node examples/four_pillars.ts`. It uses **erasable syntax only** (explicit field declarations, no parameter properties, no enums, no namespaces) because Node strips types without a type checker — anything non-erasable fails at runtime. Re-check with `tsc` before using it in a real TypeScript project.
- **Java example NOT compiled.** No JDK is installed on this machine, so `examples/FourPillars.java` is **illustrative only** — compile it with `javac` before trusting it.
- **Mermaid template NOT rendered in this pass.** `templates/class-diagram.mmd` follows the Mermaid `classDiagram` syntax and renders on GitHub; it was not rendered locally.
- Concepts and facts from official documentation are high-confidence (the official docs were opened during research on 29 Nov 2026). Claims marked **[secondary-only]** in the research report rest on a blog/secondary source with no primary source found — verify them against primary texts before stating them as fact.
- YouTube video availability and duration were **not verified by direct playback** (9 of 15 pages were opened to confirm title/description; 6 come from search snippets only — flagged in `references/resources.md`).
- `https://refactoring.guru/design-patterns/solid` returned **404** during research — SOLID in this repo is sourced from freeCodeCamp/dev.to, not refactoring.guru.

## Sources

Oracle Java Tutorials, Python documentation, refactoring.guru, Wikipedia (GoF patterns, cohesion), Martin Fowler, plus the tutorials and videos listed in `references/resources.md`. The full research report (29 Nov 2026) is the source of truth for this repo's contents.
