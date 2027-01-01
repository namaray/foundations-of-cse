---
title: Inheritance
description: Base and derived classes, types of inheritance, access modes in C++, constructor and destructor order, method overriding and super, the diamond problem and virtual inheritance, and composition vs inheritance.
sidebar:
  label: "4. Inheritance"
  order: 4
lesson:
  module: Core ideas
  prerequisites:
    - label: Encapsulation
      link: /object-oriented-programming/encapsulation/
  outcomes:
    - Write derived classes in C++ and Java and call base-class constructors
    - Name the types of inheritance and say which each language supports
    - Predict constructor and destructor call order
    - Explain the diamond problem and how C++ and Java avoid it
  keyIdea: >-
    Inheritance creates a **derived** (child) class from a **base** (parent) class, inheriting its members and adding or overriding behaviour. It models an **is-a** relationship. Base parts are constructed first and destroyed last. Multiple inheritance can cause the **diamond problem**, which C++ solves with virtual inheritance and Java avoids by allowing only single class inheritance.
---

## 1. Basics

```cpp
// C++
class Animal {
protected:
    string name;
public:
    Animal(string n) : name(n) {}
    void eat() { cout << name << " eats\n"; }
};

class Dog : public Animal {                 // Dog is-an Animal
public:
    Dog(string n) : Animal(n) {}            // call the base constructor
    void bark() { cout << name << " barks\n"; }
};

Dog d("Rex");
d.eat();     // inherited: "Rex eats"
d.bark();    // its own:   "Rex barks"
```

```java
// Java
class Animal {

    // protected: subclasses can use it directly
    protected String name;

    Animal(String name) {
        this.name = name;
    }

    void eat() {
        System.out.println(name + " eats");
    }
}

// Dog gets name and eat() from Animal
class Dog extends Animal {

    Dog(String name) {
        super(name);    // call Animal's constructor; must come first
    }

    // Something only dogs can do
    void bark() {
        System.out.println(name + " barks");
    }
}

// Using the classes
Dog d = new Dog("Rex");
d.eat();     // inherited from Animal: prints Rex eats
d.bark();    // Dog's own method: prints Rex barks
```

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,694px)" class="dg" viewBox="0 0 620 212" role="img" aria-labelledby="oop-dog-t"><title id="oop-dog-t">Dog inherits from Animal, so a Dog object contains an Animal part and a Dog part.</title><defs><marker id="ah-oop-dog" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-dog-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-dog-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><path class="dg-line" d="M105,145 V130.0 H105"/><path class="dg-line" d="M105,115 V130.0"/><rect class="dg-cell-c" x="320" y="32" width="240" height="155" rx="10"/><rect class="dg-cell" x="20" y="10" width="170" height="92" rx="4"/><rect class="dg-cell-a" x="20" y="10" width="170" height="30" rx="4"/><text class="dg-t-a" x="105" y="25" text-anchor="middle" style="font-size:14px">Animal</text><text class="" x="30" y="55.5" text-anchor="start" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:12.5px">name</text><line class="dg-line" x1="20" y1="71" x2="190" y2="71"/><text class="" x="30" y="86.5" text-anchor="start" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:12.5px">eat()</text><rect class="dg-cell" x="20" y="145" width="170" height="61" rx="4"/><rect class="dg-cell-c" x="20" y="145" width="170" height="30" rx="4"/><text class="dg-t-c" x="105" y="160" text-anchor="middle" style="font-size:14px">Dog</text><text class="" x="30" y="190.5" text-anchor="start" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:12.5px">bark()</text><path class="dg-cell" d="M105,102 l-8,13 h16 Z"/><text class="dg-t-strong" x="440" y="14" text-anchor="middle" style="font-size:14px">the object d in memory</text><rect class="dg-cell-a" x="340" y="50" width="200" height="66" rx="5"/><text class="dg-t-a" x="440" y="68" text-anchor="middle" style="font-size:14px">Animal part</text><text class="" x="440" y="94" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">name = "Rex"</text><text class="dg-t-c" x="440" y="140" text-anchor="middle" style="font-size:14px">Dog part</text><text class="dg-t-muted" x="440" y="163" text-anchor="middle" style="font-size:13px">no new fields here</text></svg><figcaption>The hollow triangle points from child to parent. d.eat() works because there is a real Animal inside every Dog.</figcaption></figure>

