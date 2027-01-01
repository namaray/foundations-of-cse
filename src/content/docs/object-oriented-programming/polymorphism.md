---
title: Polymorphism
description: Compile-time polymorphism (function and operator overloading) and run-time polymorphism (virtual functions, dynamic binding, vtables), upcasting and downcasting, virtual destructors, and how Java handles dynamic dispatch.
sidebar:
  label: "5. Polymorphism"
  order: 5
lesson:
  module: Core ideas
  prerequisites:
    - label: Inheritance
      link: /object-oriented-programming/inheritance/
  outcomes:
    - Distinguish compile-time and run-time polymorphism with examples
    - Overload functions and operators in C++
    - Explain how virtual functions and vtables give dynamic binding
    - Explain why base classes need virtual destructors
  keyIdea: >-
    Polymorphism lets one interface work with many types. **Compile-time** polymorphism (overloading) picks a function from the argument types. **Run-time** polymorphism (overriding virtual functions) picks the method from the object's **actual** type, even through a base-class pointer or reference, so new types can be added without changing existing code.
---

## 1. Two kinds

| | Compile-time (static) | Run-time (dynamic) |
|---|---|---|
| Mechanism | Function overloading, operator overloading, templates | Overriding **virtual** functions |
| Decided | By the compiler, from the declared types | At run time, from the object's actual type |
| Also called | Early binding | Late binding, dynamic dispatch |
| Speed | No overhead | A small indirection (vtable lookup) |

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,717px)" class="dg" viewBox="0 0 640 205" role="img" aria-labelledby="oop-kinds-t"><title id="oop-kinds-t">Polymorphism splits into compile-time and run-time kinds.</title><defs><marker id="ah-oop-kinds" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-kinds-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-kinds-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line" x1="300" y1="46" x2="212" y2="80" marker-end="url(#ah-oop-kinds)"/><line class="dg-line" x1="340" y1="46" x2="528" y2="80" marker-end="url(#ah-oop-kinds)"/><line class="dg-line-a" x1="210" y1="122" x2="75" y2="158" marker-end="url(#ah-oop-kinds-a)"/><line class="dg-line-a" x1="210" y1="122" x2="227.5" y2="158" marker-end="url(#ah-oop-kinds-a)"/><line class="dg-line-a" x1="210" y1="122" x2="355" y2="158" marker-end="url(#ah-oop-kinds-a)"/><line class="dg-line-b" x1="530" y1="122" x2="530" y2="158" marker-end="url(#ah-oop-kinds-b)"/><rect class="dg-cell" x="250" y="8" width="140" height="38" rx="5"/><text x="320" y="27" text-anchor="middle" style="font-size:14px">Polymorphism</text><rect class="dg-cell-a" x="120" y="82" width="180" height="40" rx="5"/><text class="dg-t-a" x="210" y="102" text-anchor="middle">compile time</text><rect class="dg-cell-b" x="440" y="82" width="180" height="40" rx="5"/><text class="dg-t-b" x="530" y="102" text-anchor="middle">run time</text><rect class="dg-cell-a" x="5" y="160" width="140" height="36" rx="5"/><text class="dg-t-a" x="75" y="178" text-anchor="middle" style="font-size:13px">function overloading</text><rect class="dg-cell-a" x="155" y="160" width="145" height="36" rx="5"/><text class="dg-t-a" x="227.5" y="178" text-anchor="middle" style="font-size:13px">operator overloading</text><rect class="dg-cell-a" x="310" y="160" width="90" height="36" rx="5"/><text class="dg-t-a" x="355" y="178" text-anchor="middle" style="font-size:13px">templates</text><rect class="dg-cell-b" x="440" y="160" width="180" height="36" rx="5"/><text class="dg-t-b" x="530" y="178" text-anchor="middle" style="font-size:13px">overriding virtual functions</text></svg><figcaption>The dividing question is who decides: the compiler, before the program runs, or the object itself, while it runs.</figcaption></figure>

**An everyday picture:** the "play" button. On a music app it plays a song, on a video app it plays a film. You press the same button, and the thing you press it on decides what happens.

## 2. Function overloading

Several functions with the **same name** but **different parameter lists** (number, types or order):

