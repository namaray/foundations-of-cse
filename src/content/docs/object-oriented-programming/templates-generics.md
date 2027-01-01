---
title: Templates and Generics
description: Generic programming, C++ function and class templates, template specialisation, Java generics with bounded types and wildcards, type erasure, and an overview of the C++ STL and Java Collections.
sidebar:
  label: "8. Templates and generics"
  order: 8
lesson:
  module: Language features
  prerequisites:
    - label: Polymorphism
      link: /object-oriented-programming/polymorphism/
  outcomes:
    - Write function and class templates in C++ and generic classes in Java
    - Explain bounded type parameters and wildcards
    - Compare C++ templates with Java generics
    - Choose an appropriate container from the STL or Java Collections
  keyIdea: >-
    Generic programming writes code once and uses it with many types. **C++ templates** generate a separate version of the code for each type used. **Java generics** check types at compile time, then **erase** them, so one version runs for all reference types. The standard containers (STL, Java Collections) are built this way.
---

## 1. Why generics?

Without generics you either write `maxInt`, `maxDouble`, `maxString` and so on, or store everything as a general type (`Object` in Java, `void *` in C) and cast, losing type safety. Generics give one piece of code that works for any suitable type, with the compiler still checking types.

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,672px)" class="dg" viewBox="0 0 600 175" role="img" aria-labelledby="oop-generic-idea-t"><title id="oop-generic-idea-t">Three almost identical functions become one template.</title><defs><marker id="ah-oop-generic-idea" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-generic-idea-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-generic-idea-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line" x1="210" y1="50" x2="358" y2="96" marker-end="url(#ah-oop-generic-idea)"/><line class="dg-line" x1="210" y1="96" x2="358" y2="96" marker-end="url(#ah-oop-generic-idea)"/><line class="dg-line" x1="210" y1="142" x2="358" y2="96" marker-end="url(#ah-oop-generic-idea)"/><text class="dg-t-strong" x="110" y="14" text-anchor="middle" style="font-size:14px">without</text><text class="dg-t-strong" x="465" y="14" text-anchor="middle" style="font-size:14px">with a template</text><rect class="dg-cell-b" x="10" y="32" width="200" height="36" rx="5"/><text class="dg-t-b" x="110.0" y="50.0" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">max(int, int)</text><rect class="dg-cell-b" x="10" y="78" width="200" height="36" rx="5"/><text class="dg-t-b" x="110.0" y="96.0" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">max(double, double)</text><rect class="dg-cell-b" x="10" y="124" width="200" height="36" rx="5"/><text class="dg-t-b" x="110.0" y="142.0" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">max(string, string)</text><rect class="dg-cell-c" x="360" y="74" width="210" height="44" rx="5"/><text class="dg-t-c" x="465.0" y="96.0" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:14px">maximum(T, T)</text><text class="dg-t-muted" x="465" y="138" text-anchor="middle" style="font-size:13px">one definition to test and fix</text></svg><figcaption>The three functions differ only in the type, so the type becomes a parameter, T.</figcaption></figure>

**An everyday picture:** a cookie cutter. The shape is designed once, and you choose the dough later. `T` is the dough.

## 2. C++ templates

**Function template:**

```cpp
template <typename T>
T maximum(T a, T b) {
    return (a > b) ? a : b;
}

maximum(3, 7);            // T deduced as int: 7
maximum(2.5, 1.5);        // T = double: 2.5
maximum<string>("ab", "cd");   // T = string: "cd"
```

**Two details in those calls:**

- `maximum(3, 2.5)` does not compile: `T` cannot be `int` and `double` at once. Write `maximum<double>(3, 2.5)`.
- `<string>` is written out because `"ab"` alone is a `const char *`. Without it, the function would compare two **addresses**, not the letters.

**Class template:**

```cpp
template <typename T>
class Stack {
    vector<T> items;
public:
    void push(const T &x) { items.push_back(x); }
    T pop() { T top = items.back(); items.pop_back(); return top; }
    bool empty() const { return items.empty(); }
};

Stack<int> s;           // a stack of ints
s.push(10);
Stack<string> names;    // a separate stack of strings
```

- The compiler **instantiates** a separate version of the code for each type actually used (`Stack<int>`, `Stack<string>`). That makes templates fast (no casts, full optimisation), but can enlarge the program and slow compilation.
- Templates are usually defined entirely in **header files**, since the compiler needs the full definition to instantiate them.
- **Specialisation** provides a custom version for a particular type: `template <> class Stack<bool> { ... };`.
- Non-type parameters are allowed too: `template <typename T, int N> class Array { T data[N]; };`.