**What is inside a `Dog` object?** A complete `Animal` part (with its `name`), plus whatever `Dog` adds. That is why the `Animal` constructor must run: somebody has to fill in the `Animal` part.

What is **not** inherited: constructors, destructors, and (in C++) friends and the assignment operator. Private members are inherited in the sense that they exist inside the derived object, but the derived class's code cannot access them directly.

**Use inheritance only for a true "is-a" relationship.** A `Dog` is an `Animal`. A `Car` is **not** an `Engine`; it **has** an engine (use composition).

**The sentence test:** say "a ___ is a ___" out loud. "A dog is an animal" sounds right, so inherit. "A car is an engine" sounds wrong, so don't.

## 2. Types of inheritance

| Type | Shape | C++ | Java (classes) |
|---|---|---|---|
| **Single** | B extends A | ✓ | ✓ |
| **Multilevel** | C extends B, B extends A | ✓ | ✓ |
| **Hierarchical** | B and C both extend A | ✓ | ✓ |
| **Multiple** | C extends both A and B | ✓ | ✗ (but a class can **implement** many interfaces) |
| **Hybrid** | A combination, e.g. multiple + hierarchical (the diamond) | ✓ | ✗ with classes |

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,717px)" class="dg" viewBox="0 0 640 205" role="img" aria-labelledby="oop-types-t"><title id="oop-types-t">Shapes of single, multilevel, hierarchical, multiple and hybrid inheritance.</title><defs><marker id="ah-oop-types" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-types-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-types-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line" x1="45" y1="69" x2="45" y2="49" marker-end="url(#ah-oop-types)"/><line class="dg-line" x1="150" y1="69" x2="150" y2="49" marker-end="url(#ah-oop-types)"/><line class="dg-line" x1="150" y1="125" x2="150" y2="105" marker-end="url(#ah-oop-types)"/><line class="dg-line" x1="251.4" y1="71.2" x2="265.6" y2="46.5" marker-end="url(#ah-oop-types)"/><line class="dg-line" x1="298.6" y1="71.2" x2="284.4" y2="46.5" marker-end="url(#ah-oop-types)"/><line class="dg-line" x1="406.6" y1="71.2" x2="392.4" y2="46.5" marker-end="url(#ah-oop-types)"/><line class="dg-line" x1="423.4" y1="71.2" x2="437.6" y2="46.5" marker-end="url(#ah-oop-types)"/><line class="dg-line" x1="536.4" y1="71.2" x2="550.6" y2="46.5" marker-end="url(#ah-oop-types)"/><line class="dg-line" x1="583.6" y1="71.2" x2="569.4" y2="46.5" marker-end="url(#ah-oop-types)"/><line class="dg-line" x1="551.6" y1="127.2" x2="537.4" y2="102.5" marker-end="url(#ah-oop-types)"/><line class="dg-line" x1="568.4" y1="127.2" x2="582.6" y2="102.5" marker-end="url(#ah-oop-types)"/><circle class="dg-cell-c" cx="45" cy="30" r="17"/><text class="dg-t-c" x="45" y="30" text-anchor="middle">A</text><circle class="dg-cell-c" cx="45" cy="86" r="17"/><text class="dg-t-c" x="45" y="86" text-anchor="middle">B</text><text class="dg-t-strong" x="45" y="186" text-anchor="middle" style="font-size:14px">single</text><circle class="dg-cell-c" cx="150" cy="30" r="17"/><text class="dg-t-c" x="150" y="30" text-anchor="middle">A</text><circle class="dg-cell-c" cx="150" cy="86" r="17"/><text class="dg-t-c" x="150" y="86" text-anchor="middle">B</text><circle class="dg-cell-c" cx="150" cy="142" r="17"/><text class="dg-t-c" x="150" y="142" text-anchor="middle">C</text><text class="dg-t-strong" x="150" y="186" text-anchor="middle" style="font-size:14px">multilevel</text><circle class="dg-cell-c" cx="275" cy="30" r="17"/><text class="dg-t-c" x="275" y="30" text-anchor="middle">A</text><circle class="dg-cell-c" cx="243" cy="86" r="17"/><text class="dg-t-c" x="243" y="86" text-anchor="middle">B</text><circle class="dg-cell-c" cx="307" cy="86" r="17"/><text class="dg-t-c" x="307" y="86" text-anchor="middle">C</text><text class="dg-t-strong" x="275" y="186" text-anchor="middle" style="font-size:14px">hierarchical</text><circle class="dg-cell-b" cx="383" cy="30" r="17"/><text class="dg-t-b" x="383" y="30" text-anchor="middle">A</text><circle class="dg-cell-b" cx="447" cy="30" r="17"/><text class="dg-t-b" x="447" y="30" text-anchor="middle">B</text><circle class="dg-cell-b" cx="415" cy="86" r="17"/><text class="dg-t-b" x="415" y="86" text-anchor="middle">C</text><text class="dg-t-strong" x="415" y="186" text-anchor="middle" style="font-size:14px">multiple</text><circle class="dg-cell-b" cx="560" cy="30" r="17"/><text class="dg-t-b" x="560" y="30" text-anchor="middle">A</text><circle class="dg-cell-b" cx="528" cy="86" r="17"/><text class="dg-t-b" x="528" y="86" text-anchor="middle">B</text><circle class="dg-cell-b" cx="592" cy="86" r="17"/><text class="dg-t-b" x="592" y="86" text-anchor="middle">C</text><circle class="dg-cell-b" cx="560" cy="142" r="17"/><text class="dg-t-b" x="560" y="142" text-anchor="middle">D</text><text class="dg-t-strong" x="560" y="186" text-anchor="middle" style="font-size:14px">hybrid</text></svg><ul class="dg-legend"><li><span class="dg-swatch c"></span>C++ and Java</li><li><span class="dg-swatch b"></span>classes in C++ only</li></ul><figcaption>Arrows point from child to parent. As soon as one class has two arrows leaving it, that is multiple inheritance, which Java does not allow for classes.</figcaption></figure>