```cpp
int    area(int side)               { return side * side; }
double area(double r)               { return 3.14159 * r * r; }
int    area(int length, int width)  { return length * width; }

area(4);        // square: 16
area(2.0);      // circle: 12.566
area(3, 5);     // rectangle: 15
```

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,672px)" class="dg" viewBox="0 0 600 165" role="img" aria-labelledby="oop-overload-t"><title id="oop-overload-t">Each call is matched to the area function with the same number and type of arguments.</title><defs><marker id="ah-oop-overload" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-overload-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-overload-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line-a" x1="125" y1="27" x2="278" y2="27" marker-end="url(#ah-oop-overload-a)"/><line class="dg-line" x1="440" y1="27" x2="498" y2="27" marker-end="url(#ah-oop-overload)"/><line class="dg-line-a" x1="125" y1="81" x2="278" y2="81" marker-end="url(#ah-oop-overload-a)"/><line class="dg-line" x1="440" y1="81" x2="498" y2="81" marker-end="url(#ah-oop-overload)"/><line class="dg-line-a" x1="125" y1="135" x2="278" y2="135" marker-end="url(#ah-oop-overload-a)"/><line class="dg-line" x1="440" y1="135" x2="498" y2="135" marker-end="url(#ah-oop-overload)"/><rect class="dg-cell" x="5" y="8" width="120" height="38" rx="5"/><text class="" x="65" y="27" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">area(4)</text><text class="dg-t-a" x="200" y="16" text-anchor="middle" style="font-size:13px">one int</text><rect class="dg-cell-a" x="280" y="8" width="160" height="38" rx="5"/><text class="dg-t-a" x="360" y="27" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">area(int)</text><rect class="dg-cell-c" x="500" y="8" width="90" height="38" rx="5"/><text class="dg-t-c" x="545" y="27" text-anchor="middle" style="font-size:14px">16</text><rect class="dg-cell" x="5" y="62" width="120" height="38" rx="5"/><text class="" x="65" y="81" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">area(2.0)</text><text class="dg-t-a" x="200" y="70" text-anchor="middle" style="font-size:13px">one double</text><rect class="dg-cell-a" x="280" y="62" width="160" height="38" rx="5"/><text class="dg-t-a" x="360" y="81" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">area(double)</text><rect class="dg-cell-c" x="500" y="62" width="90" height="38" rx="5"/><text class="dg-t-c" x="545" y="81" text-anchor="middle" style="font-size:14px">12.566</text><rect class="dg-cell" x="5" y="116" width="120" height="38" rx="5"/><text class="" x="65" y="135" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">area(3, 5)</text><text class="dg-t-a" x="200" y="124" text-anchor="middle" style="font-size:13px">two ints</text><rect class="dg-cell-a" x="280" y="116" width="160" height="38" rx="5"/><text class="dg-t-a" x="360" y="135" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">area(int, int)</text><rect class="dg-cell-c" x="500" y="116" width="90" height="38" rx="5"/><text class="dg-t-c" x="545" y="135" text-anchor="middle" style="font-size:14px">15</text></svg><figcaption>The compiler reads only the arguments. All three matches are fixed before the program starts.</figcaption></figure>

**How the compiler chooses:** it looks for an exact match first, then a **promotion** (such as `char` to `int`), then an ordinary **conversion**.

- `area('a')` runs the `int` version: `'a'` is promoted to 97, giving 9409.
- `area(3L)` does not compile: turning a `long` into an `int` or into a `double` is equally good, so the call is **ambiguous**.

The **return type alone cannot distinguish** overloads: `int f(int)` and `double f(int)` conflict. Default arguments can also create ambiguous calls.

## 3. Operator overloading (C++)

Give operators meaning for your own types:

