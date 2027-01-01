---
title: Classes, Constructors and Destructors
description: Defining classes in C++ and Java, access specifiers, creating objects on the stack and heap, default, parameterised and copy constructors, constructor overloading and initialiser lists, destructors and object lifetime, this, static members, and const member functions.
sidebar:
  label: "2. Classes and constructors"
  order: 2
lesson:
  module: Core ideas
  prerequisites:
    - label: OOP concepts
      link: /object-oriented-programming/oop-concepts/
  outcomes:
    - Write classes with constructors in C++ and Java
    - Explain when each kind of constructor and the destructor runs
    - Explain the difference between shallow and deep copies
    - Use this, static members and const member functions
  keyIdea: >-
    A **constructor** initialises an object when it is created; a **destructor** (C++) cleans up when it is destroyed. The **copy constructor** controls how objects are copied, which matters as soon as a class owns memory. **Static** members belong to the class as a whole, not to any one object.
---

## 1. Defining a class

```cpp
// C++
class Rectangle {
private:                        // only member functions can access these
    double width, height;

public:                         // accessible from anywhere
    Rectangle(double w, double h) : width(w), height(h) {}   // constructor
    double area() const { return width * height; }
};

int main() {
    Rectangle r(3, 4);          // object on the stack
    cout << r.area();           // 12
    Rectangle *p = new Rectangle(2, 5);   // object on the heap
    cout << p->area();          // 10
    delete p;                   // must free heap objects in C++
}
```

