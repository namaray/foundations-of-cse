---
title: OOP Concepts
description: Procedural vs object-oriented programming, classes and objects, the four pillars (encapsulation, abstraction, inheritance, polymorphism), message passing, and reading UML class diagrams.
sidebar:
  label: "1. OOP concepts"
  order: 1
lesson:
  module: Core ideas
  outcomes:
    - Contrast procedural and object-oriented programming
    - Explain the difference between a class and an object
    - Define the four pillars of OOP with an example of each
    - Read a simple UML class diagram
  keyIdea: >-
    OOP models a program as **objects** that combine **state** (data) and **behaviour** (methods). A **class** is the blueprint; an **object** is an instance of it. The four pillars are **encapsulation** (hide the data), **abstraction** (show only what matters), **inheritance** (reuse by extending) and **polymorphism** (one interface, many forms).
---

## 1. Procedural vs object-oriented

| | Procedural (C) | Object-oriented (C++, Java) |
|---|---|---|
| Program is built from | Functions acting on separate data | Objects bundling data and functions |
| Data | Often global and shared, open to any function | Hidden inside objects; changed only through methods |
| Focus | The **steps** to perform | The **things** in the problem and their responsibilities |
| Reuse | Copying and calling functions | Inheritance and composition |
| Scales to large systems | Harder: changing data affects every function using it | Easier: changes stay inside a class |

OOP does not replace procedural thinking (methods are still written step by step); it adds a way to organise large programs.

**The same task both ways:** in C you write `deposit(&acc, 500)`: a function is handed the data. In Java you write `acc.deposit(500)`: you ask the object, and the object already has its own data.

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,717px)" class="dg" viewBox="0 0 640 235" role="img" aria-labelledby="oop-proc-t"><title id="oop-proc-t">Procedural functions all touch shared data; objects keep data and methods together.</title><defs><marker id="ah-oop-proc" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-proc-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-proc-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line" x1="120" y1="58" x2="188" y2="87" marker-end="url(#ah-oop-proc)"/><line class="dg-line" x1="120" y1="58" x2="188" y2="145" marker-end="url(#ah-oop-proc)"/><line class="dg-line" x1="120" y1="116" x2="188" y2="87" marker-end="url(#ah-oop-proc)"/><line class="dg-line" x1="120" y1="116" x2="188" y2="145" marker-end="url(#ah-oop-proc)"/><line class="dg-line" x1="120" y1="174" x2="188" y2="87" marker-end="url(#ah-oop-proc)"/><line class="dg-line" x1="120" y1="174" x2="188" y2="145" marker-end="url(#ah-oop-proc)"/><rect class="dg-cell" x="350" y="34" width="130" height="165" rx="10"/><rect class="dg-cell" x="500" y="34" width="130" height="165" rx="10"/><text class="dg-t-strong" x="140" y="14" text-anchor="middle">procedural</text><text class="dg-t-strong" x="490" y="14" text-anchor="middle">object-oriented</text><rect class="dg-cell-a" x="10" y="40" width="110" height="36" rx="5"/><text class="dg-t-a" x="65" y="58" text-anchor="middle" style="font-size:14px">deposit()</text><rect class="dg-cell-a" x="10" y="98" width="110" height="36" rx="5"/><text class="dg-t-a" x="65" y="116" text-anchor="middle" style="font-size:14px">withdraw()</text><rect class="dg-cell-a" x="10" y="156" width="110" height="36" rx="5"/><text class="dg-t-a" x="65" y="174" text-anchor="middle" style="font-size:14px">report()</text><rect class="dg-cell-b" x="190" y="69" width="90" height="36" rx="5"/><text class="dg-t-b" x="235" y="87" text-anchor="middle" style="font-size:14px">balances</text><rect class="dg-cell-b" x="190" y="127" width="90" height="36" rx="5"/><text class="dg-t-b" x="235" y="145" text-anchor="middle" style="font-size:14px">owners</text><text class="dg-t-strong" x="415" y="50" text-anchor="middle" style="font-size:14px">account a</text><rect class="dg-cell-b" x="365" y="66" width="100" height="32" rx="5"/><text class="dg-t-b" x="415" y="82" text-anchor="middle" style="font-size:14px">balance</text><rect class="dg-cell-a" x="365" y="110" width="100" height="32" rx="5"/><text class="dg-t-a" x="415" y="126" text-anchor="middle" style="font-size:14px">deposit()</text><rect class="dg-cell-a" x="365" y="150" width="100" height="32" rx="5"/><text class="dg-t-a" x="415" y="166" text-anchor="middle" style="font-size:14px">withdraw()</text><text class="dg-t-strong" x="565" y="50" text-anchor="middle" style="font-size:14px">account b</text><rect class="dg-cell-b" x="515" y="66" width="100" height="32" rx="5"/><text class="dg-t-b" x="565" y="82" text-anchor="middle" style="font-size:14px">balance</text><rect class="dg-cell-a" x="515" y="110" width="100" height="32" rx="5"/><text class="dg-t-a" x="565" y="126" text-anchor="middle" style="font-size:14px">deposit()</text><rect class="dg-cell-a" x="515" y="150" width="100" height="32" rx="5"/><text class="dg-t-a" x="565" y="166" text-anchor="middle" style="font-size:14px">withdraw()</text><text class="dg-t-b" x="145" y="222" text-anchor="middle" style="font-size:13px">any function can change any data</text><text class="dg-t-c" x="490" y="222" text-anchor="middle" style="font-size:13px">data changes only through its own methods</text></svg><figcaption>On the left, a wrong balance could be the fault of any function. On the right, only the methods in the same box could have caused it.</figcaption></figure>

