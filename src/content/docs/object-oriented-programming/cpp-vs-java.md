---
title: C++ vs Java
description: How C++ and Java differ in compilation and execution, memory management, pointers and references, inheritance, polymorphism, generics, operator overloading, and parameter passing.
sidebar:
  label: "10. C++ vs Java"
  order: 10
lesson:
  module: Design
  prerequisites:
    - label: Polymorphism
      link: /object-oriented-programming/polymorphism/
  outcomes:
    - Compare how C++ and Java programs are compiled and run
    - Contrast manual memory management with garbage collection
    - Explain why Java is called pass-by-value even for objects
  keyIdea: >-
    C++ compiles to native machine code and gives the programmer direct control (pointers, manual memory, multiple inheritance). Java compiles to **bytecode** for the JVM and trades some control for safety: no pointer arithmetic, garbage collection, single class inheritance and methods that are virtual by default.
---

## 1. Side by side

| Feature | C++ | Java |
|---|---|---|
| Compilation | To **native machine code** for one platform | To **bytecode**, run by the **JVM** (interpreted and JIT-compiled): "write once, run anywhere" |
| Memory management | **Manual** (`new`/`delete`), RAII, smart pointers | **Garbage collection** |
| Pointers | Yes, with arithmetic | No explicit pointers; **references** only |
| Objects can live | On the stack or the heap | Only on the heap (primitives and references on the stack) |
| Destructors | Yes, deterministic | No (`finalize` is deprecated); use try-with-resources |
| Multiple inheritance | Of classes, yes | Of classes, no; of interfaces, yes |
| Virtual methods | Only if declared `virtual` | All non-static, non-private, non-final methods |
| Operator overloading | Yes | No (except `+` on strings) |
| Generics | Templates (code generated per type) | Generics with type erasure |
| Global functions and variables | Allowed | Everything belongs to a class |
| Multithreading | Standard library since C++11 | Built into the language and library since 1.0 |
| Header files | Yes (`#include`) | No (`import` of packages) |
| Preprocessor | Yes | No |
| Array bounds checking | No | Yes (`ArrayIndexOutOfBoundsException`) |
| Typical uses | Systems, games, embedded, high-performance code | Enterprise back ends, Android, large applications |

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,717px)" class="dg" viewBox="0 0 640 235" role="img" aria-labelledby="oop-compile-t"><title id="oop-compile-t">C++ is compiled separately for each platform; Java is compiled once and run by each JVM.</title><defs><marker id="ah-oop-compile" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-compile-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-compile-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line" x1="160" y1="56" x2="238" y2="31" marker-end="url(#ah-oop-compile)"/><line class="dg-line" x1="400" y1="31" x2="528" y2="31" marker-end="url(#ah-oop-compile)"/><line class="dg-line-a" x1="360" y1="176" x2="433" y2="151" marker-end="url(#ah-oop-compile-a)"/><line class="dg-line" x1="495" y1="151" x2="528" y2="151" marker-end="url(#ah-oop-compile)"/><line class="dg-line" x1="160" y1="56" x2="238" y2="81" marker-end="url(#ah-oop-compile)"/><line class="dg-line" x1="400" y1="81" x2="528" y2="81" marker-end="url(#ah-oop-compile)"/><line class="dg-line-a" x1="360" y1="176" x2="433" y2="201" marker-end="url(#ah-oop-compile-a)"/><line class="dg-line" x1="495" y1="201" x2="528" y2="201" marker-end="url(#ah-oop-compile)"/><line class="dg-line" x1="160" y1="176" x2="238" y2="176" marker-end="url(#ah-oop-compile)"/><text class="dg-t-strong" x="5" y="56">C++</text><rect class="dg-cell" x="60" y="34" width="100" height="44" rx="5"/><text x="110" y="56" text-anchor="middle" style="font-size:14px">main.cpp</text><text class="dg-t-strong" x="5" y="176">Java</text><rect class="dg-cell" x="60" y="154" width="100" height="44" rx="5"/><text x="110" y="176" text-anchor="middle" style="font-size:14px">Main.java</text><rect class="dg-cell-b" x="240" y="10" width="160" height="42" rx="5"/><text class="dg-t-b" x="320" y="31" text-anchor="middle" style="font-size:14px">machine code</text><rect class="dg-cell-c" x="530" y="10" width="100" height="42" rx="5"/><text class="dg-t-c" x="580" y="31" text-anchor="middle" style="font-size:14px">Windows</text><rect class="dg-cell-a" x="435" y="130" width="60" height="42" rx="5"/><text class="dg-t-a" x="465" y="151" text-anchor="middle" style="font-size:14px">JVM</text><rect class="dg-cell-c" x="530" y="130" width="100" height="42" rx="5"/><text class="dg-t-c" x="580" y="151" text-anchor="middle" style="font-size:14px">Windows</text><rect class="dg-cell-b" x="240" y="60" width="160" height="42" rx="5"/><text class="dg-t-b" x="320" y="81" text-anchor="middle" style="font-size:14px">machine code</text><rect class="dg-cell-c" x="530" y="60" width="100" height="42" rx="5"/><text class="dg-t-c" x="580" y="81" text-anchor="middle" style="font-size:14px">Linux</text><rect class="dg-cell-a" x="435" y="180" width="60" height="42" rx="5"/><text class="dg-t-a" x="465" y="201" text-anchor="middle" style="font-size:14px">JVM</text><rect class="dg-cell-c" x="530" y="180" width="100" height="42" rx="5"/><text class="dg-t-c" x="580" y="201" text-anchor="middle" style="font-size:14px">Linux</text><rect class="dg-cell-a" x="240" y="154" width="120" height="44" rx="5"/><text class="dg-t-a" x="300" y="176" text-anchor="middle" style="font-size:14px">bytecode</text><text class="dg-t-b" x="320" y="114" text-anchor="middle" style="font-size:13px">compile once per system</text><text class="dg-t-a" x="300" y="222" text-anchor="middle" style="font-size:13px">compile once</text></svg><figcaption>In C++ the difference between systems is handled when you compile. In Java it is handled by the JVM installed on each system.</figcaption></figure>