```java
// Java
class Rectangle {

    // Fields: private, so only this class can use them directly
    private double width;
    private double height;

    // Constructor: same name as the class, no return type
    Rectangle(double w, double h) {
        width = w;
        height = h;
    }

    // Method: works on the fields of the object it is called on
    double area() {
        return width * height;
    }
}

// Using the class: in Java, objects always live on the heap
Rectangle r = new Rectangle(3, 4);
System.out.println(r.area());    // prints 12.0

// There is no delete: the garbage collector frees the object later
```

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,717px)" class="dg" viewBox="0 0 640 225" role="img" aria-labelledby="oop-memory-t"><title id="oop-memory-t">In C++ r is the object on the stack and p points to an object on the heap; in Java r is always a reference to a heap object.</title><defs><marker id="ah-oop-memory" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-memory-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-memory-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><rect class="dg-cell" x="5" y="30" width="370" height="160" rx="10"/><rect class="dg-cell" x="390" y="30" width="245" height="160" rx="10"/><line class="dg-line" x1="195" y1="40" x2="195" y2="180" stroke-dasharray="5 4"/><line class="dg-line-a" x1="72" y1="148" x2="243" y2="148" marker-end="url(#ah-oop-memory-a)"/><line class="dg-line" x1="505" y1="40" x2="505" y2="180" stroke-dasharray="5 4"/><line class="dg-line-a" x1="454" y1="116" x2="526" y2="116" marker-end="url(#ah-oop-memory-a)"/><text class="dg-t-strong" x="190" y="14" text-anchor="middle">C++</text><text class="dg-t-muted" x="190" y="208" text-anchor="middle" style="font-size:13px">you free the heap object with delete p</text><text class="dg-t-strong" x="512.5" y="14" text-anchor="middle">Java</text><text class="dg-t-muted" x="512.5" y="208" text-anchor="middle" style="font-size:13px">the garbage collector frees it</text><text class="dg-t-muted" x="95" y="48" text-anchor="middle" style="font-size:13px">stack</text><text class="dg-t-muted" x="290" y="48" text-anchor="middle" style="font-size:13px">heap</text><text class="dg-t-strong" x="25" y="86" text-anchor="start" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">r</text><rect class="dg-cell-c" x="50" y="68" width="44" height="36" rx="4"/><text class="dg-t-c" x="72" y="86" text-anchor="middle">3</text><rect class="dg-cell-c" x="94" y="68" width="44" height="36" rx="4"/><text class="dg-t-c" x="116" y="86" text-anchor="middle">4</text><text class="dg-t-strong" x="25" y="148" text-anchor="start" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">p</text><rect class="dg-cell-a" x="50" y="130" width="44" height="36" rx="3"/><circle class="dg-head-a" cx="72" cy="148" r="4.5"/><rect class="dg-cell-c" x="245" y="130" width="44" height="36" rx="4"/><text class="dg-t-c" x="267" y="148" text-anchor="middle">2</text><rect class="dg-cell-c" x="289" y="130" width="44" height="36" rx="4"/><text class="dg-t-c" x="311" y="148" text-anchor="middle">5</text><text class="dg-t-muted" x="450" y="48" text-anchor="middle" style="font-size:13px">stack</text><text class="dg-t-muted" x="575" y="48" text-anchor="middle" style="font-size:13px">heap</text><text class="dg-t-strong" x="410" y="116" text-anchor="start" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">r</text><rect class="dg-cell-a" x="432" y="98" width="44" height="36" rx="3"/><circle class="dg-head-a" cx="454" cy="116" r="4.5"/><rect class="dg-cell-c" x="528" y="98" width="47" height="36" rx="4"/><text class="dg-t-c" x="551.5" y="116" text-anchor="middle">3.0</text><rect class="dg-cell-c" x="575" y="98" width="47" height="36" rx="4"/><text class="dg-t-c" x="598.5" y="116" text-anchor="middle">4.0</text></svg><figcaption>In C++ the variable r is the object itself, while p only knows where one is. In Java every object variable works like p.</figcaption></figure>

**What `new` does**, in three steps: it takes memory on the heap, runs the constructor on it, and gives back the address (C++) or a reference (Java). `Rectangle r(3, 4);` in C++ needs no `new`, because the variable `r` **is** the object.

### Access specifiers

| Specifier | C++ | Java |
|---|---|---|
| `public` | Accessible everywhere | Accessible everywhere |
| `private` | This class only (and friends) | This class only |
| `protected` | This class and derived classes | This class, subclasses and the same package |
| (none) | `class` members default to **private**; `struct` members to public | **Package-private**: same package only |

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,627px)" class="dg" viewBox="0 0 560 190" role="img" aria-labelledby="oop-access-t"><title id="oop-access-t">private is visible only inside the class, protected also in derived classes, public everywhere.</title><defs><marker id="ah-oop-access" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-access-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-access-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><text class="dg-t-strong" x="235" y="18" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:14px">private</text><text class="dg-t-strong" x="365" y="18" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:14px">protected</text><text class="dg-t-strong" x="495" y="18" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:14px">public</text><text x="155" y="54" text-anchor="end" style="font-size:14px">inside the class</text><rect class="dg-cell-c" x="175" y="35" width="120" height="40" rx="5"/><text class="dg-t-c" x="235" y="55" text-anchor="middle" style="font-size:14px">yes</text><rect class="dg-cell-c" x="305" y="35" width="120" height="40" rx="5"/><text class="dg-t-c" x="365" y="55" text-anchor="middle" style="font-size:14px">yes</text><rect class="dg-cell-c" x="435" y="35" width="120" height="40" rx="5"/><text class="dg-t-c" x="495" y="55" text-anchor="middle" style="font-size:14px">yes</text><text x="155" y="104" text-anchor="end" style="font-size:14px">in a derived class</text><rect class="dg-cell-dim" x="175" y="85" width="120" height="40" rx="5"/><text x="235" y="105" text-anchor="middle" style="font-size:14px">no</text><rect class="dg-cell-c" x="305" y="85" width="120" height="40" rx="5"/><text class="dg-t-c" x="365" y="105" text-anchor="middle" style="font-size:14px">yes</text><rect class="dg-cell-c" x="435" y="85" width="120" height="40" rx="5"/><text class="dg-t-c" x="495" y="105" text-anchor="middle" style="font-size:14px">yes</text><text x="155" y="154" text-anchor="end" style="font-size:14px">anywhere else</text><rect class="dg-cell-dim" x="175" y="135" width="120" height="40" rx="5"/><text x="235" y="155" text-anchor="middle" style="font-size:14px">no</text><rect class="dg-cell-dim" x="305" y="135" width="120" height="40" rx="5"/><text x="365" y="155" text-anchor="middle" style="font-size:14px">no</text><rect class="dg-cell-c" x="435" y="135" width="120" height="40" rx="5"/><text class="dg-t-c" x="495" y="155" text-anchor="middle" style="font-size:14px">yes</text></svg><figcaption>Who can use a member in C++. Each step to the right lets in one more group. Java is the same, except that protected also lets in the whole package.</figcaption></figure>

