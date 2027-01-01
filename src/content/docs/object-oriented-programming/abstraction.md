---
title: Abstract Classes and Interfaces
description: Abstraction in practice, pure virtual functions and abstract classes in C++, abstract classes and interfaces in Java, default and static interface methods, and choosing between an abstract class and an interface.
sidebar:
  label: "6. Abstract classes and interfaces"
  order: 6
lesson:
  module: Core ideas
  prerequisites:
    - label: Polymorphism
      link: /object-oriented-programming/polymorphism/
  outcomes:
    - Write abstract classes in C++ and Java
    - Define and implement Java interfaces, including default methods
    - Choose between an abstract class and an interface for a design
  keyIdea: >-
    An **abstract class** is a partial blueprint that cannot be instantiated: it can hold state and some implemented methods, but leaves others for subclasses. An **interface** is a pure contract of what an object can do. Programming against these abstractions instead of concrete classes lets implementations change freely.
---

## 1. Abstraction in practice

Abstraction means exposing **what** something does while hiding **how**. In OOP it is achieved with abstract classes and interfaces: code depends on the abstract type, and any concrete class satisfying it can be plugged in.

```java
// The parameter type is the interface List, not one particular class.
// So this works with an ArrayList, a LinkedList, or any other list.
void printAll(List<String> items) {
    for (String item : items) {
        System.out.println(item);
    }
}
```

`printAll` neither knows nor cares which kind of list it receives.

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,672px)" class="dg" viewBox="0 0 600 190" role="img" aria-labelledby="oop-plug-t"><title id="oop-plug-t">printAll depends only on the List interface, which ArrayList and LinkedList implement.</title><defs><marker id="ah-oop-plug" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-plug-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-plug-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line-a" x1="150" y1="50" x2="308" y2="50" marker-end="url(#ah-oop-plug-a)"/><path class="dg-line" d="M300,142 V122 H400" stroke-dasharray="5 4"/><path class="dg-line" d="M400,103 V122" stroke-dasharray="5 4"/><path class="dg-line" d="M500,142 V122 H400" stroke-dasharray="5 4"/><path class="dg-line" d="M400,103 V122" stroke-dasharray="5 4"/><rect class="dg-cell-a" x="10" y="28" width="140" height="44" rx="5"/><text class="dg-t-a" x="80" y="50" text-anchor="middle" style="font-size:14px">printAll(items)</text><rect class="dg-cell" x="310" y="15" width="180" height="75" rx="4"/><rect class="dg-cell" x="310" y="15" width="180" height="44" rx="4"/><text class="dg-t-muted" x="400" y="28" text-anchor="middle" style="font-size:11.5px">«interface»</text><text class="dg-t-strong" x="400" y="44" text-anchor="middle" style="font-size:14px">List</text><text class="" x="320" y="74.5" text-anchor="start" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:12.5px">get(), size(), ...</text><text class="dg-t-a" x="229" y="36" text-anchor="middle" style="font-size:13px">knows only this</text><rect class="dg-cell-c" x="230" y="142" width="140" height="40" rx="5"/><text class="dg-t-c" x="300" y="162" text-anchor="middle" style="font-size:14px">ArrayList</text><path class="dg-cell" d="M400,90 l-8,13 h16 Z"/><rect class="dg-cell-c" x="430" y="142" width="140" height="40" rx="5"/><text class="dg-t-c" x="500" y="162" text-anchor="middle" style="font-size:14px">LinkedList</text><path class="dg-cell" d="M400,90 l-8,13 h16 Z"/></svg><figcaption>printAll is connected to the promise, not to a particular list. A list class written next year will work with it too.</figcaption></figure>

**An everyday picture:** a car's pedals. You know that the right pedal means "go", whether the car burns petrol or runs on a battery. The pedals are the interface, the engine is the hidden implementation.

## 2. Abstract classes in C++