```cpp
class Complex {
    double re, im;
public:
    Complex(double r = 0, double i = 0) : re(r), im(i) {}

    Complex operator+(const Complex &o) const {          // member operator
        return Complex(re + o.re, im + o.im);
    }

    friend ostream &operator<<(ostream &out, const Complex &c) {   // friend for output
        return out << c.re << " + " << c.im << "i";
    }
};

Complex a(1, 2), b(3, 4);
cout << a + b;        // 4 + 6i
```

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,627px)" class="dg" viewBox="0 0 560 150" role="img" aria-labelledby="oop-operator-t"><title id="oop-operator-t">a + b calls operator+ on a with b as the argument and returns a new Complex.</title><defs><marker id="ah-oop-operator" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-operator-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-operator-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line" x1="318" y1="55" x2="426" y2="55" marker-end="url(#ah-oop-operator)"/><text class="dg-t-strong" x="65" y="18" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:14px">a</text><rect class="dg-cell-a" x="10" y="36" width="55" height="38" rx="4"/><text class="dg-t-a" x="37.5" y="55" text-anchor="middle">1</text><rect class="dg-cell-a" x="65" y="36" width="55" height="38" rx="4"/><text class="dg-t-a" x="92.5" y="55" text-anchor="middle">2</text><text class="dg-t-muted" x="37" y="90" text-anchor="middle" style="font-size:12.5px">re</text><text class="dg-t-muted" x="92" y="90" text-anchor="middle" style="font-size:12.5px">im</text><text class="dg-t-a" x="65" y="118" text-anchor="middle" style="font-size:13px">the object (this)</text><text class="dg-t-strong" x="255" y="18" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:14px">b</text><rect class="dg-cell" x="200" y="36" width="55" height="38" rx="4"/><text x="227.5" y="55" text-anchor="middle">3</text><rect class="dg-cell" x="255" y="36" width="55" height="38" rx="4"/><text x="282.5" y="55" text-anchor="middle">4</text><text class="dg-t-muted" x="227" y="90" text-anchor="middle" style="font-size:12.5px">re</text><text class="dg-t-muted" x="282" y="90" text-anchor="middle" style="font-size:12.5px">im</text><text class="dg-t-muted" x="255" y="118" text-anchor="middle" style="font-size:13px">the argument (o)</text><text class="dg-t-strong" x="485" y="18" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:14px">a + b</text><rect class="dg-cell-c" x="430" y="36" width="55" height="38" rx="4"/><text class="dg-t-c" x="457.5" y="55" text-anchor="middle">4</text><rect class="dg-cell-c" x="485" y="36" width="55" height="38" rx="4"/><text class="dg-t-c" x="512.5" y="55" text-anchor="middle">6</text><text class="dg-t-muted" x="457" y="90" text-anchor="middle" style="font-size:12.5px">re</text><text class="dg-t-muted" x="512" y="90" text-anchor="middle" style="font-size:12.5px">im</text><text class="dg-t-c" x="485" y="118" text-anchor="middle" style="font-size:13px">a new object</text><text class="dg-t-strong" x="160" y="55" text-anchor="middle" style="font-size:22px">+</text><text class="dg-t-muted" x="370" y="42" text-anchor="middle" style="font-size:12px">re + re, im + im</text></svg><figcaption>Adding 1 + 2i and 3 + 4i. The operator is an ordinary function with a short way to call it.</figcaption></figure>

**What the compiler really sees:** `a + b` becomes `a.operator+(b)`. The left operand is the object the function is called on, and the right one is the argument. `cout << a` becomes `operator<<(cout, a)`.

- Operators that **cannot** be overloaded: `::`, `.`, `.*`, `?:` and `sizeof`.
- You cannot invent new operators or change precedence or the number of operands.
- `<<` and `>>` for streams are written as non-member (often friend) functions, because the left operand is the stream, not your object.

Java does **not** allow user-defined operator overloading (only the built-in `+` for strings).

## 4. Run-time polymorphism

A **base-class pointer or reference** can refer to a **derived-class object** (**upcasting**, always safe). Calling a **virtual** function through it runs the **derived** class's version.

```cpp
class Shape {
public:
    virtual double area() const { return 0; }    // virtual: decided at run time
    virtual ~Shape() {}                          // virtual destructor (see below)
};

class Circle : public Shape {
    double r;
public:
    Circle(double r) : r(r) {}
    double area() const override { return 3.14159 * r * r; }
};

class Square : public Shape {
    double s;
public:
    Square(double s) : s(s) {}
    double area() const override { return s * s; }
};

Shape *shapes[] = { new Circle(1), new Square(2) };
for (Shape *s : shapes)
    cout << s->area() << "\n";      // 3.14159, then 4: each object's own version
```