**Which one to choose:** start with `private`. Make a member `public` only when outside code really needs it, and `protected` only when subclasses do.

## 2. Constructors

A constructor has the **same name as the class**, **no return type**, and runs automatically when an object is created.

| Kind | Purpose | Example |
|---|---|---|
| **Default** | No arguments | `Rectangle() : width(1), height(1) {}` |
| **Parameterised** | Takes initial values | `Rectangle(double w, double h)` |
| **Copy** (C++) | Builds an object as a copy of another | `Rectangle(const Rectangle &other)` |

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,694px)" class="dg" viewBox="0 0 620 175" role="img" aria-labelledby="oop-ctors-t"><title id="oop-ctors-t">Three declarations and the constructor each one runs.</title><defs><marker id="ah-oop-ctors" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-ctors-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-ctors-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line" x1="185" y1="50" x2="248" y2="50" marker-end="url(#ah-oop-ctors)"/><line class="dg-line" x1="410" y1="50" x2="498" y2="50" marker-end="url(#ah-oop-ctors)"/><line class="dg-line" x1="185" y1="98" x2="248" y2="98" marker-end="url(#ah-oop-ctors)"/><line class="dg-line" x1="410" y1="98" x2="498" y2="98" marker-end="url(#ah-oop-ctors)"/><line class="dg-line" x1="185" y1="146" x2="248" y2="146" marker-end="url(#ah-oop-ctors)"/><line class="dg-line" x1="410" y1="146" x2="498" y2="146" marker-end="url(#ah-oop-ctors)"/><text class="dg-t-muted" x="95" y="14" text-anchor="middle" style="font-size:13px">you write</text><text class="dg-t-muted" x="330" y="14" text-anchor="middle" style="font-size:13px">constructor that runs</text><text class="dg-t-muted" x="545" y="14" text-anchor="middle" style="font-size:13px">result</text><text class="dg-t-strong" x="15" y="50" text-anchor="start" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13.5px">Rectangle a;</text><rect class="dg-cell" x="250" y="32" width="160" height="36" rx="5"/><text x="330" y="50" text-anchor="middle" style="font-size:14px">default</text><rect class="dg-cell" x="500" y="32" width="45" height="36" rx="4"/><text x="522.5" y="50" text-anchor="middle">1</text><rect class="dg-cell" x="545" y="32" width="45" height="36" rx="4"/><text x="567.5" y="50" text-anchor="middle">1</text><text class="dg-t-strong" x="15" y="98" text-anchor="start" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13.5px">Rectangle b(3, 4);</text><rect class="dg-cell-a" x="250" y="80" width="160" height="36" rx="5"/><text class="dg-t-a" x="330" y="98" text-anchor="middle" style="font-size:14px">parameterised</text><rect class="dg-cell-a" x="500" y="80" width="45" height="36" rx="4"/><text class="dg-t-a" x="522.5" y="98" text-anchor="middle">3</text><rect class="dg-cell-a" x="545" y="80" width="45" height="36" rx="4"/><text class="dg-t-a" x="567.5" y="98" text-anchor="middle">4</text><text class="dg-t-strong" x="15" y="146" text-anchor="start" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13.5px">Rectangle c = b;</text><rect class="dg-cell-c" x="250" y="128" width="160" height="36" rx="5"/><text class="dg-t-c" x="330" y="146" text-anchor="middle" style="font-size:14px">copy</text><rect class="dg-cell-c" x="500" y="128" width="45" height="36" rx="4"/><text class="dg-t-c" x="522.5" y="146" text-anchor="middle">3</text><rect class="dg-cell-c" x="545" y="128" width="45" height="36" rx="4"/><text class="dg-t-c" x="567.5" y="146" text-anchor="middle">4</text></svg><figcaption>The arguments decide which constructor runs: none, two numbers, or another Rectangle. This assumes the class has all three from the table.</figcaption></figure>

