# OOP Anti-Patterns

## God object / God class (Blob)

One class that knows and does too much — hundreds of lines, 20+ methods spanning unrelated concerns; every feature touches it.

- **Fix:** split by reason-to-change (SRP). Each split piece gets its own name, its own tests, and its own reason to exist.
- Source: https://www.calibreos.com/learn/lld-antipatterns **[secondary-only]**; https://www.compilenrun.com/docs/fundamental/architecture/arch-modern-patterns/arch-anti-patterns/ **[secondary-only]**

## Anemic domain model

Domain objects are bags of getters/setters with no behavior; all business logic lives in services. Named by Martin Fowler (2003) as "the fundamental horror … contrary to the basic idea of object-oriented design; which is to combine data and process together" — it pays the cost of a domain model without its benefits.

- **Fix:** move the behavior to the object that owns the data (`rental.extend(days)` instead of `RentalService.extend(rental, days)` checking the rental's fields).
- Fowler's caveat in the same essay: a domain model isn't always the best tool — Transaction Script is legitimate for simple logic.
- Source (primary): https://martinfowler.com/bliki/AnemicDomainModel.html

## Shotgun surgery

One small change requires edits in many classes/files (e.g. adding a payment field touches request, response, validator, repository, mapper, event, audit).

- **Fix:** move the concept into one place. If the field's meaning lives in one class, adding it should touch one class.
- Source: https://www.calibreos.com/learn/lld-antipatterns **[secondary-only]**

## Feature envy

A method uses another class's data/methods more than its own (e.g. `Order.calculateDiscount()` repeatedly calling `customer.getTier()`, `getLoyaltyPoints()`, `getJoinDate()`).

- **Fix:** move the method to the envied class (`customer.discount_for(order)`).
- Source: https://www.calibreos.com/learn/lld-antipatterns **[secondary-only]**

## Primitive obsession

Domain concepts represented by raw primitives — `email: String`, `amount: int` (cents or dollars?), `userId: long`. Validation scatters and bugs hide.

- **Fix:** value objects (`Email`, `Money(amount, currency)`). Validation lives in one constructor; the type itself documents the unit.
- Source: https://www.calibreos.com/learn/lld-antipatterns **[secondary-only]**

## Circular dependency

A depends on B and B depends on A (directly or through a chain) — neither can be built, tested, or understood alone; often a sign a shared concept should be extracted or the dependency inverted.

- **Fix:** extract the shared concept into a third class both depend on, or invert the dependency (A depends on an interface B implements).
- **[secondary-only — no primary source found in this pass; standard textbook definition]**

## Inappropriate intimacy / data class

Two classes overly entwined, reaching into each other's privates; and a class that is only fields + getters/setters (the anemic model's building block).

- **Fix:** the same as feature envy — move the behavior to the data, or merge the two classes if they truly cannot live apart.
- Source: https://antipatterns.dev/article/Top_10_Antipatterns_in_ObjectOriented_Programming.html **[secondary-only]**

## Detection checklist (run before shipping a design)

- [ ] Any class over ~200 lines or 15+ public methods? → god object candidate.
- [ ] Any class with only getters/setters? → anemic / data class.
- [ ] Any method calling 3+ getters on the same foreign object? → feature envy.
- [ ] Any concept (email, money, date range) as a raw `str`/`int` in 3+ places? → primitive obsession.
- [ ] One change touching 4+ files? → shotgun surgery.
- [ ] A imports B and B imports A? → circular dependency.