## 3. Access modes in C++

The access mode in `class D : public B` limits how inherited members appear in `D`:

| Base member | `public` inheritance | `protected` inheritance | `private` inheritance |
|---|---|---|---|
| public | public | protected | private |
| protected | protected | protected | private |
| private | not accessible | not accessible | not accessible |

**Read the table as a ceiling:** the access mode is the most visible an inherited member is allowed to be. Under `protected` inheritance, public members are lowered to protected. Members that are already below the ceiling stay as they are.

**Public** inheritance is the normal one and the only one that models "is-a". Private inheritance means "implemented in terms of" and is rarely used. (Java has only one kind, equivalent to public.)

## 4. Constructor and destructor order

- **Constructors:** base first, then members, then the derived class's body.
- **Destructors:** the reverse: derived first, then base.

```cpp
class A { public: A() { cout << "A "; }  ~A() { cout << "~A "; } };
class B : public A { public: B() { cout << "B "; }  ~B() { cout << "~B "; } };
class C : public B { public: C() { cout << "C "; }  ~C() { cout << "~C "; } };

int main() { C obj; }
// prints: A B C ~C ~B ~A
```

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,694px)" class="dg" viewBox="0 0 620 150" role="img" aria-labelledby="oop-order-t"><title id="oop-order-t">C obj prints A B C when built and ~C ~B ~A when destroyed.</title><defs><marker id="ah-oop-order" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-order-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-order-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line-a" x1="84" y1="65" x2="110" y2="65" marker-end="url(#ah-oop-order-a)"/><line class="dg-line-a" x1="176" y1="65" x2="202" y2="65" marker-end="url(#ah-oop-order-a)"/><line class="dg-line-b" x1="410" y1="65" x2="436" y2="65" marker-end="url(#ah-oop-order-b)"/><line class="dg-line-b" x1="502" y1="65" x2="528" y2="65" marker-end="url(#ah-oop-order-b)"/><line class="dg-line" x1="268" y1="65" x2="344" y2="65" marker-end="url(#ah-oop-order)" stroke-dasharray="5 4"/><rect class="dg-cell-a" x="20" y="45" width="64" height="40" rx="5"/><text class="dg-t-a" x="52" y="65" text-anchor="middle">A</text><rect class="dg-cell-a" x="112" y="45" width="64" height="40" rx="5"/><text class="dg-t-a" x="144" y="65" text-anchor="middle">B</text><rect class="dg-cell-a" x="204" y="45" width="64" height="40" rx="5"/><text class="dg-t-a" x="236" y="65" text-anchor="middle">C</text><rect class="dg-cell-b" x="346" y="45" width="64" height="40" rx="5"/><text class="dg-t-b" x="378" y="65" text-anchor="middle">~C</text><rect class="dg-cell-b" x="438" y="45" width="64" height="40" rx="5"/><text class="dg-t-b" x="470" y="65" text-anchor="middle">~B</text><rect class="dg-cell-b" x="530" y="45" width="64" height="40" rx="5"/><text class="dg-t-b" x="562" y="65" text-anchor="middle">~A</text><text class="dg-t-muted" x="306" y="50" text-anchor="middle" style="font-size:12px">obj is used</text><text class="dg-t-a" x="144" y="22" text-anchor="middle" style="font-size:14px">building: base first</text><text class="dg-t-b" x="470" y="22" text-anchor="middle" style="font-size:14px">destroying: base last</text><text class="dg-t-muted" x="310" y="118" text-anchor="middle" style="font-size:13px">the second half is the first half in a mirror</text></svg><figcaption>Like a house: foundation, walls, roof. To take it down you start with the roof.</figcaption></figure>