- If you write **no** constructor, the compiler supplies a default one. Once you write any constructor, it no longer does.
- Constructors can be **overloaded** (several with different parameter lists).
- In C++, prefer **initialiser lists** (`: width(w), height(h)`): they initialise members directly, and they are required for `const` members, references, and base classes without default constructors.
- In Java, one constructor can call another with `this(...)`.

**Two common traps (C++):**

- After you write only `Rectangle(double w, double h)`, the line `Rectangle r;` stops compiling: there is no default constructor any more.
- `Rectangle r();` does not create an object. C++ reads it as the declaration of a function called `r`. Write `Rectangle r;` instead.

**Why initialiser lists are better:** members are built before the constructor's body starts. An assignment in the body therefore builds the member first and then overwrites it, while the list builds it once with the right value.

### Copy constructors: shallow vs deep copy

The compiler-generated copy constructor copies each member as it is (a **shallow copy**). If a member is a pointer to heap memory, both objects end up pointing to the **same** memory, and both destructors will try to free it.

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,717px)" class="dg" viewBox="0 0 640 215" role="img" aria-labelledby="oop-copy-t"><title id="oop-copy-t">A shallow copy shares one heap block; a deep copy has its own block.</title><defs><marker id="ah-oop-copy" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-copy-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-copy-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line-a" x1="67" y1="63" x2="163" y2="95" marker-end="url(#ah-oop-copy-a)"/><line class="dg-line-a" x1="67" y1="143" x2="163" y2="111" marker-end="url(#ah-oop-copy-a)"/><line class="dg-line-a" x1="392" y1="63" x2="488" y2="63" marker-end="url(#ah-oop-copy-a)"/><line class="dg-line-a" x1="392" y1="143" x2="488" y2="143" marker-end="url(#ah-oop-copy-a)"/><text class="dg-t-strong" x="157" y="14" text-anchor="middle">shallow copy</text><text class="dg-t-strong" x="15" y="63" text-anchor="start" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">b1</text><rect class="dg-cell-a" x="45" y="45" width="44" height="36" rx="3"/><circle class="dg-head-a" cx="67" cy="63" r="4.5"/><text class="dg-t-strong" x="15" y="143" text-anchor="start" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">b2</text><rect class="dg-cell-a" x="45" y="125" width="44" height="36" rx="3"/><circle class="dg-head-a" cx="67" cy="143" r="4.5"/><rect class="dg-cell-b" x="165" y="85" width="44" height="36" rx="4"/><text class="dg-t-b" x="187" y="103" text-anchor="middle">7</text><rect class="dg-cell-b" x="209" y="85" width="44" height="36" rx="4"/><text class="dg-t-b" x="231" y="103" text-anchor="middle">8</text><rect class="dg-cell-b" x="253" y="85" width="44" height="36" rx="4"/><text class="dg-t-b" x="275" y="103" text-anchor="middle">9</text><text class="dg-t-b" x="157" y="198" text-anchor="middle" style="font-size:14px">both destructors free the same block</text><text class="dg-t-strong" x="482" y="14" text-anchor="middle">deep copy</text><text class="dg-t-strong" x="340" y="63" text-anchor="start" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">b1</text><rect class="dg-cell-a" x="370" y="45" width="44" height="36" rx="3"/><circle class="dg-head-a" cx="392" cy="63" r="4.5"/><rect class="dg-cell-c" x="490" y="45" width="44" height="36" rx="4"/><text class="dg-t-c" x="512" y="63" text-anchor="middle">7</text><rect class="dg-cell-c" x="534" y="45" width="44" height="36" rx="4"/><text class="dg-t-c" x="556" y="63" text-anchor="middle">8</text><rect class="dg-cell-c" x="578" y="45" width="44" height="36" rx="4"/><text class="dg-t-c" x="600" y="63" text-anchor="middle">9</text><text class="dg-t-strong" x="340" y="143" text-anchor="start" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">b2</text><rect class="dg-cell-a" x="370" y="125" width="44" height="36" rx="3"/><circle class="dg-head-a" cx="392" cy="143" r="4.5"/><rect class="dg-cell-c" x="490" y="125" width="44" height="36" rx="4"/><text class="dg-t-c" x="512" y="143" text-anchor="middle">7</text><rect class="dg-cell-c" x="534" y="125" width="44" height="36" rx="4"/><text class="dg-t-c" x="556" y="143" text-anchor="middle">8</text><rect class="dg-cell-c" x="578" y="125" width="44" height="36" rx="4"/><text class="dg-t-c" x="600" y="143" text-anchor="middle">9</text><text class="dg-t-c" x="482" y="198" text-anchor="middle" style="font-size:14px">each destructor frees its own block</text></svg><figcaption>A shallow copy copies the pointer. A deep copy allocates a new block and copies the contents into it, so changing b2 cannot affect b1.</figcaption></figure>