## 2. Classes and objects

- A **class** is a blueprint describing what data an object holds (**attributes**, **fields**) and what it can do (**methods**, **member functions**).
- An **object** is a concrete **instance** of a class, with its own values. Many objects can be made from one class.

**Analogy:** the class `Car` is the design drawing; your car and my car are objects, each with its own colour and mileage.

```java
// Java
class BankAccount {

    // State: what each account remembers
    private String owner;
    private double balance;

    // Constructor: runs when a new account is created
    BankAccount(String owner) {
        this.owner = owner;
    }

    // Behaviour: what an account can do
    void deposit(double amount) {
        balance += amount;
    }

    double getBalance() {
        return balance;
    }
}

// Using the class: create an object, then call its methods
BankAccount a = new BankAccount("Rina");
a.deposit(500);
System.out.println(a.getBalance());    // prints 500.0
```

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,672px)" class="dg" viewBox="0 0 600 200" role="img" aria-labelledby="oop-class-t"><title id="oop-class-t">One class BankAccount and two objects made from it with different values.</title><defs><marker id="ah-oop-class" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-class-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-class-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line" x1="210" y1="80" x2="378" y2="53" marker-end="url(#ah-oop-class)" stroke-dasharray="5 4"/><line class="dg-line" x1="210" y1="115" x2="378" y2="153" marker-end="url(#ah-oop-class)" stroke-dasharray="5 4"/><rect class="dg-cell" x="10" y="30" width="200" height="134" rx="4"/><rect class="dg-cell-a" x="10" y="30" width="200" height="30" rx="4"/><text class="dg-t-a" x="110" y="45" text-anchor="middle" style="font-size:14px">BankAccount</text><text class="" x="20" y="75.5" text-anchor="start" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:12.5px">owner</text><text class="" x="20" y="96.5" text-anchor="start" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:12.5px">balance</text><line class="dg-line" x1="10" y1="112" x2="210" y2="112"/><text class="" x="20" y="127.5" text-anchor="start" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:12.5px">deposit()</text><text class="" x="20" y="148.5" text-anchor="start" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:12.5px">getBalance()</text><rect class="dg-cell" x="380" y="12" width="210" height="82" rx="4"/><rect class="dg-cell-c" x="380" y="12" width="210" height="30" rx="4"/><text class="dg-t-c" x="485" y="27" text-anchor="middle" style="font-size:14px">a : BankAccount</text><text class="" x="390" y="57.5" text-anchor="start" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:12.5px">owner = "Rina"</text><text class="" x="390" y="78.5" text-anchor="start" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:12.5px">balance = 500</text><rect class="dg-cell" x="380" y="112" width="210" height="82" rx="4"/><rect class="dg-cell-c" x="380" y="112" width="210" height="30" rx="4"/><text class="dg-t-c" x="485" y="127" text-anchor="middle" style="font-size:14px">b : BankAccount</text><text class="" x="390" y="157.5" text-anchor="start" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:12.5px">owner = "Tanvir"</text><text class="" x="390" y="178.5" text-anchor="start" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:12.5px">balance = 0</text><text class="dg-t-muted" x="295" y="46" text-anchor="middle" style="font-size:13px">new</text><text class="dg-t-muted" x="295" y="152" text-anchor="middle" style="font-size:13px">new</text><text class="dg-t-muted" x="110" y="184" text-anchor="middle" style="font-size:13px">the class: no values</text></svg><figcaption>The class lists what every account has. Each object fills in its own values, while the methods are shared.</figcaption></figure>