## 3. Java generics

```java
// T stands for a type that is chosen later
class Box<T> {
    private T value;

    void set(T v) {
        value = v;
    }

    T get() {
        return value;
    }
}

// Here T becomes String. The empty <> means "work it out yourself".
Box<String> b = new Box<>();
b.set("hello");
String s = b.get();    // no cast needed

// b.set(42);          // compile error: 42 is not a String
```

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,694px)" class="dg" viewBox="0 0 620 185" role="img" aria-labelledby="oop-boxsafe-t"><title id="oop-boxsafe-t">A box of Object fails at run time; Box&lt;String&gt; refuses the wrong value at compile time.</title><defs><marker id="ah-oop-boxsafe" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-boxsafe-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-boxsafe-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line" x1="145" y1="51" x2="218" y2="51" marker-end="url(#ah-oop-boxsafe)"/><line class="dg-line" x1="350" y1="51" x2="413" y2="51" marker-end="url(#ah-oop-boxsafe)"/><line class="dg-line" x1="145" y1="131" x2="218" y2="131" marker-end="url(#ah-oop-boxsafe)"/><line class="dg-line" x1="350" y1="131" x2="413" y2="131" marker-end="url(#ah-oop-boxsafe)" stroke-dasharray="5 4"/><rect class="dg-cell-a" x="5" y="30" width="140" height="42" rx="5"/><text class="dg-t-a" x="75.0" y="51.0" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">box of Object</text><text class="dg-t-muted" x="181" y="38" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:11.5px">set(42)</text><rect class="dg-cell" x="220" y="30" width="130" height="42" rx="5"/><text x="285" y="51" text-anchor="middle" style="font-size:14px">accepts 42</text><rect class="dg-cell-b" x="415" y="30" width="150" height="42" rx="5"/><text class="dg-t-b" x="490.0" y="51.0" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">(String) get()</text><text class="dg-t-b" x="490" y="87" text-anchor="middle" style="font-size:13px">crash while running</text><rect class="dg-cell-a" x="5" y="110" width="140" height="42" rx="5"/><text class="dg-t-a" x="75.0" y="131.0" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">Box&lt;String></text><text class="dg-t-muted" x="181" y="118" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:11.5px">set(42)</text><rect class="dg-cell-c" x="220" y="110" width="130" height="42" rx="5"/><text class="dg-t-c" x="285" y="131" text-anchor="middle" style="font-size:14px">refuses 42</text><rect class="dg-cell-c" x="415" y="110" width="150" height="42" rx="5"/><text class="dg-t-c" x="490.0" y="131.0" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">get()</text><text class="dg-t-c" x="490" y="167" text-anchor="middle" style="font-size:13px">always a String</text><text class="dg-t-c" x="285" y="167" text-anchor="middle" style="font-size:13px">error while compiling</text><text class="dg-t-muted" x="285" y="87" text-anchor="middle" style="font-size:13px">no complaint yet</text></svg><figcaption>The mistake is the same in both rows. Generics only move the moment you find out, from your users&#x27; screen to your own.</figcaption></figure>

**What generics save you from:** a box that stores `Object` accepts 42 and only fails later, when somebody casts it to `String` and gets a `ClassCastException` while the program runs. `Box<String>` refuses 42 at compile time, on the line with the mistake.

**Generic method:**

```java
// T can be any type whose objects can be compared with each other
static <T extends Comparable<T>> T max(T a, T b) {

    // compareTo gives a positive number when a is larger than b
    if (a.compareTo(b) > 0) {
        return a;
    }
    return b;
}
```

**Bounded type parameters:** `<T extends Number>` accepts only `Number` and its subclasses, so the code can call `Number`'s methods on `T`.

**Wildcards:**

