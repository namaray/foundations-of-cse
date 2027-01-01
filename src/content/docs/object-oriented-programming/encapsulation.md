---
title: Encapsulation and Information Hiding
description: Bundling data with behaviour, private fields with getters and setters, validating invariants, immutable classes, friend functions in C++, and packages in Java.
sidebar:
  label: "3. Encapsulation"
  order: 3
lesson:
  module: Core ideas
  prerequisites:
    - label: Classes and constructors
      link: /object-oriented-programming/classes-objects/
  outcomes:
    - Explain why fields should be private
    - Write getters and setters that protect a class's invariants
    - Design an immutable class
    - Explain what C++ friend functions are and when they break encapsulation
  keyIdea: >-
    Encapsulation keeps an object's data **private** and lets the outside world change it only through methods that enforce the rules, so the object can never be put in an invalid state. It also lets the internal representation change without breaking any code that uses the class.
---

## 1. Why hide data?

Compare a class with public fields:

```java
class Account {
    public double balance;    // anyone can change this
}

// Somewhere else in the program
Account acct = new Account();
acct.balance = -1000;    // nothing stops an invalid state
```

with an encapsulated one:

```java
class Account {

    // Hidden: can only be changed by the methods below
    private double balance;

    public void deposit(double amount) {
        // Check first ...
        if (amount <= 0) {
            throw new IllegalArgumentException(
                "Deposit must be positive");
        }
        // ... change second
        balance += amount;
    }

    public void withdraw(double amount) {
        // Rule 1: no negative or zero withdrawals
        if (amount <= 0) {
            throw new IllegalArgumentException(
                "Withdrawal must be positive");
        }
        // Rule 2: you cannot take out more than you have
        if (amount > balance) {
            throw new IllegalStateException("Insufficient funds");
        }
        balance -= amount;
    }

    // Lets others read the balance, but not change it
    public double getBalance() {
        return balance;
    }
}
```

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,717px)" class="dg" viewBox="0 0 640 195" role="img" aria-labelledby="oop-guard-t"><title id="oop-guard-t">Calls go through checks in the public methods; direct access to balance does not compile.</title><defs><marker id="ah-oop-guard" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-guard-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-guard-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><rect class="dg-cell" x="300" y="5" width="335" height="185" rx="10"/><line class="dg-line-a" x1="170" y1="40" x2="318" y2="40" marker-end="url(#ah-oop-guard-a)"/><line class="dg-line-a" x1="170" y1="98" x2="318" y2="98" marker-end="url(#ah-oop-guard-a)"/><line class="dg-line-b" x1="170" y1="156" x2="298" y2="156" marker-end="url(#ah-oop-guard-b)" stroke-dasharray="5 4"/><line class="dg-line-a" x1="430" y1="40" x2="518" y2="40" marker-end="url(#ah-oop-guard-a)"/><text class="dg-t-muted" x="595" y="176" text-anchor="middle" style="font-size:13px">Account</text><rect class="dg-cell" x="5" y="22" width="165" height="36" rx="5"/><text class="" x="87" y="40" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">deposit(200)</text><rect class="dg-cell" x="5" y="80" width="165" height="36" rx="5"/><text class="" x="87" y="98" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">withdraw(900)</text><rect class="dg-cell" x="5" y="138" width="165" height="36" rx="5"/><text class="" x="87" y="156" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">balance = -1000</text><rect class="dg-cell-a" x="320" y="22" width="110" height="36" rx="5"/><text class="dg-t-a" x="375" y="40" text-anchor="middle" style="font-size:14px">200 &gt; 0 ?</text><rect class="dg-cell-a" x="320" y="80" width="110" height="36" rx="5"/><text class="dg-t-a" x="375" y="98" text-anchor="middle" style="font-size:14px">900 ≤ 700 ?</text><text class="dg-t-a" x="472" y="28" text-anchor="middle" style="font-size:13px">yes</text><rect class="dg-cell-c" x="520" y="18" width="105" height="44" rx="5"/><text class="dg-t-c" x="572.5" y="40" text-anchor="middle" style="font-size:14px">500 → 700</text><text class="dg-t-b" x="445" y="98" style="font-size:14px">no: exception</text><text class="dg-t-b" x="315" y="156" style="font-size:14px">private: does not compile</text></svg><figcaption>Three attempts by outside code, tried from top to bottom. The methods are the only doors, and each door has a guard.</figcaption></figure>

**Trace**, starting with a balance of 500:

| Outside code writes | What happens | Balance |
|---|---|---|
| `acct.deposit(200)` | 200 > 0, so it is added | 700 |
| `acct.withdraw(900)` | 900 > 700, so it throws before changing anything | 700 |
| `acct.withdraw(-50)` | Refused too. Without the first check, "withdrawing" −50 would **add** 50 | 700 |
| `acct.balance = -1000` | Does not compile: `balance` is private | 700 |

Notice the order inside each method: **check first, change second**. If a check fails, the object is still valid.

Now every change goes through code that checks the rules. Benefits:

- **Validity:** the class guarantees its **invariants** (rules that must always hold, such as "balance is never negative").
- **Flexibility:** the internal representation can change (store balance in paisa as a `long`, say) without changing any code outside the class.
- **Easier debugging:** if the balance is wrong, only the class's own methods could have changed it.
- **Controlled access:** read-only or write-only properties are possible.

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,694px)" class="dg" viewBox="0 0 620 190" role="img" aria-labelledby="oop-repr-t"><title id="oop-repr-t">The inside changes from a double in taka to a long in paisa, while the public methods stay the same.</title><defs><marker id="ah-oop-repr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-repr-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-repr-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line" x1="125" y1="94" x2="213" y2="66" marker-end="url(#ah-oop-repr)"/><line class="dg-line" x1="125" y1="94" x2="213" y2="122" marker-end="url(#ah-oop-repr)"/><line class="dg-line" x1="355" y1="66" x2="448" y2="66" marker-end="url(#ah-oop-repr)" stroke-dasharray="5 4"/><line class="dg-line-a" x1="355" y1="122" x2="448" y2="131" marker-end="url(#ah-oop-repr-a)"/><rect class="dg-cell" x="5" y="70" width="120" height="48" rx="5"/><text x="65" y="94" text-anchor="middle" style="font-size:14px">outside code</text><rect class="dg-cell-c" x="215" y="48" width="140" height="36" rx="5"/><text class="dg-t-c" x="285" y="66" text-anchor="middle" style="font-size:14px">deposit()</text><rect class="dg-cell-c" x="215" y="104" width="140" height="36" rx="5"/><text class="dg-t-c" x="285" y="122" text-anchor="middle" style="font-size:14px">getBalance()</text><text class="dg-t-c" x="285" y="24" text-anchor="middle" style="font-size:14px">stays the same</text><text class="dg-t-strong" x="530" y="24" text-anchor="middle" style="font-size:14px">free to change</text><rect class="dg-cell-dim" x="450" y="48" width="160" height="34" rx="5"/><text class="dg-t-muted" x="530" y="65" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">double taka</text><text class="dg-t-muted" x="530" y="96" text-anchor="middle" style="font-size:12.5px">before: 500.75</text><rect class="dg-cell-a" x="450" y="114" width="160" height="34" rx="5"/><text class="dg-t-a" x="530" y="131" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">long paisa</text><text class="dg-t-muted" x="530" y="162" text-anchor="middle" style="font-size:12.5px">after: 50075</text></svg><figcaption>Outside code talks only to the methods, so it never notices that the balance is now stored as a whole number of paisa.</figcaption></figure>

**An everyday picture:** an ATM. You cannot reach into the cash box. You press buttons, and the machine checks your PIN and balance before any money moves. Private fields are the cash box, public methods are the buttons.

## 2. Getters and setters

```java
class Student {
    private String name;
    private double cgpa;

    // name has a getter but no setter, so it is read-only
    public String getName() {
        return name;
    }

    public double getCgpa() {
        return cgpa;
    }

    // The setter refuses values that make no sense
    public void setCgpa(double cgpa) {
        if (cgpa < 0 || cgpa > 4) {
            throw new IllegalArgumentException("CGPA must be 0-4");
        }
        this.cgpa = cgpa;
    }
}
```

**Trace:** with a CGPA of 3.5, `setCgpa(4.5)` throws and the CGPA stays 3.5. With a public field, `s.cgpa = 4.5` would have gone through without a word.

- A getter with no setter makes a **read-only** property.
- Setters are where validation belongs.

:::caution[Getters and setters for everything is not encapsulation]
A class whose every field has a plain public getter and setter is barely better than public fields. Prefer methods that express **behaviour** (`withdraw`, `enrol`) over methods that expose raw data.
:::

**Don't leak mutable internals.** Returning a reference to an internal list lets callers change it behind the class's back. Return a copy or an unmodifiable view instead:

```java
public List<String> getCourses() {
    // Callers can read this list, but add() and clear() will throw
    return Collections.unmodifiableList(courses);
}
```

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,717px)" class="dg" viewBox="0 0 640 215" role="img" aria-labelledby="oop-leak-t"><title id="oop-leak-t">Returning the list itself lets a caller clear it; returning a read-only view does not.</title><defs><marker id="ah-oop-leak" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-leak-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-leak-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line-a" x1="40" y1="70" x2="193" y2="70" marker-end="url(#ah-oop-leak-a)"/><path class="dg-line-b" d="M40,156 H245 V114" marker-end="url(#ah-oop-leak-b)"/><line class="dg-line-a" x1="365" y1="70" x2="518" y2="70" marker-end="url(#ah-oop-leak-a)"/><line class="dg-line-b" x1="365" y1="156" x2="433" y2="156" marker-end="url(#ah-oop-leak-b)"/><path class="dg-line" d="M515,156 H570 V114" marker-end="url(#ah-oop-leak)" stroke-dasharray="5 4"/><text class="dg-t-strong" x="155" y="14" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:14px">return courses;</text><text class="dg-t-muted" x="40" y="40" text-anchor="middle" style="font-size:13px">student</text><rect class="dg-cell-a" x="18" y="52" width="44" height="36" rx="3"/><circle class="dg-head-a" cx="40" cy="70" r="4.5"/><text class="dg-t-muted" x="40" y="126" text-anchor="middle" style="font-size:13px">caller</text><rect class="dg-cell-b" x="18" y="138" width="44" height="36" rx="3"/><circle class="dg-head-b" cx="40" cy="156" r="4.5"/><rect class="dg-cell-b" x="195" y="48" width="100" height="32" rx="2"/><text class="dg-t-b" x="245" y="64" text-anchor="middle" style="font-size:14px">CSE 101</text><rect class="dg-cell-b" x="195" y="80" width="100" height="32" rx="2"/><text class="dg-t-b" x="245" y="96" text-anchor="middle" style="font-size:14px">CSE 102</text><text class="dg-t-b" x="155" y="200" text-anchor="middle" style="font-size:14px">the caller can empty the list</text><text class="dg-t-strong" x="480" y="14" text-anchor="middle" style="font-size:14px">return a read-only view</text><text class="dg-t-muted" x="365" y="40" text-anchor="middle" style="font-size:13px">student</text><rect class="dg-cell-a" x="343" y="52" width="44" height="36" rx="3"/><circle class="dg-head-a" cx="365" cy="70" r="4.5"/><text class="dg-t-muted" x="365" y="126" text-anchor="middle" style="font-size:13px">caller</text><rect class="dg-cell-b" x="343" y="138" width="44" height="36" rx="3"/><circle class="dg-head-b" cx="365" cy="156" r="4.5"/><rect class="dg-cell-c" x="520" y="48" width="100" height="32" rx="2"/><text class="dg-t-c" x="570" y="64" text-anchor="middle" style="font-size:14px">CSE 101</text><rect class="dg-cell-c" x="520" y="80" width="100" height="32" rx="2"/><text class="dg-t-c" x="570" y="96" text-anchor="middle" style="font-size:14px">CSE 102</text><rect class="dg-cell" x="435" y="138" width="80" height="36" rx="5"/><text x="475" y="156" text-anchor="middle" style="font-size:14px">view</text><text class="dg-t-muted" x="579" y="140" style="font-size:12.5px">read</text><text class="dg-t-c" x="480" y="200" text-anchor="middle" style="font-size:14px">clear() throws an exception</text></svg><figcaption>On the left the caller holds an arrow to the private list itself. On the right the view stands in between and only allows reading.</figcaption></figure>

