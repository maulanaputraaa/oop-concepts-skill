# GoF Design Patterns — the 23

The GoF book is *Design Patterns: Elements of Reusable Object-Oriented Software* (Gamma, Helm, Johnson, Vlissides), published 1994, cataloguing 23 patterns in 3 groups. Source: https://en.wikipedia.org/wiki/Software_design_pattern

Grouping: creational = object-creation mechanisms; structural = assembling objects/classes into larger structures; behavioral = algorithms and assignment of responsibilities. Source: https://refactoring.guru/design-patterns/catalog

## Creational (5)

| Pattern | One-line purpose |
|---|---|
| **Abstract Factory** | Create families of related objects without specifying concrete classes. |
| **Builder** | Separate construction of a complex object from its representation, so the same process creates different representations. |
| **Factory Method** | Define an interface for creating an object, but let subclasses decide which class to instantiate. |
| **Prototype** | Create new objects by copying an existing (prototypical) instance. |
| **Singleton** | Ensure a class has only one instance, with a global access point. |

## Structural (7)

| Pattern | One-line purpose |
|---|---|
| **Adapter** | Convert one interface into another clients expect. |
| **Bridge** | Decouple abstraction from implementation so both vary independently. |
| **Composite** | Compose objects into tree (part–whole) structures; treat leaf and composite uniformly. |
| **Decorator** | Attach responsibilities dynamically, keeping the same interface. |
| **Facade** | Provide a unified, higher-level interface to a set of interfaces in a subsystem. |
| **Flyweight** | Share state to support large numbers of similar objects efficiently. |
| **Proxy** | Provide a surrogate/placeholder to control access to another object. |

## Behavioral (11)

| Pattern | One-line purpose |
|---|---|
| **Chain of Responsibility** | Pass a request along a chain until some object handles it. |
| **Command** | Encapsulate a request as an object (queueing, logging, undo). |
| **Interpreter** | Define a grammar + interpreter for sentences in a language. |
| **Iterator** | Access elements of an aggregate sequentially without exposing its representation. |
| **Mediator** | Encapsulate how a set of objects interact, so they don't refer to each other explicitly. |
| **Memento** | Capture/restore an object's internal state without violating encapsulation. |
| **Observer** | One-to-many dependency: a state change notifies all dependents automatically. |
| **State** | Let an object alter behavior when its internal state changes. |
| **Strategy** | Define a family of algorithms, encapsulate each, make them interchangeable. |
| **Template Method** | Define an algorithm's skeleton, deferring some steps to subclasses. |
| **Visitor** | Represent an operation over a set of classes without changing those classes. |

One-line intents above: https://en.wikipedia.org/wiki/Software_design_pattern

## Fuller notes — the most commonly used

- **Singleton:** one instance + global access. Legitimate for a truly single resource (e.g. a config/connection pool), but widely overused; it is global state in disguise, hides dependencies, and hurts testing/concurrency — https://www.forgesdlc.com/disciplines-engineering-software-engineering-patterns-gof-patterns.html **[secondary-only for the "rarely justified" judgement]**. In Python, a module-level instance or a simple class is usually enough — a Singleton class is rarely needed.
- **Factory Method:** creation deferred to subclasses — the framework/extension-point pattern (e.g. a `Document` creator whose subclasses create `PdfDocument` vs `HtmlDocument`).
- **Abstract Factory:** a factory of factories — one factory creates a *consistent family* (e.g. a `DarkThemeFactory` producing matching `Button` + `Checkbox` + `Window`, swappable for `LightThemeFactory`).
- **Builder:** step-by-step construction, often fluent, for objects with many optional parts (e.g. `new HttpRequest.Builder().url(…).timeout(…).header(…).build()`); avoids telescoping constructors and supports immutability.
- **Adapter:** wraps an incompatible interface so two types can work together (e.g. adapt a legacy `OldPaymentSdk.chargeCents()` to a new `PaymentGateway.charge(Money)`).
- **Decorator:** wraps an object with the same interface to add behavior per-instance, composably (e.g. `LoggingStream(CompressingStream(FileStream))`), a flexible alternative to subclassing.
- **Observer:** subject maintains a list of observers and notifies them on change — the heart of event systems, UI data binding, and pub/sub.
- **Strategy:** the algorithm is an injectable object behind an interface (e.g. `Checkout` holds a `DiscountStrategy`: `NoDiscount`, `PercentageDiscount`, `BulkDiscount`); swapping strategies needs no edit to the client — this is also the standard OCP/DIP implementation.
- **Command:** a request becomes an object with `execute()` (and optionally `undo()`), enabling queues, job schedulers, macros, and undo/redo.
- **Facade:** one simple entry point over a noisy subsystem (e.g. `VideoConverter.convert()` hiding codec, audio, and file I/O steps).

## How to use patterns (and how not to)

- A pattern is a **named solution to a recurring problem**, not a building block to use everywhere. Start from the problem: if there is no pain (no variation, no swapping, no undo), there is no pattern.
- Name the pattern when you use it — "this is a Strategy" tells the next reader the shape in one word.
- Learn the catalog at https://refactoring.guru/design-patterns/catalog — each pattern there has intent, problem, solution, structure diagram, and code in several languages.
- Runnable examples of Strategy, Observer, Decorator, Factory Method, and Singleton: `examples/design_patterns.py`.