A **pure virtual function** has `= 0` instead of a body. A class with at least one pure virtual function is **abstract**: you cannot create objects of it, only of derived classes that override every pure virtual function.

```cpp
class Shape {                            // abstract class
public:
    virtual double area() const = 0;     // pure virtual: no body
    virtual ~Shape() = default;
    void describe() const {              // an ordinary, implemented method
        cout << "Area: " << area() << "\n";
    }
};

class Circle : public Shape {
    double r;
public:
    Circle(double r) : r(r) {}
    double area() const override { return 3.14159 * r * r; }
};

// Shape s;           // error: cannot instantiate an abstract class
Shape *s = new Circle(2);   // fine: pointer to the abstract base
s->describe();              // Area: 12.5664
```

**Why have a method with no body?** Ask "what is the area of a shape?" There is no sensible answer until you know which shape. Returning 0 would be a lie that nobody notices. `= 0` makes the compiler insist that every real shape gives an answer.

A derived class that doesn't override every pure virtual function is itself abstract. C++ has no separate "interface" keyword: a class with **only** pure virtual functions (and a virtual destructor) serves as one.

## 3. Abstract classes in Java

```java
// "abstract" means: you cannot write new Employee(...)
abstract class Employee {

    // An abstract class can hold data ...
    protected String name;

    // ... and a constructor, which subclasses call with super()
    Employee(String name) {
        this.name = name;
    }

    // Abstract method: no body, so every subclass must write its own
    abstract double salary();

    // Ordinary method: written once here, shared by all subclasses
    void printPayslip() {
        System.out.println(name + ": " + salary());
    }
}

class Manager extends Employee {

    Manager(String name) {
        super(name);    // let Employee store the name
    }

    // Fills in the missing method
    @Override
    double salary() {
        return 80000;
    }
}
```

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,717px)" class="dg" viewBox="0 0 640 225" role="img" aria-labelledby="oop-abstract-t"><title id="oop-abstract-t">Employee writes printPayslip and leaves salary blank; Manager and Engineer fill it in.</title><defs><marker id="ah-oop-abstract" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-abstract-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-abstract-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><path class="dg-line" d="M160,158 V153 H320"/><path class="dg-line" d="M320,148 V153"/><path class="dg-line" d="M480,158 V153 H320"/><path class="dg-line" d="M320,148 V153"/><rect class="dg-cell" x="205" y="8" width="230" height="127" rx="4"/><rect class="dg-cell-a" x="205" y="8" width="230" height="44" rx="4"/><text class="dg-t-a" x="320" y="21" text-anchor="middle" style="font-size:11.5px">«abstract»</text><text class="dg-t-a" x="320" y="37" text-anchor="middle" style="font-size:14px">Employee</text><text class="" x="215" y="67.5" text-anchor="start" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:12.5px">name</text><line class="dg-line" x1="205" y1="83" x2="435" y2="83"/><text class="" x="215" y="98.5" text-anchor="start" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:12.5px">printPayslip()  written</text><text class="dg-t-b" x="215" y="119.5" text-anchor="start" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:12.5px">salary()        blank</text><rect class="dg-cell" x="60" y="158" width="200" height="61" rx="4"/><rect class="dg-cell-c" x="60" y="158" width="200" height="30" rx="4"/><text class="dg-t-c" x="160" y="173" text-anchor="middle" style="font-size:14px">Manager</text><text class="dg-t-c" x="70" y="203.5" text-anchor="start" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:12.5px">salary()  80000</text><path class="dg-cell" d="M320,135 l-8,13 h16 Z"/><rect class="dg-cell" x="380" y="158" width="200" height="61" rx="4"/><rect class="dg-cell-c" x="380" y="158" width="200" height="30" rx="4"/><text class="dg-t-c" x="480" y="173" text-anchor="middle" style="font-size:14px">Engineer</text><text class="dg-t-c" x="390" y="203.5" text-anchor="start" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:12.5px">salary()  60000</text><path class="dg-cell" d="M320,135 l-8,13 h16 Z"/><text class="dg-t-muted" x="15" y="60" text-anchor="start" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">new Employee()</text><text class="dg-t-b" x="15" y="82" style="font-size:12.5px">not allowed: a blank is left</text><text class="dg-t-muted" x="455" y="60" text-anchor="start" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">new Manager(...)</text><text class="dg-t-c" x="455" y="82" style="font-size:12.5px">allowed: no blanks</text></svg><figcaption>An abstract class is a form with a blank in it. Each subclass fills in the blank, and only then can objects be created.</figcaption></figure>