**Why this order?** `B`'s constructor may use things from its `A` part, so `A` must be ready first. On the way out, `B`'s destructor may still need its `A` part, so `A` goes last.

**Exam trap (C++):** members are built in the order they are **declared in the class**, not the order you write them in the initialiser list.

If the base class has no default constructor, the derived constructor **must** call a base constructor explicitly (`: Animal(n)` in C++, `super(n)` in Java).

## 5. Method overriding

A derived class can **override** a base method by providing its own version with the **same signature**.

```java
class Animal {
    void sound() {
        System.out.println("...");
    }
}

class Cat extends Animal {

    // Replaces Animal's version
    @Override
    void sound() {
        System.out.println("Meow");
    }

    void both() {
        super.sound();    // the parent's version: prints ...
        sound();          // this class's version: prints Meow
    }
}
```

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,717px)" class="dg" viewBox="0 0 640 215" role="img" aria-labelledby="oop-lookup-t"><title id="oop-lookup-t">cat.sound() is found in Cat; cat.eat() is not, so the search moves up to Animal.</title><defs><marker id="ah-oop-lookup" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-lookup-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-lookup-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><path class="dg-line" d="M385,140 V121.5 H385"/><path class="dg-line" d="M385,103 V121.5"/><line class="dg-line-a" x1="140" y1="193" x2="288" y2="185" marker-end="url(#ah-oop-lookup-a)"/><path class="dg-line-b" d="M140,129 H200 V154 H288" marker-end="url(#ah-oop-lookup-b)"/><path class="dg-line-b" d="M480,160 H520 V53 H482" marker-end="url(#ah-oop-lookup-b)"/><rect class="dg-cell" x="290" y="8" width="190" height="82" rx="4"/><rect class="dg-cell-a" x="290" y="8" width="190" height="30" rx="4"/><text class="dg-t-a" x="385" y="23" text-anchor="middle" style="font-size:14px">Animal</text><text class="" x="300" y="53.5" text-anchor="start" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:12.5px">eat()</text><text class="" x="300" y="74.5" text-anchor="start" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:12.5px">sound()</text><rect class="dg-cell" x="290" y="140" width="190" height="61" rx="4"/><rect class="dg-cell-c" x="290" y="140" width="190" height="30" rx="4"/><text class="dg-t-c" x="385" y="155" text-anchor="middle" style="font-size:14px">Cat</text><text class="" x="300" y="185.5" text-anchor="start" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:12.5px">sound()</text><path class="dg-cell" d="M385,90 l-8,13 h16 Z"/><rect class="dg-cell-b" x="10" y="112" width="130" height="34" rx="5"/><text class="dg-t-b" x="75" y="129" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">cat.eat()</text><rect class="dg-cell-c" x="10" y="176" width="130" height="34" rx="5"/><text class="dg-t-c" x="75" y="193" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">cat.sound()</text><text class="dg-t-a" x="212" y="176" text-anchor="middle" style="font-size:13px">found here</text><text class="dg-t-b" x="530" y="98" style="font-size:13px">not in Cat,</text><text class="dg-t-b" x="530" y="116" style="font-size:13px">so go up</text></svg><figcaption>The search starts at the object&#x27;s own class and climbs until it finds the method. Overriding works because the child&#x27;s version is met first.</figcaption></figure>

**Trace:** `new Cat().both()` prints `...` and then `Meow`. `super.sound()` goes straight to the parent's version; plain `sound()` uses the object's own.

- In Java, `@Override` asks the compiler to check that you really are overriding.
- In C++, the base method must be **`virtual`** for overriding to work through base pointers (see [Polymorphism](/object-oriented-programming/polymorphism/)); C++11's `override` keyword checks it.
- `final` (Java and C++11) stops a method being overridden, or a class being extended.

| | Overloading | Overriding |
|---|---|---|
| Where | Same class (or scope) | Base and derived classes |
| Signature | **Different** parameters | **Same** signature |
| Resolved | At compile time | At run time (virtual / dynamic dispatch) |
| Purpose | Same operation on different argument types | Specialise inherited behaviour |

**Hiding, a C++ surprise:** if the base has `f(double)` and the derived class declares `f(int)`, the derived one **hides** the base one instead of overloading it. Calling `f(2.9)` on a derived object runs `f(int)` with 2. Writing `using Base::f;` in the derived class brings the base version back.

## 6. The diamond problem

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,717px)" class="dg" viewBox="0 0 640 265" role="img" aria-labelledby="oop-diamond-t"><title id="oop-diamond-t">The diamond: without virtual inheritance a D object holds two A parts, with it only one.</title><defs><marker id="ah-oop-diamond" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-diamond-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-diamond-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line" x1="60.6" y1="95" x2="83.3" y2="58.7" marker-end="url(#ah-oop-diamond)"/><line class="dg-line" x1="129.4" y1="95" x2="106.7" y2="58.7" marker-end="url(#ah-oop-diamond)"/><line class="dg-line" x1="84.4" y1="167" x2="61.7" y2="130.7" marker-end="url(#ah-oop-diamond)"/><line class="dg-line" x1="105.6" y1="167" x2="128.3" y2="130.7" marker-end="url(#ah-oop-diamond)"/><circle class="dg-cell-b" cx="95" cy="40" r="20"/><text class="dg-t-b" x="95" y="40" text-anchor="middle">A</text><circle class="dg-cell" cx="50" cy="112" r="20"/><text x="50" y="112" text-anchor="middle">B</text><circle class="dg-cell" cx="140" cy="112" r="20"/><text x="140" y="112" text-anchor="middle">C</text><circle class="dg-cell" cx="95" cy="184" r="20"/><text x="95" y="184" text-anchor="middle">D</text><text class="dg-t-strong" x="310" y="14" text-anchor="middle" style="font-size:14px">ordinary inheritance</text><rect class="dg-cell-b" x="230" y="34" width="160" height="34" rx="3"/><text class="dg-t-b" x="310" y="51" text-anchor="middle" style="font-size:14px">A (from B)</text><rect class="dg-cell" x="230" y="70" width="160" height="34" rx="3"/><text x="310" y="87" text-anchor="middle" style="font-size:14px">B</text><rect class="dg-cell-b" x="230" y="106" width="160" height="34" rx="3"/><text class="dg-t-b" x="310" y="123" text-anchor="middle" style="font-size:14px">A (from C)</text><rect class="dg-cell" x="230" y="142" width="160" height="34" rx="3"/><text x="310" y="159" text-anchor="middle" style="font-size:14px">C</text><rect class="dg-cell-a" x="230" y="178" width="160" height="34" rx="3"/><text class="dg-t-a" x="310" y="195" text-anchor="middle" style="font-size:14px">D</text><text class="dg-t-b" x="310" y="238" text-anchor="middle" style="font-size:14px">two A parts: which one?</text><text class="dg-t-strong" x="535" y="14" text-anchor="middle" style="font-size:14px">virtual inheritance</text><rect class="dg-cell" x="455" y="34" width="160" height="34" rx="3"/><text x="535" y="51" text-anchor="middle" style="font-size:14px">B</text><rect class="dg-cell" x="455" y="70" width="160" height="34" rx="3"/><text x="535" y="87" text-anchor="middle" style="font-size:14px">C</text><rect class="dg-cell-a" x="455" y="106" width="160" height="34" rx="3"/><text class="dg-t-a" x="535" y="123" text-anchor="middle" style="font-size:14px">D</text><rect class="dg-cell-c" x="455" y="142" width="160" height="34" rx="3"/><text class="dg-t-c" x="535" y="159" text-anchor="middle" style="font-size:14px">A (shared)</text><text class="dg-t-c" x="535" y="238" text-anchor="middle" style="font-size:14px">one A part: no question</text><text class="dg-t-muted" x="95" y="238" text-anchor="middle" style="font-size:13px">the class diagram</text></svg><figcaption>Left: the shape that gives the problem its name. Middle and right: what is inside one D object, drawn as a simplified memory layout.</figcaption></figure>