**Without `virtual`**, `s->area()` would call `Shape::area()` for both, because the compiler would choose by the **pointer's** type (static binding).

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,717px)" class="dg" viewBox="0 0 640 190" role="img" aria-labelledby="oop-dispatch-t"><title id="oop-dispatch-t">With virtual each shape runs its own area; without it both run Shape::area.</title><defs><marker id="ah-oop-dispatch" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-dispatch-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-dispatch-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line-a" x1="80" y1="60" x2="118" y2="60" marker-end="url(#ah-oop-dispatch-a)"/><line class="dg-line-a" x1="80" y1="138" x2="118" y2="138" marker-end="url(#ah-oop-dispatch-a)"/><text class="dg-t-muted" x="45" y="14" text-anchor="middle" style="font-size:13px">pointer</text><text class="dg-t-muted" x="185" y="14" text-anchor="middle" style="font-size:13px">object</text><text class="dg-t-strong" x="370" y="14" text-anchor="middle" style="font-size:14px">with virtual</text><text class="dg-t-strong" x="550" y="14" text-anchor="middle" style="font-size:14px">without virtual</text><rect class="dg-cell-a" x="10" y="38" width="70" height="44" rx="5"/><text class="dg-t-a" x="45" y="60" text-anchor="middle" style="font-size:13px">Shape *</text><rect class="dg-cell-c" x="120" y="38" width="130" height="44" rx="5"/><text class="dg-t-c" x="185" y="60" text-anchor="middle" style="font-size:14px">Circle, r = 1</text><rect class="dg-cell-c" x="290" y="38" width="160" height="44" rx="5"/><text class="dg-t-c" x="370" y="53" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:12.5px">Circle::area</text><text class="dg-t-c" x="370" y="70" text-anchor="middle" style="font-size:13px">3.14159</text><rect class="dg-cell-b" x="470" y="38" width="160" height="44" rx="5"/><text class="dg-t-b" x="550" y="53" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:12.5px">Shape::area</text><text class="dg-t-b" x="550" y="70" text-anchor="middle" style="font-size:13px">0</text><rect class="dg-cell-a" x="10" y="116" width="70" height="44" rx="5"/><text class="dg-t-a" x="45" y="138" text-anchor="middle" style="font-size:13px">Shape *</text><rect class="dg-cell-c" x="120" y="116" width="130" height="44" rx="5"/><text class="dg-t-c" x="185" y="138" text-anchor="middle" style="font-size:14px">Square, s = 2</text><rect class="dg-cell-c" x="290" y="116" width="160" height="44" rx="5"/><text class="dg-t-c" x="370" y="131" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:12.5px">Square::area</text><text class="dg-t-c" x="370" y="148" text-anchor="middle" style="font-size:13px">4</text><rect class="dg-cell-b" x="470" y="116" width="160" height="44" rx="5"/><text class="dg-t-b" x="550" y="131" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:12.5px">Shape::area</text><text class="dg-t-b" x="550" y="148" text-anchor="middle" style="font-size:13px">0</text></svg><figcaption>The same line s-&gt;area() in the loop, for both shapes. With virtual the object (teal) decides; without it the pointer (blue) decides.</figcaption></figure>

**How to answer "what does this print?"** Two questions settle it:

1. Is the function `virtual`? If **no**, look at the type of the **pointer**.
2. If **yes**, look at the type of the **object** it points to.

Polymorphism through **objects held by value** does not work: assigning a `Circle` to a `Shape` variable **slices** off the Circle part, leaving a plain `Shape`. Use pointers or references.

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,672px)" class="dg" viewBox="0 0 600 165" role="img" aria-labelledby="oop-slice-t"><title id="oop-slice-t">Copying a Circle into a Shape variable keeps only the Shape part.</title><defs><marker id="ah-oop-slice" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-slice-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-slice-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line" x1="205" y1="78" x2="398" y2="78" marker-end="url(#ah-oop-slice)"/><text class="dg-t-strong" x="110" y="14" text-anchor="middle" style="font-size:14px">a Circle object</text><rect class="dg-cell-a" x="20" y="32" width="180" height="42" rx="5"/><text class="dg-t-a" x="110" y="53" text-anchor="middle">Shape part</text><rect class="dg-cell-c" x="20" y="74" width="180" height="42" rx="5"/><text class="dg-t-c" x="110" y="95" text-anchor="middle">r = 1</text><text class="dg-t-strong" x="300" y="60" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">Shape s = circle;</text><text class="dg-t-strong" x="490" y="14" text-anchor="middle" style="font-size:14px">the variable s</text><rect class="dg-cell-a" x="400" y="32" width="180" height="42" rx="5"/><text class="dg-t-a" x="490" y="53" text-anchor="middle">Shape part</text><rect class="dg-cell-dim" x="400" y="74" width="180" height="42" rx="5"/><text x="490" y="95" text-anchor="middle" style="font-size:14px">r is cut off</text><text class="dg-t-b" x="300" y="146" text-anchor="middle" style="font-size:14px">s.area() gives 0, because s is only a Shape</text></svg><figcaption>A Shape variable has room for a Shape and nothing more. A pointer or reference has no such problem, because nothing is copied.</figcaption></figure>