**Why does Java stop half-way, at bytecode?** So that one compiled file runs everywhere. Each system has its own JVM, which does the last step for that machine. The JVM also watches which methods run often and compiles those to machine code while the program runs (**JIT**), which is why long-running Java programs are fast.

## 2. Memory management

**C++:** you control object lifetimes. Local objects are destroyed automatically at the end of their scope; heap objects must be deleted. Modern C++ uses **smart pointers** so you rarely write `delete`:

```cpp
#include <memory>
auto p = std::make_unique<Rectangle>(3, 4);   // freed automatically when p goes out of scope
auto s = std::make_shared<Rectangle>(2, 2);   // reference-counted shared ownership
```

**Who decides when memory is freed?** With `unique_ptr`, the end of the scope. With `shared_ptr`, the last owner to leave: a counter goes up with each copy and down when one disappears, and at 0 the object is deleted.

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,672px)" class="dg" viewBox="0 0 600 130" role="img" aria-labelledby="oop-shared-t"><title id="oop-shared-t">A shared_ptr count goes 1, 2, 1, 0 and the object is deleted at 0.</title><defs><marker id="ah-oop-shared" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-shared-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-shared-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line" x1="130" y1="54" x2="158" y2="54" marker-end="url(#ah-oop-shared)"/><line class="dg-line" x1="280" y1="54" x2="308" y2="54" marker-end="url(#ah-oop-shared)"/><line class="dg-line" x1="430" y1="54" x2="458" y2="54" marker-end="url(#ah-oop-shared)"/><text class="dg-t-strong" x="70" y="14" text-anchor="middle" style="font-size:14px">p created</text><rect class="dg-cell-a" x="10" y="32" width="120" height="44" rx="5"/><text class="dg-t-a" x="70" y="54" text-anchor="middle" style="font-size:14px">count = 1</text><text class="dg-t-strong" x="220" y="14" text-anchor="middle" style="font-size:14px">q = p</text><rect class="dg-cell-a" x="160" y="32" width="120" height="44" rx="5"/><text class="dg-t-a" x="220" y="54" text-anchor="middle" style="font-size:14px">count = 2</text><text class="dg-t-strong" x="370" y="14" text-anchor="middle" style="font-size:14px">q ends</text><rect class="dg-cell-a" x="310" y="32" width="120" height="44" rx="5"/><text class="dg-t-a" x="370" y="54" text-anchor="middle" style="font-size:14px">count = 1</text><text class="dg-t-strong" x="520" y="14" text-anchor="middle" style="font-size:14px">p ends</text><rect class="dg-cell-b" x="460" y="32" width="120" height="44" rx="5"/><text class="dg-t-b" x="520" y="54" text-anchor="middle" style="font-size:14px">count = 0</text><text class="dg-t-b" x="520" y="100" text-anchor="middle" style="font-size:13px">object deleted</text><text class="dg-t-muted" x="220" y="100" text-anchor="middle" style="font-size:13px">the object stays alive</text></svg><figcaption>The life of one object with two shared_ptr owners, p and q. Nobody writes delete.</figcaption></figure>