| Syntax | Means | Use |
|---|---|---|
| `List<?>` | a list of some unknown type | Read elements as `Object` |
| `List<? extends Number>` | a list of `Number` or a subtype | **Read** numbers from it (a producer) |
| `List<? super Integer>` | a list of `Integer` or a supertype | **Add** integers to it (a consumer) |

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,694px)" class="dg" viewBox="0 0 620 215" role="img" aria-labelledby="oop-pecs-t"><title id="oop-pecs-t">? extends Number covers Number and its subtypes; ? super Integer covers Integer and its supertypes.</title><defs><marker id="ah-oop-pecs" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-pecs-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-pecs-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line" x1="310" y1="48" x2="310" y2="84"/><line class="dg-line" x1="310" y1="122" x2="220" y2="160"/><line class="dg-line" x1="310" y1="122" x2="400" y2="160"/><path class="dg-line-b" d="M150,200 H136 V8 H150"/><path class="dg-line-a" d="M470,200 H484 V82 H470"/><rect class="dg-cell-b" x="250" y="10" width="120" height="38" rx="5"/><text class="dg-t-b" x="310" y="29" text-anchor="middle">Object</text><rect class="dg-cell-c" x="250" y="84" width="120" height="38" rx="5"/><text class="dg-t-c" x="310" y="103" text-anchor="middle">Number</text><rect class="dg-cell-c" x="160" y="160" width="120" height="38" rx="5"/><text class="dg-t-c" x="220" y="179" text-anchor="middle">Integer</text><rect class="dg-cell-a" x="340" y="160" width="120" height="38" rx="5"/><text class="dg-t-a" x="400" y="179" text-anchor="middle">Double</text><text class="dg-t-b" x="126" y="86" text-anchor="end" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">? super</text><text class="dg-t-b" x="126" y="104" text-anchor="end" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">Integer</text><text class="dg-t-muted" x="126" y="124" text-anchor="end" style="font-size:12.5px">safe to add</text><text class="dg-t-a" x="494" y="122" text-anchor="start" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">? extends</text><text class="dg-t-a" x="494" y="140" text-anchor="start" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">Number</text><text class="dg-t-muted" x="494" y="160" style="font-size:12.5px">safe to read</text></svg><ul class="dg-legend"><li><span class="dg-swatch a"></span>extends only</li><li><span class="dg-swatch b"></span>super only</li><li><span class="dg-swatch c"></span>both</li></ul><figcaption>extends looks down the tree from Number, super looks up from Integer. Double is allowed only by the first, Object only by the second.</figcaption></figure>

Memory aid: **PECS**, "producer extends, consumer super".

**Why can't you add to a `List<? extends Number>`?** It might really be a `List<Double>`, and then adding an `Integer` would be wrong. Reading is safe, because whatever comes out is some kind of `Number`. With `? super Integer` it is the other way round: an `Integer` always fits, but what you read is only known to be an `Object`.

**Generics are not covariant:** a `List<Integer>` is **not** a `List<Number>`, even though `Integer` is a `Number`. Otherwise you could add a `Double` to a list of integers through the `List<Number>` reference.

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,694px)" class="dg" viewBox="0 0 620 180" role="img" aria-labelledby="oop-invariant-t"><title id="oop-invariant-t">If a List&lt;Number&gt; variable could refer to a List&lt;Integer&gt;, a Double could be added to it.</title><defs><marker id="ah-oop-invariant" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-invariant-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-invariant-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line-a" x1="155" y1="53" x2="243" y2="70" marker-end="url(#ah-oop-invariant-a)"/><line class="dg-line-b" x1="155" y1="121" x2="243" y2="88" marker-end="url(#ah-oop-invariant-b)" stroke-dasharray="5 4"/><text class="dg-t-muted" x="75" y="14" text-anchor="middle" style="font-size:13px">two variables</text><text class="dg-t-muted" x="330" y="14" text-anchor="middle" style="font-size:13px">one list</text><rect class="dg-cell-a" x="5" y="34" width="150" height="38" rx="5"/><text class="dg-t-a" x="80.0" y="53.0" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">List&lt;Integer> a</text><rect class="dg-cell-b" x="5" y="102" width="150" height="38" rx="5"/><text class="dg-t-b" x="80.0" y="121.0" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">List&lt;Number> b</text><rect class="dg-cell-a" x="245" y="60" width="56" height="38" rx="3"/><text class="dg-t-a" x="273" y="79" text-anchor="middle">1</text><rect class="dg-cell-a" x="303" y="60" width="56" height="38" rx="3"/><text class="dg-t-a" x="331" y="79" text-anchor="middle">2</text><rect class="dg-cell-b" x="361" y="60" width="56" height="38" rx="3"/><text class="dg-t-b" x="389" y="79" text-anchor="middle">2.5</text><text class="dg-t-b" x="200" y="150" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">b.add(2.5)</text><text x="440" y="70" style="font-size:13px">a is promised only integers,</text><text class="dg-t-b" x="440" y="89" style="font-size:13px">but now holds 2.5</text><text class="dg-t-strong" x="440" y="150" style="font-size:14px">so Java forbids b = a</text></svg><figcaption>What would happen if the dashed arrow were allowed. The compiler stops it at the assignment, before any harm is done.</figcaption></figure>