`B` and `C` both inherit from `A`, and `D` inherits from both. Without care, a `D` object contains **two** copies of `A`'s members, and a call to an `A` method from `D` is **ambiguous**.

**What ambiguous means here:** if `A` has a member `v`, then `d.v` does not compile, because the compiler cannot tell which copy you want. You would have to write `d.B::v` or `d.C::v`, and the two can hold different values.

**C++ solution: virtual inheritance.** Declaring `class B : virtual public A` and `class C : virtual public A` makes `D` share a **single** `A` sub-object. The most-derived class (`D`) is then responsible for constructing `A`.

**Java's approach:** no multiple inheritance of **classes**, so the problem cannot arise with state. A class may implement several **interfaces**; if two interfaces provide default methods with the same signature, the class must override the method and choose (for example, `B.super.greet()`).

## 7. Composition vs inheritance

"**Favour composition over inheritance**" (a classic design guideline): build classes by **containing** objects of other classes rather than inheriting from them.

| | Inheritance (is-a) | Composition (has-a) |
|---|---|---|
| Coupling | Tight: the subclass depends on the parent's internals | Loose: depends only on the part's public interface |
| Changes at run time | Fixed at compile time | Parts can be swapped |
| Risk | Fragile base class: parent changes break children | Fewer surprises |
| Use when | A genuine is-a relationship, and you need polymorphism | Reusing behaviour, or the relationship is has-a |