**Java:** objects are created with `new` and never explicitly freed. The **garbage collector** finds objects no longer reachable from any live reference and reclaims them. There are no dangling pointers or double frees, but GC pauses happen at unpredictable times, and memory can still "leak" if references are kept unnecessarily (for example, in a growing static list).

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,694px)" class="dg" viewBox="0 0 620 195" role="img" aria-labelledby="oop-gc-t"><title id="oop-gc-t">A and B are reachable from a variable; C and D point at each other but nothing reaches them.</title><defs><marker id="ah-oop-gc" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-gc-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-gc-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line-a" x1="115" y1="62" x2="246" y2="62" marker-end="url(#ah-oop-gc-a)"/><line class="dg-line-a" x1="292" y1="62" x2="376" y2="62" marker-end="url(#ah-oop-gc-a)"/><path class="dg-line-b" d="M291.3,140.7 Q334,130 376.7,140.3" marker-end="url(#ah-oop-gc-b)"/><path class="dg-line-b" d="M378.7,151.3 Q336,162 293.3,151.7" marker-end="url(#ah-oop-gc-b)"/><text class="dg-t-muted" x="65" y="20" text-anchor="middle" style="font-size:13px">variables</text><text class="dg-t-muted" x="375" y="20" text-anchor="middle" style="font-size:13px">heap</text><rect class="dg-cell" x="15" y="42" width="100" height="40" rx="5"/><text x="65" y="62" text-anchor="middle" style="font-size:14px">list</text><rect class="dg-cell-dim" x="15" y="126" width="100" height="40" rx="5"/><text x="65" y="146" text-anchor="middle" style="font-size:14px">old = null</text><circle class="dg-cell-c" cx="270" cy="62" r="22"/><text class="dg-t-c" x="270" y="62" text-anchor="middle">A</text><circle class="dg-cell-c" cx="400" cy="62" r="22"/><text class="dg-t-c" x="400" y="62" text-anchor="middle">B</text><circle class="dg-cell-b" cx="270" cy="146" r="22"/><text class="dg-t-b" x="270" y="146" text-anchor="middle">C</text><circle class="dg-cell-b" cx="400" cy="146" r="22"/><text class="dg-t-b" x="400" y="146" text-anchor="middle">D</text><text class="dg-t-c" x="440" y="62" style="font-size:14px">reachable: kept</text><text class="dg-t-b" x="440" y="146" style="font-size:14px">unreachable: collected</text></svg><figcaption>The collector starts at the variables and follows every arrow. What it never reaches is rubbish, even if the objects still point at each other.</figcaption></figure>

**A classic question: two objects that point only at each other.** Java's collector frees them, because neither can be reached from the program. C++ `shared_ptr` does not: each keeps the other's count at 1, so both leak. The fix is to make one of the links a `weak_ptr`.

## 3. Pointers and references