### How it works: vtables

Each class with virtual functions has a **virtual table (vtable)**: an array of pointers to that class's versions of the virtual functions. Each object carries a hidden **vptr** pointing to its class's vtable. A virtual call follows the object's vptr to the vtable and jumps to the right function. Cost: one extra pointer per object and one indirection per call.

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,717px)" class="dg" viewBox="0 0 640 215" role="img" aria-labelledby="oop-vtable-t"><title id="oop-vtable-t">A virtual call follows the pointer to the object, its vptr to the class vtable, and the entry to the function.</title><defs><marker id="ah-oop-vtable" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-vtable-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-vtable-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line-a" x1="36" y1="72" x2="118" y2="72" marker-end="url(#ah-oop-vtable-a)"/><path class="dg-line-b" d="M153,54 V38 H300 V72 H313" marker-end="url(#ah-oop-vtable-b)"/><path class="dg-line-b" d="M153,146 V124 H300 V90 H313" marker-end="url(#ah-oop-vtable-b)"/><line class="dg-line" x1="435" y1="72" x2="488" y2="72" marker-end="url(#ah-oop-vtable)"/><line class="dg-line" x1="435" y1="110" x2="488" y2="117" marker-end="url(#ah-oop-vtable)"/><text class="dg-t-muted" x="36" y="14" text-anchor="middle" style="font-size:13px">pointer</text><text class="dg-t-muted" x="190" y="14" text-anchor="middle" style="font-size:13px">objects</text><text class="dg-t-muted" x="375" y="14" text-anchor="middle" style="font-size:13px">vtable of Circle</text><text class="dg-t-muted" x="560" y="14" text-anchor="middle" style="font-size:13px">code</text><text class="dg-t-strong" x="36" y="40" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">s</text><rect class="dg-cell-a" x="10" y="54" width="52" height="36" rx="3"/><circle class="dg-head-a" cx="36" cy="72" r="4.5"/><rect class="dg-cell-b" x="120" y="54" width="66" height="36" rx="2"/><text class="dg-t-b" x="153" y="72" text-anchor="middle" style="font-size:14px">vptr</text><rect class="dg-cell-c" x="186" y="54" width="74" height="36" rx="2"/><text class="dg-t-c" x="223" y="72" text-anchor="middle" style="font-size:14px">r = 1</text><rect class="dg-cell-b" x="120" y="146" width="66" height="36" rx="2"/><text class="dg-t-b" x="153" y="164" text-anchor="middle" style="font-size:14px">vptr</text><rect class="dg-cell" x="186" y="146" width="74" height="36" rx="2"/><text x="223" y="164" text-anchor="middle" style="font-size:14px">r = 5</text><text class="dg-t-a" x="90" y="58" text-anchor="middle">1</text><text class="dg-t-b" x="286" y="54" text-anchor="middle">2</text><rect class="dg-cell-b" x="315" y="54" width="120" height="36" rx="2"/><text class="dg-t-b" x="375" y="72" text-anchor="middle" style="font-size:14px">area</text><rect class="dg-cell-b" x="315" y="90" width="120" height="36" rx="2"/><text class="dg-t-b" x="375" y="108" text-anchor="middle" style="font-size:14px">destructor</text><rect class="dg-cell-c" x="490" y="54" width="142" height="36" rx="5"/><text class="dg-t-c" x="561" y="72" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:12.5px">Circle::area</text><rect class="dg-cell-c" x="490" y="100" width="142" height="36" rx="5"/><text class="dg-t-c" x="561" y="118" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:12.5px">Circle::~Circle</text><text class="dg-t-strong" x="462" y="58" text-anchor="middle">3</text><text class="dg-t-muted" x="190" y="200" text-anchor="middle" style="font-size:13px">another Circle: same vtable</text></svg><figcaption>Every object has its own vptr, but there is only one vtable per class. A Square would have a vptr leading to a different table.</figcaption></figure>