```java
class Car {

    // A Car HAS an Engine: it is stored as a field, not inherited
    private final Engine engine;

    // The engine is handed in from outside
    Car(Engine engine) {
        this.engine = engine;
    }

    void start() {
        engine.ignite();    // delegate: let the part do the work
    }
}
```

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,694px)" class="dg" viewBox="0 0 620 200" role="img" aria-labelledby="oop-compose-t"><title id="oop-compose-t">A Car has an Engine interface, which a PetrolEngine or an ElectricEngine can fill.</title><defs><marker id="ah-oop-compose" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-compose-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-compose-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line" x1="164" y1="52" x2="330" y2="52"/><path class="dg-line" d="M315,152 V130 H425" stroke-dasharray="5 4"/><path class="dg-line" d="M425,110 V130" stroke-dasharray="5 4"/><path class="dg-line" d="M525,152 V130 H425" stroke-dasharray="5 4"/><path class="dg-line" d="M425,110 V130" stroke-dasharray="5 4"/><rect class="dg-cell-a" x="20" y="30" width="120" height="44" rx="5"/><text class="dg-t-a" x="80" y="52" text-anchor="middle">Car</text><rect class="dg-cell" x="330" y="22" width="190" height="75" rx="4"/><rect class="dg-cell" x="330" y="22" width="190" height="44" rx="4"/><text class="dg-t-muted" x="425" y="35" text-anchor="middle" style="font-size:11.5px">«interface»</text><text class="dg-t-strong" x="425" y="51" text-anchor="middle" style="font-size:14px">Engine</text><text class="" x="340" y="81.5" text-anchor="start" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:12.5px">ignite()</text><path class="dg-head" d="M140,52 l12,-7 l12,7 l-12,7 Z"/><text class="dg-t-muted" x="245" y="38" text-anchor="middle" style="font-size:13px">has an</text><rect class="dg-cell-c" x="240" y="152" width="150" height="40" rx="5"/><text class="dg-t-c" x="315" y="172" text-anchor="middle" style="font-size:14px">PetrolEngine</text><path class="dg-cell" d="M425,97 l-8,13 h16 Z"/><rect class="dg-cell-c" x="450" y="152" width="150" height="40" rx="5"/><text class="dg-t-c" x="525" y="172" text-anchor="middle" style="font-size:14px">ElectricEngine</text><path class="dg-cell" d="M425,97 l-8,13 h16 Z"/></svg><figcaption>The car only knows that it has something with ignite(). Either engine fits, and Car does not change.</figcaption></figure>