Every object has **state** (its field values), **behaviour** (its methods) and **identity** (it is a distinct object, even if another has equal values).

**Identity in practice:** two accounts can both belong to Rina and both hold 500, and they are still two accounts. A deposit into one does not change the other. In Java, `a == b` asks "are these the same object?", while `a.equals(b)` asks "do they have equal contents?" (if the class defines `equals`).

**Message passing:** objects interact by calling each other's methods: `a.deposit(500)` sends the message "deposit 500" to object `a`.

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,672px)" class="dg" viewBox="0 0 600 150" role="img" aria-labelledby="oop-message-t"><title id="oop-message-t">main sends the messages deposit and getBalance to the object a and gets 500 back.</title><defs><marker id="ah-oop-message" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-message-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-message-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line-a" x1="100" y1="48" x2="388" y2="48" marker-end="url(#ah-oop-message-a)"/><line class="dg-line-a" x1="100" y1="86" x2="388" y2="86" marker-end="url(#ah-oop-message-a)"/><line class="dg-line" x1="390" y1="122" x2="102" y2="122" marker-end="url(#ah-oop-message)" stroke-dasharray="5 4"/><rect class="dg-cell" x="10" y="15" width="90" height="120" rx="5"/><text x="55" y="75" text-anchor="middle" style="font-size:14px">main</text><rect class="dg-cell" x="390" y="15" width="200" height="113" rx="4"/><rect class="dg-cell-c" x="390" y="15" width="200" height="30" rx="4"/><text class="dg-t-c" x="490" y="30" text-anchor="middle" style="font-size:14px">a : BankAccount</text><text class="dg-t-b" x="400" y="60.5" text-anchor="start" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:12.5px">balance = 0 → 500</text><line class="dg-line" x1="390" y1="76" x2="590" y2="76"/><text class="" x="400" y="91.5" text-anchor="start" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:12.5px">deposit()</text><text class="" x="400" y="112.5" text-anchor="start" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:12.5px">getBalance()</text><text class="dg-t-a" x="244" y="35" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">a.deposit(500)</text><text class="dg-t-a" x="244" y="73" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">a.getBalance()</text><text class="dg-t-muted" x="244" y="109" text-anchor="middle" style="font-size:13px">answers 500</text></svg><figcaption>main never touches balance. It sends a message and the object does the work on its own data.</figcaption></figure>

## 3. The four pillars