**Trace:** `new Manager("Rina").printPayslip()` prints `Rina: 80000.0`. The call goes **up** to `Employee` for `printPayslip`, which calls `salary()`, which goes **down** to `Manager`. The parent fixes the steps and the child fills in the gap. This is called the **Template Method** pattern.

- Declared with `abstract`; cannot be instantiated with `new`.
- May have constructors, fields, and both abstract and concrete methods.
- A class can extend only **one** abstract class.

## 4. Interfaces in Java

An **interface** declares what a class can do, without saying how.

```java
interface Drawable {

    // No body: every class that implements Drawable must write this.
    // It is public and abstract even though we did not say so.
    void draw();

    // Default method (Java 8+): has a body, so classes get it for free
    default void drawTwice() {
        draw();
        draw();
    }

    // Static method (Java 8+): called as Drawable.empty()
    static Drawable empty() {
        return () -> {};    // a Drawable that draws nothing
    }
}

interface Resizable {
    void resize(double factor);
}

// One class can implement several interfaces
class Image implements Drawable, Resizable {
    private double width = 100;

    // From Drawable (must be public)
    @Override
    public void draw() {
        System.out.println("Drawing image, width " + width);
    }

    // From Resizable (must be public)
    @Override
    public void resize(double factor) {
        width = width * factor;
    }
}
```

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,694px)" class="dg" viewBox="0 0 620 205" role="img" aria-labelledby="oop-interface-t"><title id="oop-interface-t">Image implements both Drawable and Resizable.</title><defs><marker id="ah-oop-interface" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-interface-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-interface-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><path class="dg-line" d="M170,156 V138 H105" stroke-dasharray="5 4"/><path class="dg-line" d="M105,117 V138" stroke-dasharray="5 4"/><path class="dg-line" d="M240,156 V138 H305" stroke-dasharray="5 4"/><path class="dg-line" d="M305,96 V138" stroke-dasharray="5 4"/><rect class="dg-cell" x="20" y="8" width="170" height="96" rx="4"/><rect class="dg-cell-a" x="20" y="8" width="170" height="44" rx="4"/><text class="dg-t-a" x="105" y="21" text-anchor="middle" style="font-size:11.5px">«interface»</text><text class="dg-t-a" x="105" y="37" text-anchor="middle" style="font-size:14px">Drawable</text><text class="" x="30" y="67.5" text-anchor="start" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:12.5px">draw()</text><text class="" x="30" y="88.5" text-anchor="start" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:12.5px">drawTwice()</text><rect class="dg-cell" x="220" y="8" width="170" height="75" rx="4"/><rect class="dg-cell-b" x="220" y="8" width="170" height="44" rx="4"/><text class="dg-t-b" x="305" y="21" text-anchor="middle" style="font-size:11.5px">«interface»</text><text class="dg-t-b" x="305" y="37" text-anchor="middle" style="font-size:14px">Resizable</text><text class="" x="230" y="67.5" text-anchor="start" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:12.5px">resize()</text><rect class="dg-cell-c" x="125" y="156" width="160" height="42" rx="5"/><text class="dg-t-c" x="205" y="177" text-anchor="middle">Image</text><path class="dg-cell" d="M105,104 l-8,13 h16 Z"/><path class="dg-cell" d="M305,83 l-8,13 h16 Z"/><text class="dg-t-muted" x="510" y="30" text-anchor="middle" style="font-size:13px">one Image, seen through</text><text class="dg-t-a" x="420" y="64" text-anchor="start" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">Drawable d</text><text class="dg-t-muted" x="420" y="83" style="font-size:13px">draw, drawTwice</text><text class="dg-t-b" x="420" y="114" text-anchor="start" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">Resizable r</text><text class="dg-t-muted" x="420" y="133" style="font-size:13px">resize only</text><text class="dg-t-c" x="420" y="164" text-anchor="start" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">Image i</text><text class="dg-t-muted" x="420" y="183" style="font-size:13px">everything</text></svg><figcaption>A class has one parent class but can sign several contracts. The type of the variable decides which contract you can use.</figcaption></figure>