**Why this is flexible:** if `Engine` is an interface, `new Car(new PetrolEngine())` and `new Car(new ElectricEngine())` both use the same `Car` class. With inheritance you would need a `PetrolCar`, an `ElectricCar`, and one more class for every new combination.

## Summary

- A derived class inherits its base's members and can add or override them; use it only for is-a relationships.
- Java supports single, multilevel and hierarchical class inheritance; multiple inheritance only through interfaces. C++ supports all kinds.
- C++ public inheritance keeps public and protected members as they are; private base members are never accessible.
- Constructors run base to derived; destructors run derived to base.
- Overriding = same signature in a subclass, resolved at run time; overloading = different parameters, resolved at compile time.
- The diamond problem is solved by virtual inheritance in C++ and avoided in Java; prefer composition when the relationship is has-a.

## Check yourself

<details>
<summary>Why doesn't Java support multiple inheritance of classes?</summary>

To avoid the diamond problem and its ambiguities (two copies of shared state, conflicting method implementations). Java gets most of the benefit through implementing multiple interfaces.
</details>

<details>
<summary>class A { A() { print("A"); } } class B extends A { B() { print("B"); } } — what does new B() print?</summary>

`AB`. The base-class constructor always runs first (Java inserts an implicit `super()` call).
</details>

<details>
<summary>Is a Square a good subclass of Rectangle?</summary>

Usually not. A rectangle's width and height can be set independently, but a square's cannot, so code that works with rectangles can break when given a square. This violates the Liskov substitution principle; composition or a common `Shape` base works better.
</details>
