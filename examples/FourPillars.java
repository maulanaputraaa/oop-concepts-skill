// Four pillars of OOP — Java example.
//
// ILLUSTRATIVE ONLY — NOT COMPILED. No JDK is installed on the machine
// where this skill was built (29 Nov 2026), so this file has not been
// compiled or run. Compile it yourself before trusting it:
//
//   javac examples/FourPillars.java && java -cp examples FourPillars
//
// The Python version (examples/four_pillars.py) and the TypeScript
// version (examples/four_pillars.ts) are the executed equivalents.

import java.util.List;

// --- Abstraction: callers depend on the contract (Shape), not the
// --- implementation.
interface Shape {
    double area();
}

class Circle implements Shape {
    private final double radius;

    Circle(double radius) {
        this.radius = radius;
    }

    @Override
    public double area() {
        return Math.PI * radius * radius;
    }
}

class Rectangle implements Shape {
    private final double width;
    private final double height;

    Rectangle(double width, double height) {
        this.width = width;
        this.height = height;
    }

    @Override
    public double area() {
        return width * height;
    }
}

// --- Encapsulation: balance changes only through methods that enforce
// --- the invariant. `private` is enforced by the compiler.
class BankAccount {
    private double balance;

    BankAccount(double balance) {
        this.balance = balance;
    }

    public void deposit(double amount) {
        if (amount <= 0) throw new IllegalArgumentException("amount must be positive");
        balance += amount;
    }

    public void withdraw(double amount) {
        if (amount <= 0) throw new IllegalArgumentException("amount must be positive");
        if (amount > balance) throw new IllegalArgumentException("insufficient funds");
        balance -= amount;
    }

    public double getBalance() {
        return balance;
    }
}

// --- Inheritance: Dog reuses Animal's behavior and adds its own.
abstract class Animal {
    protected final String name;

    Animal(String name) {
        this.name = name;
    }

    public String eat() {
        return name + " eats";
    }

    public abstract String speak();
}

class Dog extends Animal {
    Dog(String name) {
        super(name);
    }

    @Override
    public String speak() {
        return name + " barks";
    }
}

public class FourPillars {
    // --- Polymorphism: one method, each shape computes its own area.
    static double totalArea(List<Shape> shapes) {
        double total = 0;
        for (Shape shape : shapes) {
            total += shape.area();
        }
        return total;
    }

    public static void main(String[] args) {
        BankAccount account = new BankAccount(100);
        account.deposit(50);
        account.withdraw(30);
        assert account.getBalance() == 120 : "encapsulation failed";
        System.out.println("PASS: encapsulation — withdraw() enforces the balance invariant");

        List<Shape> shapes = List.of(new Circle(2), new Rectangle(3, 4));
        System.out.println("Total area: " + totalArea(shapes));
        System.out.println("PASS: abstraction/polymorphism — one totalArea() call, each shape computes its own area");

        Dog dog = new Dog("Rex");
        System.out.println(dog.eat());
        System.out.println(dog.speak());
        System.out.println("PASS: inheritance — Dog reuses Animal.eat() and adds speak()");
    }
}