**Primitives are not allowed** as type arguments: use the wrapper classes (`List<Integer>`, not `List<int>`); Java converts automatically (**autoboxing**).

**Boxing trap:** with `Integer a = 1000, b = 1000;`, `a == b` is normally **false**, because `==` compares two separate objects. With 127 it is true, because Java reuses small `Integer` objects (−128 to 127). Always use `equals`.

### Type erasure

Java removes generic type information after compiling: `Box<String>` and `Box<Integer>` are both just `Box` at run time, with casts inserted by the compiler. Consequences:

- You cannot write `new T()`, `new T[10]`, or `instanceof Box<String>`.
- Only one copy of the code exists for all types.
- It kept compatibility with pre-generics Java code.

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,672px)" class="dg" viewBox="0 0 600 125" role="img" aria-labelledby="oop-erasure-t"><title id="oop-erasure-t">The source says Box&lt;String&gt;; after compiling it is Box with a cast.</title><defs><marker id="ah-oop-erasure" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-erasure-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-erasure-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line" x1="260" y1="50" x2="328" y2="50" marker-end="url(#ah-oop-erasure)"/><line class="dg-line" x1="260" y1="96" x2="328" y2="96" marker-end="url(#ah-oop-erasure)"/><text class="dg-t-strong" x="140" y="14" text-anchor="middle" style="font-size:14px">what you write</text><text class="dg-t-strong" x="460" y="14" text-anchor="middle" style="font-size:14px">what runs</text><rect class="dg-cell-a" x="10" y="32" width="250" height="36" rx="5"/><text class="dg-t-a" x="135.0" y="50.0" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">Box&lt;String> b</text><rect class="dg-cell-c" x="330" y="32" width="260" height="36" rx="5"/><text class="dg-t-c" x="460.0" y="50.0" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">Box b</text><rect class="dg-cell-a" x="10" y="78" width="250" height="36" rx="5"/><text class="dg-t-a" x="135.0" y="96.0" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">String s = b.get()</text><rect class="dg-cell-c" x="330" y="78" width="260" height="36" rx="5"/><text class="dg-t-c" x="460.0" y="96.0" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">String s = (String) b.get()</text></svg><figcaption>The compiler checks the types, then removes them and writes the casts for you. At run time nobody remembers that it was a box of strings.</figcaption></figure>

You can see erasure for yourself: `new ArrayList<String>().getClass() == new ArrayList<Integer>().getClass()` is `true`. For the same reason, a class cannot have both `f(List<String>)` and `f(List<Integer>)`: after erasure they are the same method.

## 4. C++ templates vs Java generics

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,694px)" class="dg" viewBox="0 0 620 190" role="img" aria-labelledby="oop-instantiate-t"><title id="oop-instantiate-t">C++ creates one copy of the code per type; Java keeps one copy for all types.</title><defs><marker id="ah-oop-instantiate" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-instantiate-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-instantiate-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line" x1="147" y1="70" x2="73" y2="110" marker-end="url(#ah-oop-instantiate)"/><line class="dg-line" x1="147" y1="70" x2="223" y2="110" marker-end="url(#ah-oop-instantiate)"/><line class="dg-line" x1="472" y1="70" x2="472" y2="110" marker-end="url(#ah-oop-instantiate)"/><text class="dg-t-strong" x="147" y="14" text-anchor="middle">C++ templates</text><rect class="dg-cell-a" x="77" y="32" width="140" height="38" rx="5"/><text class="dg-t-a" x="147.0" y="51.0" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">Stack&lt;T></text><rect class="dg-cell-c" x="5" y="112" width="135" height="38" rx="5"/><text class="dg-t-c" x="72.5" y="131.0" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">Stack&lt;int></text><rect class="dg-cell-c" x="155" y="112" width="135" height="38" rx="5"/><text class="dg-t-c" x="222.5" y="131.0" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">Stack&lt;string></text><text class="dg-t-muted" x="147" y="174" text-anchor="middle" style="font-size:13px">one compiled copy per type</text><text class="dg-t-strong" x="472" y="14" text-anchor="middle">Java generics</text><rect class="dg-cell-a" x="402" y="32" width="140" height="38" rx="5"/><text class="dg-t-a" x="472.0" y="51.0" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">Box&lt;T></text><rect class="dg-cell-c" x="402" y="112" width="140" height="38" rx="5"/><text class="dg-t-c" x="472.0" y="131.0" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">Box</text><text class="dg-t-muted" x="472" y="174" text-anchor="middle" style="font-size:13px">one compiled copy for all</text></svg><figcaption>Most rows of the table below follow from this picture: speed, primitive types and run-time type information.</figcaption></figure>