| Pillar | Idea | Example |
|---|---|---|
| **Encapsulation** | Bundle data with the methods that use it, and **hide** the data behind an interface | `balance` is private; it can only change through `deposit` and `withdraw`, which check the rules |
| **Abstraction** | Expose **what** an object does, hide **how** | You call `list.sort()` without knowing the sorting algorithm; an abstract `Shape` has `area()` without saying how |
| **Inheritance** | Create a new class from an existing one, reusing and extending it ("is-a") | `SavingsAccount` extends `BankAccount` and adds interest |
| **Polymorphism** | The same call behaves differently depending on the object's actual type | `shape.area()` computes a circle's or a rectangle's area, whichever `shape` really is |

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,717px)" class="dg" viewBox="0 0 640 330" role="img" aria-labelledby="oop-pillars-t"><title id="oop-pillars-t">Encapsulation, abstraction, inheritance and polymorphism, each as a small picture.</title><defs><marker id="ah-oop-pillars" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-pillars-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-pillars-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><rect class="dg-cell" x="5" y="5" width="310" height="155" rx="10"/><rect class="dg-cell" x="325" y="5" width="310" height="155" rx="10"/><rect class="dg-cell" x="5" y="170" width="310" height="155" rx="10"/><rect class="dg-cell" x="325" y="170" width="310" height="155" rx="10"/><line class="dg-line-a" x1="105" y1="79" x2="133" y2="79" marker-end="url(#ah-oop-pillars-a)"/><line class="dg-line-a" x1="220" y1="79" x2="243" y2="79" marker-end="url(#ah-oop-pillars-a)"/><line class="dg-line-a" x1="455" y1="79" x2="488" y2="79" marker-end="url(#ah-oop-pillars-a)"/><path class="dg-line" d="M160,260 V251.5 H160"/><path class="dg-line" d="M160,243 V251.5"/><line class="dg-line-a" x1="455" y1="245" x2="493" y2="221" marker-end="url(#ah-oop-pillars-a)"/><line class="dg-line-a" x1="455" y1="245" x2="493" y2="269" marker-end="url(#ah-oop-pillars-a)"/><text class="dg-t-strong" x="160" y="23" text-anchor="middle">Encapsulation</text><text class="dg-t-muted" x="160" y="145" text-anchor="middle" style="font-size:12.5px">the data is reached only through methods</text><text class="dg-t-strong" x="480" y="23" text-anchor="middle">Abstraction</text><text class="dg-t-muted" x="480" y="145" text-anchor="middle" style="font-size:12.5px">you see what it does, not how</text><text class="dg-t-strong" x="160" y="188" text-anchor="middle">Inheritance</text><text class="dg-t-muted" x="160" y="310" text-anchor="middle" style="font-size:12.5px">a savings account is an account, plus more</text><text class="dg-t-strong" x="480" y="188" text-anchor="middle">Polymorphism</text><text class="dg-t-muted" x="480" y="310" text-anchor="middle" style="font-size:12.5px">same call, different behaviour</text><rect class="dg-cell" x="25" y="62" width="80" height="34" rx="5"/><text x="65" y="79" text-anchor="middle" style="font-size:14px">caller</text><rect class="dg-cell-a" x="135" y="62" width="85" height="34" rx="5"/><text class="dg-t-a" x="177.5" y="79" text-anchor="middle" style="font-size:14px">deposit()</text><rect class="dg-cell-b" x="245" y="58" width="62" height="42" rx="5"/><text class="dg-t-b" x="276" y="79" text-anchor="middle" style="font-size:13px">balance</text><rect class="dg-cell-a" x="345" y="62" width="110" height="34" rx="5"/><text class="dg-t-a" x="400" y="79" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">list.sort()</text><rect class="dg-cell-dim" x="490" y="52" width="128" height="54" rx="5"/><text x="554" y="79" text-anchor="middle" style="font-size:14px">some algorithm</text><rect class="dg-cell-a" x="95" y="200" width="130" height="30" rx="5"/><text class="dg-t-a" x="160" y="215" text-anchor="middle" style="font-size:14px">BankAccount</text><rect class="dg-cell-c" x="75" y="260" width="170" height="30" rx="5"/><text class="dg-t-c" x="160" y="275" text-anchor="middle" style="font-size:14px">SavingsAccount</text><path class="dg-cell" d="M160,230 l-8,13 h16 Z"/><rect class="dg-cell-a" x="345" y="228" width="110" height="34" rx="5"/><text class="dg-t-a" x="400" y="245" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:12.5px">shape.area()</text><rect class="dg-cell-c" x="495" y="204" width="122" height="32" rx="5"/><text class="dg-t-c" x="556" y="220" text-anchor="middle" style="font-size:14px">circle: πr²</text><rect class="dg-cell-c" x="495" y="254" width="122" height="32" rx="5"/><text class="dg-t-c" x="556" y="270" text-anchor="middle" style="font-size:14px">square: s²</text></svg><figcaption>The four pillars side by side. In a viva, draw the picture first and the definition follows from it.</figcaption></figure>

**One example for all four:** a `BankAccount` guards its balance (encapsulation), shows you only simple actions such as `deposit` (abstraction), is the starting point for `SavingsAccount` (inheritance), and each kind of account answers `monthEnd()` in its own way (polymorphism).

**Encapsulation vs abstraction**, a common viva question: encapsulation is about **hiding data** and protecting it (an implementation technique: private fields with public methods). Abstraction is about **hiding complexity** and showing only essential features (a design idea: interfaces and abstract classes). Encapsulation is one way to achieve abstraction.

## 4. Benefits of OOP

- **Modularity:** each class is a self-contained unit that can be built and tested separately.
- **Reusability:** classes can be reused and extended through inheritance and composition.
- **Maintainability:** hidden data can change without breaking code that uses the class.
- **Modelling:** objects map naturally onto real-world entities.
- **Extensibility:** polymorphism lets new types be added without changing existing code.

## 5. UML class diagrams

A class is drawn as a box with three compartments: name, attributes, methods. Visibility markers: `+` public, `-` private, `#` protected.

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,672px)" class="dg" viewBox="0 0 600 176" role="img" aria-labelledby="oop-uml-t"><title id="oop-uml-t">UML box for BankAccount with private attributes owner and balance and public methods deposit and getBalance.</title><defs><marker id="ah-oop-uml" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-uml-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-uml-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><rect class="dg-cell" x="185" y="15" width="230" height="134" rx="4"/><rect class="dg-cell-a" x="185" y="15" width="230" height="30" rx="4"/><text class="dg-t-a" x="300" y="30" text-anchor="middle" style="font-size:14px">BankAccount</text><text class="" x="195" y="60.5" text-anchor="start" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:12.5px">- owner : String</text><text class="" x="195" y="81.5" text-anchor="start" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:12.5px">- balance : double</text><line class="dg-line" x1="185" y1="97" x2="415" y2="97"/><text class="" x="195" y="112.5" text-anchor="start" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:12.5px">+ deposit(amt : double)</text><text class="" x="195" y="133.5" text-anchor="start" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:12.5px">+ getBalance() : double</text><text class="dg-t-strong" x="165" y="30" text-anchor="end" style="font-size:14px">name</text><text class="dg-t-strong" x="165" y="71" text-anchor="end" style="font-size:14px">attributes</text><text class="dg-t-muted" x="435" y="71" style="font-size:13px">− means private</text><text class="dg-t-strong" x="165" y="123" text-anchor="end" style="font-size:14px">methods</text><text class="dg-t-muted" x="435" y="123" style="font-size:13px">+ means public</text></svg><figcaption>The three compartments always come in this order. You may leave out the lower two when they do not matter.</figcaption></figure>