**Two things to notice:**

- `draw` in `Image` must be written `public`. Interface methods are public, and an implementation may not be less visible, so leaving the word out is a compile error.
- The **variable's** type decides what you may call. With `Drawable d = new Image();`, `d.draw()` is fine, but `d.resize(2)` does not compile, even though the object can do it.

- Fields in an interface are implicitly `public static final` (constants).
- A class can **implement many** interfaces, which is how Java offers multiple inheritance of type.
- An interface can extend other interfaces.
- An interface with exactly one abstract method is a **functional interface** and can be implemented with a lambda (`Runnable`, `Comparator`).

## 5. Abstract class or interface?

| | Abstract class | Interface |
|---|---|---|
| Instantiable | No | No |
| State (instance fields) | Yes | No (constants only) |
| Constructors | Yes | No |
| Methods | Abstract and concrete | Abstract, plus `default`, `static` and `private` methods |
| Access modifiers on methods | Any | Public (or private helpers) |
| How many a class can use | **One** (extends) | **Many** (implements) |
| Relationship expressed | "**is-a** kind of" (shared identity and code) | "**can do**" (a capability) |

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,672px)" class="dg" viewBox="0 0 600 200" role="img" aria-labelledby="oop-choose-t"><title id="oop-choose-t">Choose an abstract class when classes share fields or code, otherwise an interface.</title><defs><marker id="ah-oop-choose" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-choose-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-choose-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><path class="dg-line" d="M150,45 V26 H358" marker-end="url(#ah-oop-choose)"/><path class="dg-line" d="M150,155 V174 H358" marker-end="url(#ah-oop-choose)"/><line class="dg-line" x1="475" y1="49" x2="475" y2="150" marker-end="url(#ah-oop-choose)" stroke-dasharray="5 4"/><path class="dg-cell-b" d="M5.0,100 L150,45.0 L295.0,100 L150,155.0 Z"/><text class="dg-t-b" x="150" y="100" text-anchor="middle" style="font-size:14px">Do they share fields or code?</text><text class="dg-t-strong" x="255" y="13" text-anchor="middle" style="font-size:13px">yes</text><rect class="dg-cell-a" x="360" y="5" width="230" height="44" rx="5"/><text class="dg-t-a" x="475" y="27" text-anchor="middle">abstract class</text><text class="dg-t-strong" x="255" y="188" text-anchor="middle" style="font-size:13px">no</text><rect class="dg-cell-c" x="360" y="152" width="230" height="44" rx="5"/><text class="dg-t-c" x="475" y="174" text-anchor="middle">interface</text><text class="dg-t-muted" x="465" y="92" text-anchor="end" style="font-size:13px">also needs other types?</text><text class="dg-t-muted" x="465" y="110" text-anchor="end" style="font-size:13px">add interfaces</text></svg><figcaption>A quick way to decide. If you end up at the abstract class, the same class can still implement as many interfaces as it likes.</figcaption></figure>

**Rules of thumb:**

- Use an **abstract class** when related classes share state and code, such as `Employee` with common fields and a payslip method.
- Use an **interface** to describe a capability that unrelated classes can have, such as `Comparable`, `Serializable` or `Drawable`, or when a class needs several such types.
- Many designs use both: an interface for the contract and an abstract class providing a partial implementation (Java's `List` and `AbstractList`).

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,717px)" class="dg" viewBox="0 0 640 190" role="img" aria-labelledby="oop-layers-t"><title id="oop-layers-t">List promises the methods, AbstractList writes the common ones, ArrayList finishes the rest.</title><defs><marker id="ah-oop-layers" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-layers-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-layers-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><text class="dg-t-strong" x="10" y="23" style="font-size:14px">List</text><text class="dg-t-muted" x="10" y="42" style="font-size:12.5px">interface</text><rect class="dg-cell-dim" x="150" y="12" width="54" height="40" rx="5"/><rect class="dg-cell-dim" x="208" y="12" width="54" height="40" rx="5"/><rect class="dg-cell-dim" x="266" y="12" width="54" height="40" rx="5"/><rect class="dg-cell-dim" x="324" y="12" width="54" height="40" rx="5"/><rect class="dg-cell-dim" x="382" y="12" width="54" height="40" rx="5"/><text x="460" y="32" style="font-size:14px">promises every method</text><text class="dg-t-strong" x="10" y="85" style="font-size:14px">AbstractList</text><text class="dg-t-muted" x="10" y="104" style="font-size:12.5px">abstract class</text><rect class="dg-cell-c" x="150" y="74" width="54" height="40" rx="5"/><rect class="dg-cell-c" x="208" y="74" width="54" height="40" rx="5"/><rect class="dg-cell-c" x="266" y="74" width="54" height="40" rx="5"/><rect class="dg-cell-dim" x="324" y="74" width="54" height="40" rx="5"/><rect class="dg-cell-dim" x="382" y="74" width="54" height="40" rx="5"/><text x="460" y="94" style="font-size:14px">writes the common ones</text><text class="dg-t-strong" x="10" y="147" style="font-size:14px">ArrayList</text><text class="dg-t-muted" x="10" y="166" style="font-size:12.5px">concrete class</text><rect class="dg-cell-c" x="150" y="136" width="54" height="40" rx="5"/><rect class="dg-cell-c" x="208" y="136" width="54" height="40" rx="5"/><rect class="dg-cell-c" x="266" y="136" width="54" height="40" rx="5"/><rect class="dg-cell-c" x="324" y="136" width="54" height="40" rx="5"/><rect class="dg-cell-c" x="382" y="136" width="54" height="40" rx="5"/><text x="460" y="156" style="font-size:14px">writes the rest</text></svg><figcaption>Each square is a method: dashed is only promised, teal is written. The abstract class saves every new list from writing the same common methods again.</figcaption></figure>

## Summary

- Abstraction means depending on what an object does, not how; abstract classes and interfaces are the tools.
- C++: a class with a pure virtual function (`= 0`) is abstract and cannot be instantiated.
- Java abstract classes can hold state, constructors and concrete methods; a class extends only one.
- Java interfaces declare capabilities; a class implements many; Java 8 added default and static methods.
- Abstract class for shared identity and code; interface for a capability or a contract.

## Check yourself

<details>
<summary>Can an abstract class have a constructor? Why, if it can't be instantiated?</summary>

Yes. The constructor runs when a concrete subclass is created (through `super(...)` or the C++ base initialiser), to initialise the fields the abstract class declares.
</details>

<details>
<summary>Can a Java interface have instance fields?</summary>

No. Any field declared in an interface is implicitly `public static final`: a shared constant, not per-object state.
</details>

<details>
<summary>Comparable is an interface rather than an abstract class. Why?</summary>

Being comparable is a capability shared by unrelated types (strings, dates, numbers, your own classes). Those classes already have their own superclasses, and a class can implement many interfaces but extend only one class.
</details>