- A C++ **pointer** holds an address, can be null, can be reassigned and can do arithmetic.
- A C++ **reference** (`int &r = x;`) is an alias that must be initialised, cannot be reseated, and is never null.
- A Java **reference** is like a C++ pointer without arithmetic: it can be null and reassigned, and `.` accesses the object.

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,717px)" class="dg" viewBox="0 0 640 170" role="img" aria-labelledby="oop-refs-t"><title id="oop-refs-t">A C++ pointer holds an address, a C++ reference is a second name, a Java reference points to an object.</title><defs><marker id="ah-oop-refs" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-refs-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-refs-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line-a" x1="45" y1="85" x2="138" y2="85" marker-end="url(#ah-oop-refs-a)"/><line class="dg-line-a" x1="480" y1="85" x2="553" y2="85" marker-end="url(#ah-oop-refs-a)"/><text class="dg-t-strong" x="105" y="14" text-anchor="middle" style="font-size:14px">C++ pointer</text><text class="dg-t-muted" x="105" y="152" text-anchor="middle" style="font-size:13px">can move, can be null</text><text class="dg-t-strong" x="330" y="14" text-anchor="middle" style="font-size:14px">C++ reference</text><text class="dg-t-muted" x="330" y="152" text-anchor="middle" style="font-size:13px">never moves, never null</text><text class="dg-t-strong" x="540" y="14" text-anchor="middle" style="font-size:14px">Java reference</text><text class="dg-t-muted" x="540" y="152" text-anchor="middle" style="font-size:13px">can move, can be null</text><rect class="dg-cell-a" x="20" y="66" width="50" height="38" rx="3"/><text class="dg-t-strong" x="45.0" y="54" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">p</text><circle class="dg-head-a" cx="45" cy="85" r="4.5"/><rect class="dg-cell-c" x="140" y="66" width="56" height="38" rx="3"/><text class="dg-t-c" x="168" y="85" text-anchor="middle">1</text><text class="dg-t-strong" x="168.0" y="54" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">x</text><rect class="dg-cell-c" x="298" y="66" width="64" height="38" rx="3"/><text class="dg-t-c" x="330" y="85" text-anchor="middle">1</text><text class="dg-t-strong" x="330" y="53" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">x and r</text><text class="dg-t-c" x="330" y="122" text-anchor="middle" style="font-size:13px">one box, two names</text><rect class="dg-cell-a" x="455" y="66" width="50" height="38" rx="3"/><text class="dg-t-strong" x="480.0" y="54" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">s</text><circle class="dg-head-a" cx="480" cy="85" r="4.5"/><rect class="dg-cell-c" x="555" y="64" width="76" height="42" rx="5"/><text class="dg-t-c" x="593" y="85" text-anchor="middle" style="font-size:14px">object</text></svg><figcaption>A C++ reference and a Java reference share a name, but the Java one behaves much more like a C++ pointer.</figcaption></figure>

**Trace:** with `int x = 1, y = 7; int &r = x;`, the line `r = y;` does **not** make `r` refer to `y`. It copies 7 into `x`. A reference is another name for the same variable, for its whole life.

## 4. Parameter passing

**C++** offers both: pass by value (`void f(Widget w)`, a copy), by reference (`void f(Widget &w)`), or by const reference (`void f(const Widget &w)`, no copy and no modification).

**Java is always pass-by-value.** For objects, the **value passed is the reference**, so:

```java
// sb is a copy of the caller's reference.
// Both point to the same object.
void change(StringBuilder sb) {

    // Changes the shared object, so the caller sees it
    sb.append(" world");

    // Points only the local copy at a new object.
    // The caller does not notice.
    sb = new StringBuilder("new");
}

// Calling it
StringBuilder s = new StringBuilder("hello");
change(s);
System.out.println(s);    // prints hello world
```

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,717px)" class="dg" viewBox="0 0 640 205" role="img" aria-labelledby="oop-passing-t"><title id="oop-passing-t">append changes the shared object; reassigning sb only moves the local copy of the reference.</title><defs><marker id="ah-oop-passing" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-passing-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-passing-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line-a" x1="78" y1="64" x2="173" y2="64" marker-end="url(#ah-oop-passing-a)"/><line class="dg-line-a" x1="403" y1="64" x2="498" y2="64" marker-end="url(#ah-oop-passing-a)"/><line class="dg-line-b" x1="78" y1="144" x2="200" y2="85" marker-end="url(#ah-oop-passing-b)"/><line class="dg-line-b" x1="403" y1="144" x2="498" y2="144" marker-end="url(#ah-oop-passing-b)"/><text class="dg-t-strong" x="155" y="14" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:12.5px">after sb.append(" world")</text><text class="dg-t-strong" x="45" y="56" text-anchor="end" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">s</text><text class="dg-t-muted" x="45" y="74" text-anchor="end" style="font-size:11.5px">caller</text><rect class="dg-cell-a" x="55" y="45" width="46" height="38" rx="3"/><circle class="dg-head-a" cx="78" cy="64" r="4.5"/><text class="dg-t-strong" x="45" y="136" text-anchor="end" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">sb</text><text class="dg-t-muted" x="45" y="154" text-anchor="end" style="font-size:11.5px">method</text><rect class="dg-cell-b" x="55" y="125" width="46" height="38" rx="3"/><circle class="dg-head-b" cx="78" cy="144" r="4.5"/><rect class="dg-cell-c" x="175" y="45" width="130" height="38" rx="5"/><text class="dg-t-c" x="240" y="64" text-anchor="middle" style="font-size:14px">hello world</text><text class="dg-t-strong" x="480" y="14" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:12.5px">after sb = new StringBuilder("new")</text><text class="dg-t-strong" x="370" y="56" text-anchor="end" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">s</text><text class="dg-t-muted" x="370" y="74" text-anchor="end" style="font-size:11.5px">caller</text><rect class="dg-cell-a" x="380" y="45" width="46" height="38" rx="3"/><circle class="dg-head-a" cx="403" cy="64" r="4.5"/><text class="dg-t-strong" x="370" y="136" text-anchor="end" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">sb</text><text class="dg-t-muted" x="370" y="154" text-anchor="end" style="font-size:11.5px">method</text><rect class="dg-cell-b" x="380" y="125" width="46" height="38" rx="3"/><circle class="dg-head-b" cx="403" cy="144" r="4.5"/><rect class="dg-cell-c" x="500" y="45" width="130" height="38" rx="5"/><text class="dg-t-c" x="565" y="64" text-anchor="middle" style="font-size:14px">hello world</text><rect class="dg-cell" x="500" y="125" width="130" height="38" rx="5"/><text x="565" y="144" text-anchor="middle" style="font-size:14px">new</text><text class="dg-t-c" x="155" y="190" text-anchor="middle" style="font-size:14px">the caller sees the change</text><text class="dg-t-muted" x="480" y="190" text-anchor="middle" style="font-size:14px">the caller sees nothing</text></svg><figcaption>Two arrows to one object, then the method turns its own arrow away. The caller&#x27;s arrow never moves.</figcaption></figure>

**An everyday picture:** the reference is a house key. Java gives the method a **copy of the key**. With it, the method can go in and move the furniture, and you will see that. If it swaps its copy for the key to another house, your key still opens yours.

That's why a Java method can change an object's contents but cannot make the caller's variable refer to a different object, and why a `swap(a, b)` method that reassigns its parameters doesn't work in Java.

## 5. A small program in both

```cpp
// C++
#include <iostream>
#include <vector>
using namespace std;

int main() {
    vector<int> nums = {3, 1, 2};
    int sum = 0;
    for (int n : nums) sum += n;
    cout << "Sum: " << sum << endl;
}
```

```java
// Java
import java.util.List;

// Everything must be inside a class
public class Main {

    // The program starts here
    public static void main(String[] args) {

        // List<Integer>, not List<int>: generics need wrapper types
        List<Integer> nums = List.of(3, 1, 2);

        // For each number n in the list, add it to sum
        int sum = 0;
        for (int n : nums) {
            sum += n;
        }

        System.out.println("Sum: " + sum);    // prints Sum: 6
    }
}
```

## Summary

- C++ compiles to native code; Java compiles to bytecode for the JVM.
- C++ manages memory manually (or with RAII and smart pointers); Java uses garbage collection.
- C++ has pointers with arithmetic and references; Java has references only.
- C++ allows multiple inheritance and operator overloading; Java allows neither for classes, and makes methods virtual by default.
- Java passes everything by value, including copies of object references.

## Check yourself

<details>
<summary>Why is Java described as platform independent?</summary>

It compiles to bytecode, not machine code. Any platform with a Java Virtual Machine can run the same bytecode.
</details>

<details>
<summary>Can a Java method swap two Integer variables of its caller?</summary>

No. It receives copies of the references; reassigning them inside the method has no effect on the caller's variables (and `Integer` objects are immutable anyway).
</details>

<details>
<summary>What does a C++ unique_ptr do?</summary>

It owns a heap object exclusively and deletes it automatically when the `unique_ptr` goes out of scope, so the memory cannot leak. It can be moved but not copied.
</details>