**Reading a line:** `- balance : double` means private, called `balance`, of type `double`. UML writes the type last, the opposite of Java.

| Relationship | Meaning | UML notation | Example |
|---|---|---|---|
| **Inheritance** (generalisation) | is-a | Hollow triangle arrow to the parent | `Savings` → `Account` |
| **Association** | uses or knows | Plain line | `Teacher` — `Student` |
| **Aggregation** | has-a; the part can exist alone | Hollow diamond at the whole | `Department` ◇— `Professor` |
| **Composition** | owns; the part dies with the whole | Filled diamond at the whole | `House` ◆— `Room` |
| Dependency | temporarily uses | Dashed arrow | A method parameter of another type |
| Realisation | implements an interface | Dashed line with a hollow triangle | `Circle` ⇢ `Drawable` |

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,717px)" class="dg" viewBox="0 0 640 322" role="img" aria-labelledby="oop-uml-rel-t"><title id="oop-uml-rel-t">The six UML relationships drawn between pairs of classes.</title><defs><marker id="ah-oop-uml-rel" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-uml-rel-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-uml-rel-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line" x1="110" y1="27" x2="216" y2="27"/><line class="dg-line" x1="110" y1="80" x2="216" y2="80" stroke-dasharray="5 4"/><line class="dg-line" x1="110" y1="133" x2="206" y2="133"/><line class="dg-line" x1="110" y1="186" x2="206" y2="186"/><line class="dg-line" x1="110" y1="239" x2="230" y2="239"/><line class="dg-line" x1="110" y1="292" x2="230" y2="292" stroke-dasharray="5 4"/><path class="dg-line" d="M219,285 L229,292 L219,299"/><rect class="dg-cell" x="10" y="9" width="100" height="36" rx="5"/><text x="60" y="27" text-anchor="middle" style="font-size:14px">Savings</text><rect class="dg-cell-a" x="230" y="9" width="105" height="36" rx="5"/><text class="dg-t-a" x="282.5" y="27" text-anchor="middle" style="font-size:14px">Account</text><path class="dg-cell" d="M230,27 l-14,-8 v16 Z"/><text class="dg-t-strong" x="360" y="18" style="font-size:14px">Inheritance</text><text class="dg-t-muted" x="360" y="37" style="font-size:12.5px">a savings account is an account</text><rect class="dg-cell" x="10" y="62" width="100" height="36" rx="5"/><text x="60" y="80" text-anchor="middle" style="font-size:14px">Circle</text><rect class="dg-cell-a" x="230" y="62" width="105" height="36" rx="5"/><text class="dg-t-a" x="282.5" y="80" text-anchor="middle" style="font-size:14px">Drawable</text><path class="dg-cell" d="M230,80 l-14,-8 v16 Z"/><text class="dg-t-strong" x="360" y="71" style="font-size:14px">Realisation</text><text class="dg-t-muted" x="360" y="90" style="font-size:12.5px">a circle keeps the promise &quot;can be drawn&quot;</text><rect class="dg-cell" x="10" y="115" width="100" height="36" rx="5"/><text x="60" y="133" text-anchor="middle" style="font-size:14px">Room</text><rect class="dg-cell-a" x="230" y="115" width="105" height="36" rx="5"/><text class="dg-t-a" x="282.5" y="133" text-anchor="middle" style="font-size:14px">House</text><path class="dg-head" d="M230,133 l-12,-7 l-12,7 l12,7 Z"/><text class="dg-t-strong" x="360" y="124" style="font-size:14px">Composition</text><text class="dg-t-muted" x="360" y="143" style="font-size:12.5px">no house, no rooms</text><rect class="dg-cell" x="10" y="168" width="100" height="36" rx="5"/><text x="60" y="186" text-anchor="middle" style="font-size:14px">Professor</text><rect class="dg-cell-a" x="230" y="168" width="105" height="36" rx="5"/><text class="dg-t-a" x="282.5" y="186" text-anchor="middle" style="font-size:14px">Department</text><path class="dg-cell" d="M230,186 l-12,-7 l-12,7 l12,7 Z"/><text class="dg-t-strong" x="360" y="177" style="font-size:14px">Aggregation</text><text class="dg-t-muted" x="360" y="196" style="font-size:12.5px">professors outlive the department</text><rect class="dg-cell" x="10" y="221" width="100" height="36" rx="5"/><text x="60" y="239" text-anchor="middle" style="font-size:14px">Student</text><rect class="dg-cell-a" x="230" y="221" width="105" height="36" rx="5"/><text class="dg-t-a" x="282.5" y="239" text-anchor="middle" style="font-size:14px">Teacher</text><text class="dg-t-strong" x="360" y="230" style="font-size:14px">Association</text><text class="dg-t-muted" x="360" y="249" style="font-size:12.5px">they know each other</text><rect class="dg-cell" x="10" y="274" width="100" height="36" rx="5"/><text x="60" y="292" text-anchor="middle" style="font-size:14px">Report</text><rect class="dg-cell-a" x="230" y="274" width="105" height="36" rx="5"/><text class="dg-t-a" x="282.5" y="292" text-anchor="middle" style="font-size:14px">Printer</text><text class="dg-t-strong" x="360" y="283" style="font-size:14px">Dependency</text><text class="dg-t-muted" x="360" y="302" style="font-size:12.5px">uses it only for a moment</text></svg><figcaption>The symbol sits at the blue end: the parent, the interface or the whole. Dashed lines are kept for interfaces and for short-lived use.</figcaption></figure>

**Aggregation or composition?** Ask: "if I delete the whole, does the part still make sense?" A professor without a department: yes, so aggregation. A room without its house: no, so composition.

## Summary

- OOP organises programs around objects that combine data and behaviour; a class is the blueprint, an object an instance.
- Encapsulation hides data behind methods; abstraction hides complexity behind interfaces.
- Inheritance reuses a class by extending it (is-a); polymorphism lets one call act differently per type.
- UML: `+ - #` for visibility; triangle for inheritance; hollow diamond for aggregation, filled for composition.

## Check yourself

<details>
<summary>What is the difference between a class and an object?</summary>

A class is a definition (a type, a blueprint) and uses no memory for data by itself. An object is a specific instance created from it, with its own memory and field values.
</details>

<details>
<summary>Give an example distinguishing aggregation from composition.</summary>

Aggregation: a department has professors, but a professor still exists if the department closes. Composition: a house has rooms, and the rooms cease to exist if the house is demolished.
</details>

<details>
<summary>Is encapsulation the same as abstraction?</summary>

No. Encapsulation hides an object's data and controls access to it. Abstraction hides unnecessary detail and exposes only the essential behaviour. Encapsulation is a means of achieving abstraction.
</details>