**Following one call**, `s->area()`: (1) go to the object, (2) follow its vptr to the vtable of its class, (3) jump to the function stored in the `area` slot. The code is the same for every shape. Only the vptr differs.

## 5. Virtual destructors

```cpp
Shape *s = new Circle(1);
delete s;
```

If `Shape`'s destructor is **not virtual**, `delete s` calls only `~Shape()`, so `Circle`'s destructor never runs and any resources it owns leak (formally, the behaviour is undefined). **Rule:** any class meant to be used polymorphically must have a **virtual destructor**.

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,694px)" class="dg" viewBox="0 0 620 175" role="img" aria-labelledby="oop-vdtor-t"><title id="oop-vdtor-t">delete s destroys only the Shape part without a virtual destructor, and both parts with one.</title><defs><marker id="ah-oop-vdtor" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-vdtor-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-vdtor-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line" x1="190" y1="107" x2="142" y2="107" marker-end="url(#ah-oop-vdtor)"/><line class="dg-line" x1="505" y1="55" x2="457" y2="55" marker-end="url(#ah-oop-vdtor)"/><line class="dg-line" x1="505" y1="107" x2="457" y2="107" marker-end="url(#ah-oop-vdtor)"/><text class="dg-t-strong" x="152" y="14" text-anchor="middle" style="font-size:14px">destructor not virtual</text><rect class="dg-cell-b" x="10" y="34" width="130" height="42" rx="5"/><text class="dg-t-b" x="75" y="55" text-anchor="middle" style="font-size:14px">Circle part</text><text class="dg-t-b" x="155" y="55" style="font-size:14px">forgotten</text><rect class="dg-cell-c" x="10" y="86" width="130" height="42" rx="5"/><text class="dg-t-c" x="75" y="107" text-anchor="middle" style="font-size:14px">Shape part</text><text class="dg-t-strong" x="200" y="107" text-anchor="start" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">~Shape()</text><text class="dg-t-b" x="152" y="158" text-anchor="middle" style="font-size:14px">the Circle part is never cleaned up</text><text class="dg-t-strong" x="467" y="14" text-anchor="middle" style="font-size:14px">virtual destructor</text><rect class="dg-cell-c" x="325" y="34" width="130" height="42" rx="5"/><text class="dg-t-c" x="390" y="55" text-anchor="middle" style="font-size:14px">Circle part</text><text class="dg-t-strong" x="515" y="55" text-anchor="start" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">~Circle()</text><rect class="dg-cell-c" x="325" y="86" width="130" height="42" rx="5"/><text class="dg-t-c" x="390" y="107" text-anchor="middle" style="font-size:14px">Shape part</text><text class="dg-t-strong" x="515" y="107" text-anchor="start" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">~Shape()</text><text class="dg-t-c" x="467" y="158" text-anchor="middle" style="font-size:14px">everything is cleaned up</text></svg><figcaption>What delete s does when s is a Shape pointer to a Circle. With a virtual destructor, the order is derived first, then base.</figcaption></figure>

**What prints**, if each destructor prints its name: with a virtual destructor, `~Circle ~Shape`. With a non-virtual one, typically just `~Shape`.

## 6. Downcasting

Converting a base pointer or reference back to a derived type is **not** always safe: the object might not be of that type.

