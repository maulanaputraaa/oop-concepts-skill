// Four pillars of OOP — TypeScript example.
//
// Run:  node examples/four_pillars.ts
// (Node 24 type stripping — no build step, no tsc needed.)
//
// CONSTRAINT: this file uses ERASABLE SYNTAX ONLY — explicit field
// declarations, no parameter properties, no enums, no namespaces —
// because Node strips types without a type checker. Anything
// non-erasable fails at runtime (ERR_UNSUPPORTED_TYPESCRIPT_SYNTAX).
// Re-check with `tsc` before using it in a real TypeScript project.

// --- Abstraction: callers depend on the contract (Shape), not the
// --- implementation. Interface = the contract.
interface Shape {
  area(): number;
}

class Circle implements Shape {
  private radius: number;
  constructor(radius: number) {
    this.radius = radius;
  }
  area(): number {
    return Math.PI * this.radius ** 2;
  }
}

class Rectangle implements Shape {
  private width: number;
  private height: number;
  constructor(width: number, height: number) {
    this.width = width;
    this.height = height;
  }
  area(): number {
    return this.width * this.height;
  }
}

// --- Encapsulation: balance changes only through methods that enforce
// --- the invariant. `private` is enforced by the TypeScript compiler.
class BankAccount {
  private balance: number;
  constructor(balance: number = 0) {
    this.balance = balance;
  }
  deposit(amount: number): void {
    if (amount <= 0) throw new Error("amount must be positive");
    this.balance += amount;
  }
  withdraw(amount: number): void {
    if (amount <= 0) throw new Error("amount must be positive");
    if (amount > this.balance) throw new Error("insufficient funds");
    this.balance -= amount;
  }
  getBalance(): number {
    return this.balance;
  }
}

// --- Inheritance: Dog reuses Animal's behavior and adds its own.
abstract class Animal {
  protected name: string;
  constructor(name: string) {
    this.name = name;
  }
  eat(): string {
    return `${this.name} eats`;
  }
  abstract speak(): string;
}

class Dog extends Animal {
  speak(): string {
    return `${this.name} barks`;
  }
}

// --- Polymorphism: one function, each shape computes its own area.
function totalArea(shapes: Shape[]): number {
  return shapes.reduce((sum, s) => sum + s.area(), 0);
}

function assertEq(actual: unknown, expected: unknown, label: string): void {
  if (actual !== expected) {
    throw new Error(`FAIL: ${label} — expected ${expected}, got ${actual}`);
  }
  console.log(`PASS: ${label}`);
}

function main(): void {
  // Encapsulation
  const account = new BankAccount(100);
  account.deposit(50);
  account.withdraw(30);
  assertEq(account.getBalance(), 120, "encapsulation — withdraw() enforces the balance invariant");
  try {
    account.withdraw(999);
    throw new Error("FAIL: overdraft was allowed");
  } catch (e) {
    if ((e as Error).message === "FAIL: overdraft was allowed") throw e;
  }

  // Abstraction + polymorphism
  const shapes: Shape[] = [new Circle(2), new Rectangle(3, 4)];
  const total = totalArea(shapes);
  if (Math.abs(total - (Math.PI * 4 + 12)) > 0.001) {
    throw new Error(`FAIL: polymorphism — total area ${total}`);
  }
  console.log("PASS: abstraction/polymorphism — one totalArea() call, each shape computes its own area");

  // Inheritance
  const dog = new Dog("Rex");
  assertEq(dog.eat(), "Rex eats", "inheritance — Dog reuses Animal.eat()");
  assertEq(dog.speak(), "Rex barks", "inheritance — Dog adds speak()");
}

main();