```cpp
class Buffer {
    int *data;
    int size;
public:
    Buffer(int n) : data(new int[n]), size(n) {}
    Buffer(const Buffer &o) : data(new int[o.size]), size(o.size) {   // deep copy
        for (int i = 0; i < size; i++) data[i] = o.data[i];
    }
    ~Buffer() { delete[] data; }
};
```

The copy constructor runs when an object is **initialised** from another (`Buffer b2 = b1;`), **passed by value**, or **returned by value**. Assignment between existing objects (`b2 = b1;`) uses the assignment operator instead.

**Copy or assignment?** Ask whether a new object is being born on that line. In `Buffer b2 = b1;` yes, so the copy constructor runs, even though you see an `=`. In `b2 = b1;` both already exist, so it is assignment.

**Rule of three:** a C++ class that needs a custom destructor almost certainly needs a custom copy constructor and copy assignment operator too (C++11 adds move operations: the rule of five).

## 3. Destructors and lifetime

A C++ **destructor** `~ClassName()` takes no arguments, has no return type, cannot be overloaded, and runs automatically when the object is destroyed:

- a local (stack) object: when it goes out of scope
- a heap object: when `delete` is called
- objects are destroyed in the **reverse order** of their construction

```cpp
{
    Rectangle a(1, 1);   // constructor of a
    Rectangle b(2, 2);   // constructor of b
}                        // destructor of b, then destructor of a
```

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,672px)" class="dg" viewBox="0 0 600 165" role="img" aria-labelledby="oop-lifetime-t"><title id="oop-lifetime-t">Object a lives from its constructor to the end of the block; b is built later and destroyed earlier.</title><defs><marker id="ah-oop-lifetime" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-lifetime-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-lifetime-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line" x1="60" y1="20" x2="60" y2="126" stroke-dasharray="5 4"/><line class="dg-line" x1="190" y1="20" x2="190" y2="126" stroke-dasharray="5 4"/><line class="dg-line" x1="410" y1="20" x2="410" y2="126" stroke-dasharray="5 4"/><line class="dg-line" x1="540" y1="20" x2="540" y2="126" stroke-dasharray="5 4"/><line class="dg-line" x1="20" y1="126" x2="585" y2="126" marker-end="url(#ah-oop-lifetime)"/><text class="dg-t-strong" x="60" y="148" text-anchor="middle" style="font-size:13.5px">build a</text><text class="dg-t-strong" x="190" y="148" text-anchor="middle" style="font-size:13.5px">build b</text><text class="dg-t-strong" x="410" y="148" text-anchor="middle" style="font-size:13.5px">destroy b</text><text class="dg-t-strong" x="540" y="148" text-anchor="middle" style="font-size:13.5px">destroy a</text><rect class="dg-cell-c" x="60" y="22" width="480" height="36" rx="5"/><text class="dg-t-c" x="300" y="40" text-anchor="middle">a is alive</text><rect class="dg-cell-a" x="190" y="74" width="220" height="36" rx="5"/><text class="dg-t-a" x="300" y="92" text-anchor="middle">b is alive</text><text class="dg-t-muted" x="475" y="148" text-anchor="middle" style="font-size:13px">at }</text></svg><figcaption>Time runs from left to right, and both objects are destroyed at the closing brace. The life of b lies completely inside the life of a, so b can safely use a.</figcaption></figure>