```cpp
Shape *s = getShape();
if (Circle *c = dynamic_cast<Circle *>(s)) {     // checked at run time
    // s really points to a Circle
}                                                 // otherwise c is nullptr
```

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,672px)" class="dg" viewBox="0 0 600 145" role="img" aria-labelledby="oop-downcast-t"><title id="oop-downcast-t">dynamic_cast to Circle gives a pointer for a Circle and nullptr for a Square.</title><defs><marker id="ah-oop-downcast" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-downcast-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-downcast-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line-a" x1="85" y1="36" x2="138" y2="36" marker-end="url(#ah-oop-downcast-a)"/><line class="dg-line" x1="230" y1="36" x2="398" y2="36" marker-end="url(#ah-oop-downcast)"/><line class="dg-line-a" x1="85" y1="104" x2="138" y2="104" marker-end="url(#ah-oop-downcast-a)"/><line class="dg-line-b" x1="230" y1="104" x2="398" y2="104" marker-end="url(#ah-oop-downcast-b)"/><rect class="dg-cell-a" x="5" y="15" width="80" height="42" rx="5"/><text class="dg-t-a" x="45" y="36" text-anchor="middle" style="font-size:14px">Shape *</text><rect class="dg-cell" x="140" y="15" width="90" height="42" rx="5"/><text x="185" y="36" text-anchor="middle" style="font-size:14px">Circle</text><text class="dg-t-muted" x="314" y="23" text-anchor="middle" style="font-size:12.5px">really a Circle?</text><text class="dg-t-c" x="314" y="51" text-anchor="middle" style="font-size:13px">yes</text><rect class="dg-cell-c" x="400" y="15" width="190" height="42" rx="5"/><text class="dg-t-c" x="495" y="36" text-anchor="middle" style="font-size:14px">a pointer to the Circle</text><rect class="dg-cell-a" x="5" y="83" width="80" height="42" rx="5"/><text class="dg-t-a" x="45" y="104" text-anchor="middle" style="font-size:14px">Shape *</text><rect class="dg-cell" x="140" y="83" width="90" height="42" rx="5"/><text x="185" y="104" text-anchor="middle" style="font-size:14px">Square</text><text class="dg-t-muted" x="314" y="91" text-anchor="middle" style="font-size:12.5px">really a Circle?</text><text class="dg-t-b" x="314" y="119" text-anchor="middle" style="font-size:13px">no</text><rect class="dg-cell-b" x="400" y="83" width="190" height="42" rx="5"/><text class="dg-t-b" x="495" y="104" text-anchor="middle" style="font-size:14px">nullptr</text></svg><figcaption>dynamic_cast&lt;Circle *&gt;(s) asks the object what it is before answering. That is why you must test the result for nullptr.</figcaption></figure>

```java
// Java 16+: test the type and get a Circle variable in one step
if (shape instanceof Circle c) {
    // c can be used only here, where it is certainly a Circle
    System.out.println(c.radius());
}
```

Frequent downcasting is a design smell: a virtual method usually does the job better.

## 7. Polymorphism in Java

In Java, **every non-static, non-private, non-final method is virtual** automatically: no keyword is needed.

```java
// The variable's type is Animal, but the object is a Dog
Animal a = new Dog("Rex");

// The object decides, so Dog's version of sound() runs
a.sound();
```

- Static methods are **hidden**, not overridden: the call is chosen by the declared type.
- Fields are not polymorphic: `a.name` uses the declared type's field.
- Overloading is chosen at compile time from the **declared** argument types, even if the object is more specific at run time.

**Trace of the last two points:**

- `Animal` and `Cat` each have a field `name`. After `Animal a = new Cat();`, `a.sound()` runs `Cat`'s method, but `a.name` reads `Animal`'s field.
- With `print(Object o)` and `print(String s)`, the lines `Object o = "hi"; print(o);` run the **Object** version, because `o` is declared as `Object`.

## Summary

- Compile-time polymorphism: overloading (different parameter lists; return type alone isn't enough) and operator overloading.
- Run-time polymorphism: virtual functions called through base pointers or references run the object's own version.
- Without `virtual`, C++ binds by the pointer's declared type; passing objects by value slices them.
- Vtables and a hidden vptr per object implement dynamic dispatch.
- Polymorphic base classes need virtual destructors; downcast with `dynamic_cast` or `instanceof`.
- Java methods are virtual by default (except static, private and final ones).

## Check yourself

<details>
<summary>Which C++ operators cannot be overloaded?</summary>

The scope resolution `::`, member access `.`, pointer-to-member `.*`, the conditional `?:`, and `sizeof`.
</details>

<details>
<summary>Base *p = new Derived(); p->show(); — which show() runs if show() is not virtual?</summary>

`Base::show()`. Without `virtual`, the call is bound at compile time using the pointer's type.
</details>

<details>
<summary>Why should a base class with virtual functions have a virtual destructor?</summary>

So that deleting a derived object through a base pointer runs the derived destructor too. Otherwise only the base destructor runs, leaking the derived part's resources.
</details>