| | C++ templates | Java generics |
|---|---|---|
| Implementation | A separate copy per type (instantiation) | One copy; types erased |
| Primitive types | Yes (`vector<int>`) | No (wrappers only) |
| Type information at run time | Yes | No |
| Constraints on the type | Implicit (it must support the operations used), or C++20 **concepts** | Explicit bounds (`extends`) |
| Error messages | Can be long and confusing | Usually clear |
| Performance | No overhead | Casts and boxing overhead |

## 5. Standard containers

| Need | C++ STL | Java Collections |
|---|---|---|
| Resizable array | `vector` | `ArrayList` |
| Linked list | `list` | `LinkedList` |
| Stack | `stack` | `ArrayDeque` (or `Stack`) |
| Queue | `queue` | `ArrayDeque`, `LinkedList` |
| Priority queue (heap) | `priority_queue` | `PriorityQueue` |
| Sorted set / map (balanced tree) | `set`, `map` | `TreeSet`, `TreeMap` |
| Hash set / map | `unordered_set`, `unordered_map` | `HashSet`, `HashMap` |

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,717px)" class="dg" viewBox="0 0 640 255" role="img" aria-labelledby="oop-containers-t"><title id="oop-containers-t">Which container to choose for five common needs.</title><defs><marker id="ah-oop-containers" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-containers-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-containers-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line" x1="225" y1="46" x2="258" y2="46" marker-end="url(#ah-oop-containers)"/><line class="dg-line" x1="225" y1="91" x2="258" y2="91" marker-end="url(#ah-oop-containers)"/><line class="dg-line" x1="225" y1="136" x2="258" y2="136" marker-end="url(#ah-oop-containers)"/><line class="dg-line" x1="225" y1="181" x2="258" y2="181" marker-end="url(#ah-oop-containers)"/><line class="dg-line" x1="225" y1="226" x2="258" y2="226" marker-end="url(#ah-oop-containers)"/><text class="dg-t-muted" x="130" y="12" text-anchor="middle" style="font-size:13px">what you need</text><text class="dg-t-muted" x="385" y="12" text-anchor="middle" style="font-size:13px">C++ / Java</text><text class="dg-t-muted" x="580" y="12" text-anchor="middle" style="font-size:13px">main cost</text><rect class="dg-cell-a" x="5" y="28" width="220" height="36" rx="5"/><text class="dg-t-a" x="115" y="46" text-anchor="middle" style="font-size:13.5px">the element at position i</text><rect class="dg-cell-c" x="260" y="28" width="250" height="36" rx="5"/><text class="dg-t-c" x="385" y="46" text-anchor="middle" style="font-size:13.5px">vector / ArrayList</text><text x="580" y="46" text-anchor="middle" style="font-size:13.5px">O(1)</text><rect class="dg-cell-a" x="5" y="73" width="220" height="36" rx="5"/><text class="dg-t-a" x="115" y="91" text-anchor="middle" style="font-size:13.5px">find by key, any order</text><rect class="dg-cell-c" x="260" y="73" width="250" height="36" rx="5"/><text class="dg-t-c" x="385" y="91" text-anchor="middle" style="font-size:13.5px">unordered_map / HashMap</text><text x="580" y="91" text-anchor="middle" style="font-size:13.5px">O(1) average</text><rect class="dg-cell-a" x="5" y="118" width="220" height="36" rx="5"/><text class="dg-t-a" x="115" y="136" text-anchor="middle" style="font-size:13.5px">find by key, in sorted order</text><rect class="dg-cell-c" x="260" y="118" width="250" height="36" rx="5"/><text class="dg-t-c" x="385" y="136" text-anchor="middle" style="font-size:13.5px">map / TreeMap</text><text x="580" y="136" text-anchor="middle" style="font-size:13.5px">O(log n)</text><rect class="dg-cell-a" x="5" y="163" width="220" height="36" rx="5"/><text class="dg-t-a" x="115" y="181" text-anchor="middle" style="font-size:13.5px">always the first in priority</text><rect class="dg-cell-c" x="260" y="163" width="250" height="36" rx="5"/><text class="dg-t-c" x="385" y="181" text-anchor="middle" style="font-size:13.5px">priority_queue / PriorityQueue</text><text x="580" y="181" text-anchor="middle" style="font-size:13.5px">O(log n)</text><rect class="dg-cell-a" x="5" y="208" width="220" height="36" rx="5"/><text class="dg-t-a" x="115" y="226" text-anchor="middle" style="font-size:13.5px">add and remove at both ends</text><rect class="dg-cell-c" x="260" y="208" width="250" height="36" rx="5"/><text class="dg-t-c" x="385" y="226" text-anchor="middle" style="font-size:13.5px">deque / ArrayDeque</text><text x="580" y="226" text-anchor="middle" style="font-size:13.5px">O(1)</text></svg><figcaption>Start from what you need to do most often, not from the container you know best.</figcaption></figure>