**Why the reverse order?** `b` was created after `a`, so `b` may be using `a`. Destroying `b` first means nothing is ever left using a dead object. It is like a stack of plates: last on, first off.

Tying resource clean-up to destructors is called **RAII** (resource acquisition is initialisation): files, locks and memory are released automatically.

Java has **no destructors**: the garbage collector reclaims objects that are no longer reachable, at an unpredictable time. Resources such as files are closed explicitly, ideally with `try-with-resources`.

## 4. The this pointer

Inside a member function, **`this`** refers to the object the function was called on. (In C++ it is a pointer, used as `this->x`; in Java a reference, `this.x`.)

```java
class Point {
    int x;
    int y;

    // The parameters have the same names as the fields
    Point(int x, int y) {
        this.x = x;    // this.x is the field, x is the parameter
        this.y = y;
    }
}
```

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,661px)" class="dg" viewBox="0 0 590 190" role="img" aria-labelledby="oop-this-t"><title id="oop-this-t">Inside the constructor, this points to the new object, and the parameters are separate variables.</title><defs><marker id="ah-oop-this" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-this-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-this-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><rect class="dg-cell-dim" x="5" y="28" width="260" height="112" rx="10"/><path class="dg-line-a" d="M51,98 V162 H340 V100 H398" marker-end="url(#ah-oop-this-a)"/><text class="dg-t-strong" x="135" y="14" text-anchor="middle" style="font-size:14px">inside the constructor</text><rect class="dg-cell-a" x="25" y="80" width="52" height="36" rx="3"/><text class="dg-t-strong" x="51.0" y="68" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">this</text><circle class="dg-head-a" cx="51" cy="98" r="4.5"/><rect class="dg-cell" x="110" y="80" width="56" height="36" rx="3"/><text x="138" y="98" text-anchor="middle">3</text><text class="dg-t-strong" x="138.0" y="68" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">x</text><rect class="dg-cell" x="185" y="80" width="56" height="36" rx="3"/><text x="213" y="98" text-anchor="middle">4</text><text class="dg-t-strong" x="213.0" y="68" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">y</text><rect class="dg-cell" x="400" y="48" width="180" height="82" rx="4"/><rect class="dg-cell-c" x="400" y="48" width="180" height="30" rx="4"/><text class="dg-t-c" x="490" y="63" text-anchor="middle" style="font-size:14px">the new Point</text><text class="" x="410" y="93.5" text-anchor="start" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:12.5px">field x = 3</text><text class="" x="410" y="114.5" text-anchor="start" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:12.5px">field y = 4</text><text class="dg-t-muted" x="196" y="178" text-anchor="middle" style="font-size:12.5px">this leads to the object, so this.x is its field</text></svg><figcaption>There are two things called x here. Plain x means the nearest one, the parameter. this.x means the one inside the object.</figcaption></figure>

**What goes wrong without `this`:** inside that constructor, `x = x;` assigns the parameter to itself. The field is never touched, so `new Point(3, 4)` would have `x` equal to 0.

It also lets a method return the object itself, so calls can be chained: `obj.setX(1).setY(2)`.

## 5. Static members

A **static** member belongs to the **class**, not to individual objects: there is exactly **one** copy shared by all objects.

```java
class Student {

    // static: one copy, shared by all students
    static int count = 0;

    // Not static: every student has their own name
    String name;

    Student(String name) {
        this.name = name;
        count++;    // each new student raises the same shared counter
    }

    // Static method: called on the class, no object needed
    static int getCount() {
        return count;
    }
}

// Using the class
new Student("A");    // count becomes 1
new Student("B");    // count becomes 2

System.out.println(Student.getCount());    // prints 2
```

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,672px)" class="dg" viewBox="0 0 600 200" role="img" aria-labelledby="oop-static-t"><title id="oop-static-t">One count in the class shared by two Student objects, each with its own name.</title><defs><marker id="ah-oop-static" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-static-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-static-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line-b" x1="160" y1="120" x2="260" y2="59" marker-end="url(#ah-oop-static-b)"/><line class="dg-line-b" x1="440" y1="120" x2="340" y2="59" marker-end="url(#ah-oop-static-b)"/><rect class="dg-cell-b" x="200" y="14" width="200" height="42" rx="5"/><text class="dg-t-b" x="300" y="35" text-anchor="middle">Student.count = 2</text><rect class="dg-cell" x="70" y="120" width="180" height="61" rx="4"/><rect class="dg-cell-c" x="70" y="120" width="180" height="30" rx="4"/><text class="dg-t-c" x="160" y="135" text-anchor="middle" style="font-size:14px">student A</text><text class="" x="80" y="165.5" text-anchor="start" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:12.5px">name = "A"</text><rect class="dg-cell" x="350" y="120" width="180" height="61" rx="4"/><rect class="dg-cell-c" x="350" y="120" width="180" height="30" rx="4"/><text class="dg-t-c" x="440" y="135" text-anchor="middle" style="font-size:14px">student B</text><text class="" x="360" y="165.5" text-anchor="start" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:12.5px">name = "B"</text><text class="dg-t-muted" x="415" y="35" style="font-size:13px">one copy, in the class</text><text class="dg-t-b" x="300" y="104" text-anchor="middle" style="font-size:13px">shared</text></svg><figcaption>Each object has its own name, but both see the same count. It exists even before the first student is created.</figcaption></figure>