With plain `return courses;`, a caller could write `s.getCourses().clear()` and empty the student's list, even though `courses` is private. With the unmodifiable view, the same line throws an `UnsupportedOperationException`.

## 3. Immutable classes

An **immutable** object cannot change after it is constructed. Java's `String` and the wrapper classes such as `Integer` are immutable.

How to make one (in Java):

1. Make all fields `private final`.
2. Provide no setters.
3. Make the class `final` (so no subclass can add mutable behaviour).
4. Copy mutable objects passed into the constructor, and return copies from getters.

**`final` alone is not enough.** `private final List<String> items` stops `items` from being pointed at another list, but `items.add("x")` still changes the list itself. That is why step 4 is needed.

```java
// final class: nobody can extend it and add changing behaviour
public final class Money {

    // final fields: set once in the constructor, never again
    private final long amount;
    private final String currency;

    public Money(long amount, String currency) {
        this.amount = amount;
        this.currency = currency;
    }

    // No setters. "Changing" the amount means making a new object.
    public Money add(Money other) {
        return new Money(amount + other.amount, currency);
    }
}
```

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,678px)" class="dg" viewBox="0 0 605 130" role="img" aria-labelledby="oop-immutable-t"><title id="oop-immutable-t">a.add(b) leaves a and b unchanged and returns a new Money object.</title><defs><marker id="ah-oop-immutable" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-immutable-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-immutable-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line" x1="345" y1="50" x2="443" y2="50" marker-end="url(#ah-oop-immutable)"/><rect class="dg-cell" x="5" y="20" width="150" height="61" rx="4"/><rect class="dg-cell-a" x="5" y="20" width="150" height="30" rx="4"/><text class="dg-t-a" x="80" y="35" text-anchor="middle" style="font-size:14px">a : Money</text><text class="" x="15" y="65.5" text-anchor="start" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:12.5px">amount = 500</text><rect class="dg-cell" x="195" y="20" width="150" height="61" rx="4"/><rect class="dg-cell-a" x="195" y="20" width="150" height="30" rx="4"/><text class="dg-t-a" x="270" y="35" text-anchor="middle" style="font-size:14px">b : Money</text><text class="" x="205" y="65.5" text-anchor="start" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:12.5px">amount = 200</text><rect class="dg-cell" x="445" y="20" width="150" height="61" rx="4"/><rect class="dg-cell-c" x="445" y="20" width="150" height="30" rx="4"/><text class="dg-t-c" x="520" y="35" text-anchor="middle" style="font-size:14px">a new Money</text><text class="" x="455" y="65.5" text-anchor="start" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:12.5px">amount = 700</text><text class="dg-t-strong" x="175" y="50" text-anchor="middle" style="font-size:22px">+</text><text class="dg-t-muted" x="394" y="34" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:12.5px">a.add(b)</text><text class="dg-t-muted" x="175" y="106" text-anchor="middle" style="font-size:13px">still 500 and still 200</text><text class="dg-t-c" x="515" y="106" text-anchor="middle" style="font-size:13px">the answer is a new object</text></svg><figcaption>Nothing is ever changed, so two parts of a program can share the same Money object without worrying about each other.</figcaption></figure>