**Not sure which to pick?** Start with `vector` or `ArrayList`. Change only when you have a reason: looking things up by key, keeping them sorted, or always taking the smallest first.

The C++ STL has three parts: **containers**, **iterators** (a uniform way to step through any container) and **algorithms** (`sort`, `find`, `binary_search`, …) that work through iterators. The underlying data structures and their costs are covered in [Data Structures](/data-structures/cheat-sheet/).

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,694px)" class="dg" viewBox="0 0 620 120" role="img" aria-labelledby="oop-stl-t"><title id="oop-stl-t">Algorithms reach containers through iterators.</title><defs><marker id="ah-oop-stl" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-stl-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-stl-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line" x1="175" y1="61" x2="223" y2="61" marker-end="url(#ah-oop-stl)"/><line class="dg-line" x1="395" y1="61" x2="443" y2="61" marker-end="url(#ah-oop-stl)"/><rect class="dg-cell-a" x="5" y="30" width="170" height="62" rx="5"/><text class="dg-t-a" x="90" y="50" text-anchor="middle">algorithms</text><text class="dg-t-a" x="90" y="73" text-anchor="middle" style="font-size:13px">sort, find</text><rect class="dg-cell-b" x="225" y="30" width="170" height="62" rx="5"/><text class="dg-t-b" x="310" y="50" text-anchor="middle">iterators</text><text class="dg-t-b" x="310" y="73" text-anchor="middle" style="font-size:13px">begin(), end()</text><rect class="dg-cell-c" x="445" y="30" width="170" height="62" rx="5"/><text class="dg-t-c" x="530" y="50" text-anchor="middle">containers</text><text class="dg-t-c" x="530" y="73" text-anchor="middle" style="font-size:13px">vector, list, map</text><text class="dg-t-muted" x="310" y="12" text-anchor="middle" style="font-size:13px">the common language</text></svg><figcaption>One find works with a vector, a list or a set, because it only ever talks to iterators. (sort is pickier: it needs iterators that can jump, as vector&#x27;s do.)</figcaption></figure>

## Summary

- Generics let one piece of code work for many types while keeping compile-time type checks.
- C++ templates generate code per type: fast, work with primitives, defined in headers.
- Java generics are checked at compile time and erased at run time; they need wrapper types and are not covariant.
- Bounded types (`extends`) and wildcards (`? extends` to read, `? super` to write) control what types are allowed.
- STL containers, iterators and algorithms, and the Java Collections Framework, are built on generics.

## Check yourself

<details>
<summary>Why can't you create a List&lt;int&gt; in Java?</summary>

Java generics work only with reference types, because of type erasure (everything becomes `Object` internally). Use `List<Integer>`; autoboxing converts between `int` and `Integer`.
</details>

<details>
<summary>Is List&lt;String&gt; a subtype of List&lt;Object&gt;?</summary>

No. Generics are invariant; otherwise you could add any object to a list meant to hold only strings. `List<? extends Object>` (or `List<?>`) accepts both.
</details>

<details>
<summary>Why are C++ templates usually written in header files?</summary>

The compiler needs the full template definition wherever the template is used, so it can generate code for the specific types used there.
</details>