**When should a member be static?** When the answer is the same for every object. Each student has their own `name`, so that is an ordinary field. "How many students are there?" has one answer for the whole class, so `count` is static.

**Static methods** have no `this`, so they cannot use instance fields or call instance methods directly. `main` is static because it runs before any object exists.

In C++, a static data member is declared inside the class and **defined once** outside it: `int Student::count = 0;`.

## 6. const member functions (C++)

A member function marked `const` promises not to change the object, and is the only kind that can be called on a `const` object:

```cpp
double area() const { return width * height; }   // can't modify width or height

const Rectangle r(2, 3);
r.area();      // allowed only because area() is const
```

## Summary

- Classes group private data with public methods; C++ class members default to private, Java's to package access.
- Constructors (default, parameterised, copy) initialise objects; writing any constructor removes the compiler's default one.
- Shallow copies share heap memory; classes owning resources need deep copy constructors (rule of three).
- C++ destructors run automatically, in reverse order of construction (RAII); Java relies on garbage collection.
- `this` refers to the current object; static members are shared by the whole class; `const` member functions don't modify the object.

## Check yourself

<details>
<summary>When is a copy constructor called?</summary>

When a new object is initialised from an existing one (`A b = a;` or `A b(a);`), when an object is passed by value, and when one is returned by value (unless the compiler elides the copy).
</details>

<details>
<summary>Can a static method access instance variables directly?</summary>

No. It is not called on any particular object, so there is no `this` and no instance fields to refer to. It can access them only through an object reference.
</details>

<details>
<summary>In what order are destructors called for three local objects a, b, c declared in that order?</summary>

c, then b, then a: the reverse of the order of construction.
</details>