Immutable objects are simple to reason about and **thread-safe** without locks.

## 4. Friend functions and classes (C++)

A **friend** function or class is allowed to access another class's private members:

```cpp
class Box {
    double width;
public:
    Box(double w) : width(w) {}
    friend void printWidth(const Box &b);     // grant access
};

void printWidth(const Box &b) {
    cout << b.width;                           // allowed: it's a friend
}
```

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,672px)" class="dg" viewBox="0 0 600 165" role="img" aria-labelledby="oop-friend-t"><title id="oop-friend-t">The friend printWidth can read the private width of Box; another function cannot.</title><defs><marker id="ah-oop-friend" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-friend-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-friend-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><rect class="dg-cell" x="360" y="8" width="230" height="150" rx="10"/><line class="dg-line-a" x1="175" y1="73" x2="438" y2="73" marker-end="url(#ah-oop-friend-a)"/><line class="dg-line-b" x1="175" y1="126" x2="358" y2="126" marker-end="url(#ah-oop-friend-b)" stroke-dasharray="5 4"/><text class="dg-t-strong" x="475" y="26" text-anchor="middle">Box</text><rect class="dg-cell-b" x="440" y="52" width="130" height="42" rx="5"/><text class="dg-t-b" x="505" y="73" text-anchor="middle" style="font-size:14px">width (private)</text><text class="dg-t-c" x="475" y="138" text-anchor="middle" style="font-size:13px">friend: printWidth</text><rect class="dg-cell-c" x="10" y="55" width="165" height="36" rx="5"/><text class="dg-t-c" x="92" y="73" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">printWidth(b)</text><rect class="dg-cell-dim" x="10" y="108" width="165" height="36" rx="5"/><text class="dg-t-muted" x="92" y="126" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">otherFunction(b)</text><text class="dg-t-a" x="267" y="60" text-anchor="middle" style="font-size:13px">on the list: allowed</text><text class="dg-t-b" x="267" y="142" text-anchor="middle" style="font-size:13px">compile error</text></svg><figcaption>The guest list is written inside Box. A function cannot make itself a friend from outside.</figcaption></figure>

Friendship is **granted** by the class (it cannot be taken), is **not inherited**, and is **not transitive**. It is useful for operators that need access to two classes' internals, such as `operator<<` for output, but overusing it weakens encapsulation.

**Friendship is one-way too:** if `A` declares `B` a friend, `B` can see `A`'s private members, but `A` cannot see `B`'s.

Java has no friends; its closest equivalent is **package-private** access (no modifier), which lets classes in the same package see each other's members.

## 5. Encapsulation at larger scales

The same idea applies above the class level:

- **Packages** (Java) and **namespaces** (C++) group related classes and hide helper classes.
- **Modules** (Java 9+) control which packages other modules can see.
- **Interfaces** expose a contract while the implementing classes stay hidden.

## Summary

- Keep fields private; let methods enforce invariants such as "balance never negative".
- Setters validate; getters can make read-only properties; don't return references to mutable internals.
- Prefer behaviour methods over blanket getters and setters.
- Immutable classes (final fields, no setters, defensive copies) are simple and thread-safe.
- C++ friends can access private members; use them sparingly.

## Check yourself

<details>
<summary>What is a class invariant? Give an example.</summary>

A condition that must be true for every object of the class whenever no method is running. For example, "an account's balance is never negative", or "a date's month is between 1 and 12".
</details>

<details>
<summary>Why is Java's String class immutable?</summary>

Strings are shared widely (as map keys, in the string pool, across threads). Immutability makes this safe: no one can change a string that someone else is using, it can be cached, and it needs no synchronisation.
</details>

<details>
<summary>Does friendship in C++ break encapsulation?</summary>

Partly: a friend can access private members. But the class itself grants it explicitly, so the class still controls exactly who has access. Overusing friends defeats the purpose.
</details>
