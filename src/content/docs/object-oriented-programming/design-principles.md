---
title: Design Principles and Patterns
description: Coupling and cohesion, the SOLID principles with examples, and an introduction to design patterns - Singleton, Factory, Observer, Strategy, Adapter and Decorator.
sidebar:
  label: "9. SOLID and design patterns"
  order: 9
lesson:
  module: Design
  prerequisites:
    - label: Abstract classes and interfaces
      link: /object-oriented-programming/abstraction/
  outcomes:
    - Explain coupling and cohesion and why designs aim for low coupling and high cohesion
    - State each SOLID principle with an example of a violation and a fix
    - Recognise and explain common design patterns
  keyIdea: >-
    Good object-oriented design keeps classes **focused** (high cohesion) and **independent** (low coupling). The **SOLID** principles turn this into five rules, and **design patterns** are proven, named solutions to problems that keep recurring.
---

## 1. Coupling and cohesion

- **Cohesion:** how closely the responsibilities within one class belong together. **High** cohesion is good: a class does one well-defined job.
- **Coupling:** how much one class depends on the internals of others. **Low** coupling is good: changing one class rarely forces changes in others.

Aim for **high cohesion and low coupling**. Depending on interfaces rather than concrete classes is the main tool for reducing coupling.

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,717px)" class="dg" viewBox="0 0 640 235" role="img" aria-labelledby="oop-cohesion-t"><title id="oop-cohesion-t">Tangled classes with many links against focused classes with one link.</title><defs><marker id="ah-oop-cohesion" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-cohesion-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-cohesion-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><rect class="dg-cell" x="10" y="40" width="110" height="150" rx="10"/><rect class="dg-cell" x="190" y="40" width="110" height="150" rx="10"/><line class="dg-line-b" x1="110" y1="69" x2="200" y2="69"/><line class="dg-line-b" x1="110" y1="69" x2="200" y2="159"/><line class="dg-line-b" x1="110" y1="114" x2="200" y2="159"/><line class="dg-line-b" x1="110" y1="114" x2="200" y2="114"/><line class="dg-line-b" x1="110" y1="159" x2="200" y2="114"/><line class="dg-line-b" x1="110" y1="159" x2="200" y2="69"/><rect class="dg-cell" x="335" y="40" width="110" height="150" rx="10"/><rect class="dg-cell" x="515" y="40" width="110" height="150" rx="10"/><line class="dg-line" x1="435" y1="114" x2="523" y2="114" marker-end="url(#ah-oop-cohesion)"/><text class="dg-t-strong" x="155" y="14" text-anchor="middle" style="font-size:14px">low cohesion, high coupling</text><text class="dg-t-b" x="155" y="218" text-anchor="middle" style="font-size:14px">touch one, and everything moves</text><rect class="dg-cell-b" x="20" y="52" width="90" height="34" rx="5"/><text class="dg-t-b" x="65" y="69" text-anchor="middle" style="font-size:13px">tax</text><rect class="dg-cell-b" x="20" y="97" width="90" height="34" rx="5"/><text class="dg-t-b" x="65" y="114" text-anchor="middle" style="font-size:13px">print</text><rect class="dg-cell-b" x="20" y="142" width="90" height="34" rx="5"/><text class="dg-t-b" x="65" y="159" text-anchor="middle" style="font-size:13px">email</text><rect class="dg-cell-b" x="200" y="52" width="90" height="34" rx="5"/><text class="dg-t-b" x="245" y="69" text-anchor="middle" style="font-size:13px">tax</text><rect class="dg-cell-b" x="200" y="97" width="90" height="34" rx="5"/><text class="dg-t-b" x="245" y="114" text-anchor="middle" style="font-size:13px">email</text><rect class="dg-cell-b" x="200" y="142" width="90" height="34" rx="5"/><text class="dg-t-b" x="245" y="159" text-anchor="middle" style="font-size:13px">print</text><text class="dg-t-strong" x="480" y="14" text-anchor="middle" style="font-size:14px">high cohesion, low coupling</text><text class="dg-t-c" x="480" y="218" text-anchor="middle" style="font-size:14px">each class can change alone</text><rect class="dg-cell-a" x="345" y="52" width="90" height="34" rx="5"/><text class="dg-t-a" x="390" y="69" text-anchor="middle" style="font-size:13px">tax rate</text><rect class="dg-cell-a" x="345" y="97" width="90" height="34" rx="5"/><text class="dg-t-a" x="390" y="114" text-anchor="middle" style="font-size:13px">tax sum</text><rect class="dg-cell-a" x="345" y="142" width="90" height="34" rx="5"/><text class="dg-t-a" x="390" y="159" text-anchor="middle" style="font-size:13px">tax year</text><rect class="dg-cell-c" x="525" y="52" width="90" height="34" rx="5"/><text class="dg-t-c" x="570" y="69" text-anchor="middle" style="font-size:13px">font</text><rect class="dg-cell-c" x="525" y="97" width="90" height="34" rx="5"/><text class="dg-t-c" x="570" y="114" text-anchor="middle" style="font-size:13px">page</text><rect class="dg-cell-c" x="525" y="142" width="90" height="34" rx="5"/><text class="dg-t-c" x="570" y="159" text-anchor="middle" style="font-size:13px">print</text></svg><figcaption>Each large box is a class. On the left, jobs are mixed and everything is tied to everything. On the right, each class has one subject and there is one link.</figcaption></figure>

**Two quick tests:**

- **Cohesion:** describe the class in one sentence. If you need the word "and", it may be doing two jobs.
- **Coupling:** ask "if I rewrite the inside of this class, how many other files must change?" The best answer is none.

## 2. The SOLID principles

### S: Single responsibility principle

*A class should have only one reason to change.*

A `Report` class that calculates figures, formats them as HTML **and** saves them to disk has three reasons to change. Split it into `ReportCalculator`, `ReportFormatter` and `ReportRepository`.

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,694px)" class="dg" viewBox="0 0 620 190" role="img" aria-labelledby="oop-srp-t"><title id="oop-srp-t">Report with three jobs is split into three classes with one job each.</title><defs><marker id="ah-oop-srp" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-srp-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-srp-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line" x1="180" y1="91" x2="268" y2="43" marker-end="url(#ah-oop-srp)"/><line class="dg-line" x1="180" y1="91" x2="268" y2="99" marker-end="url(#ah-oop-srp)"/><line class="dg-line" x1="180" y1="91" x2="268" y2="155" marker-end="url(#ah-oop-srp)"/><rect class="dg-cell" x="10" y="40" width="170" height="103" rx="4"/><rect class="dg-cell-b" x="10" y="40" width="170" height="30" rx="4"/><text class="dg-t-b" x="95" y="55" text-anchor="middle" style="font-size:14px">Report</text><text class="" x="20" y="85.5" text-anchor="start" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:12.5px">calculate()</text><text class="" x="20" y="106.5" text-anchor="start" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:12.5px">toHtml()</text><text class="" x="20" y="127.5" text-anchor="start" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:12.5px">save()</text><rect class="dg-cell-c" x="270" y="22" width="160" height="42" rx="5"/><text class="dg-t-c" x="350" y="43" text-anchor="middle" style="font-size:14px">ReportCalculator</text><text class="" x="445" y="43" text-anchor="start" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">calculate()</text><text class="dg-t-muted" x="615" y="43" text-anchor="end" style="font-size:13px">accountant</text><rect class="dg-cell-c" x="270" y="78" width="160" height="42" rx="5"/><text class="dg-t-c" x="350" y="99" text-anchor="middle" style="font-size:14px">ReportFormatter</text><text class="" x="445" y="99" text-anchor="start" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">toHtml()</text><text class="dg-t-muted" x="615" y="99" text-anchor="end" style="font-size:13px">designer</text><rect class="dg-cell-c" x="270" y="134" width="160" height="42" rx="5"/><text class="dg-t-c" x="350" y="155" text-anchor="middle" style="font-size:14px">ReportRepository</text><text class="" x="445" y="155" text-anchor="start" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">save()</text><text class="dg-t-muted" x="615" y="155" text-anchor="end" style="font-size:13px">administrator</text><text class="dg-t-muted" x="615" y="8" text-anchor="end" style="font-size:12.5px">who asks for changes</text></svg><figcaption>After the split, a new page design touches only ReportFormatter. The calculations cannot break by accident.</figcaption></figure>

**"Reason to change" means a person who asks for changes.** The accountant changes the calculation, the designer changes the HTML, and the system administrator changes where files are kept. Three people, so three classes.

### O: Open/closed principle

*Classes should be open for extension but closed for modification.*

```java
// VIOLATION: every new shape means editing this method
double area(Object s) {
    if (s instanceof Circle c) {
        return Math.PI * c.r * c.r;
    }
    if (s instanceof Square q) {
        return q.side * q.side;
    }
    // ... and one more branch for every new shape
    throw new IllegalArgumentException("Unknown shape");
}
```

```java
// FOLLOWING OCP: each shape knows its own area
interface Shape {
    double area();
}

class Circle implements Shape {
    private final double r;

    Circle(double r) {
        this.r = r;
    }

    @Override
    public double area() {
        return Math.PI * r * r;
    }
}

// A new shape is a new class. Nothing above is edited.
class Square implements Shape {
    private final double side;

    Square(double side) {
        this.side = side;
    }

    @Override
    public double area() {
        return side * side;
    }
}
```

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,672px)" class="dg" viewBox="0 0 600 195" role="img" aria-labelledby="oop-ocp-t"><title id="oop-ocp-t">With an if chain a new shape changes area(); with an interface it only adds a class.</title><defs><marker id="ah-oop-ocp" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-ocp-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-ocp-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><path class="dg-line" d="M326,125 V103 H430" stroke-dasharray="5 4"/><path class="dg-line" d="M430,85 V103" stroke-dasharray="5 4"/><path class="dg-line" d="M430,125 V103 H430" stroke-dasharray="5 4"/><path class="dg-line" d="M430,85 V103" stroke-dasharray="5 4"/><path class="dg-line" d="M534,125 V103 H430" stroke-dasharray="5 4"/><path class="dg-line" d="M430,85 V103" stroke-dasharray="5 4"/><text class="dg-t-strong" x="125" y="14" text-anchor="middle" style="font-size:14px">if chain</text><text class="dg-t-strong" x="430" y="14" text-anchor="middle" style="font-size:14px">interface</text><rect class="dg-cell" x="10" y="34" width="230" height="103" rx="4"/><rect class="dg-cell" x="10" y="34" width="230" height="30" rx="4"/><text class="dg-t-strong" x="125" y="49" text-anchor="middle" style="font-size:14px">area(Object s)</text><text class="" x="20" y="79.5" text-anchor="start" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:12.5px">if Circle ...</text><text class="" x="20" y="100.5" text-anchor="start" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:12.5px">if Square ...</text><text class="dg-t-b" x="20" y="121.5" text-anchor="start" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:12.5px">if Triangle ...   edited</text><rect class="dg-cell-a" x="360" y="34" width="140" height="38" rx="5"/><text class="dg-t-a" x="430.0" y="53.0" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">Shape</text><rect class="dg-cell" x="278" y="125" width="96" height="38" rx="5"/><text x="326" y="144" text-anchor="middle" style="font-size:14px">Circle</text><path class="dg-cell" d="M430,72 l-8,13 h16 Z"/><rect class="dg-cell" x="382" y="125" width="96" height="38" rx="5"/><text x="430" y="144" text-anchor="middle" style="font-size:14px">Square</text><path class="dg-cell" d="M430,72 l-8,13 h16 Z"/><rect class="dg-cell-c" x="486" y="125" width="96" height="38" rx="5"/><text class="dg-t-c" x="534" y="144" text-anchor="middle" style="font-size:14px">Triangle</text><path class="dg-cell" d="M430,72 l-8,13 h16 Z"/><text class="dg-t-b" x="125" y="180" text-anchor="middle" style="font-size:13px">working code is opened again</text><text class="dg-t-c" x="534" y="180" text-anchor="middle" style="font-size:13px">new file only</text></svg><figcaption>Adding a Triangle in both designs. Code that nobody edits cannot be broken by the edit.</figcaption></figure>

Polymorphism is the usual way to achieve it.

### L: Liskov substitution principle

*Objects of a subclass must be usable wherever the base class is expected, without breaking correctness.*

The classic violation: `Square extends Rectangle`. Code that sets a rectangle's width to 5 and height to 4 expects an area of 20; a square that forces both sides to be equal gives 16. A subclass must not strengthen preconditions, weaken guarantees or throw unexpected exceptions.

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,627px)" class="dg" viewBox="0 0 560 205" role="img" aria-labelledby="oop-lsp-t"><title id="oop-lsp-t">After setWidth(5) and setHeight(4) a rectangle has area 20, a square has 16.</title><defs><marker id="ah-oop-lsp" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-lsp-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-lsp-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><text class="dg-t-strong" x="130" y="14" text-anchor="middle">Rectangle</text><rect class="dg-cell-c" x="60" y="62" width="28" height="28" rx="0"/><rect class="dg-cell-c" x="88" y="62" width="28" height="28" rx="0"/><rect class="dg-cell-c" x="116" y="62" width="28" height="28" rx="0"/><rect class="dg-cell-c" x="144" y="62" width="28" height="28" rx="0"/><rect class="dg-cell-c" x="172" y="62" width="28" height="28" rx="0"/><rect class="dg-cell-c" x="60" y="90" width="28" height="28" rx="0"/><rect class="dg-cell-c" x="88" y="90" width="28" height="28" rx="0"/><rect class="dg-cell-c" x="116" y="90" width="28" height="28" rx="0"/><rect class="dg-cell-c" x="144" y="90" width="28" height="28" rx="0"/><rect class="dg-cell-c" x="172" y="90" width="28" height="28" rx="0"/><rect class="dg-cell-c" x="60" y="118" width="28" height="28" rx="0"/><rect class="dg-cell-c" x="88" y="118" width="28" height="28" rx="0"/><rect class="dg-cell-c" x="116" y="118" width="28" height="28" rx="0"/><rect class="dg-cell-c" x="144" y="118" width="28" height="28" rx="0"/><rect class="dg-cell-c" x="172" y="118" width="28" height="28" rx="0"/><rect class="dg-cell-c" x="60" y="146" width="28" height="28" rx="0"/><rect class="dg-cell-c" x="88" y="146" width="28" height="28" rx="0"/><rect class="dg-cell-c" x="116" y="146" width="28" height="28" rx="0"/><rect class="dg-cell-c" x="144" y="146" width="28" height="28" rx="0"/><rect class="dg-cell-c" x="172" y="146" width="28" height="28" rx="0"/><text class="dg-t-c" x="130" y="192" text-anchor="middle" style="font-size:14px">5 × 4 = 20, as expected</text><text class="dg-t-strong" x="420" y="14" text-anchor="middle">Square</text><rect class="dg-cell-b" x="364" y="62" width="28" height="28" rx="0"/><rect class="dg-cell-b" x="392" y="62" width="28" height="28" rx="0"/><rect class="dg-cell-b" x="420" y="62" width="28" height="28" rx="0"/><rect class="dg-cell-b" x="448" y="62" width="28" height="28" rx="0"/><rect class="dg-cell-b" x="364" y="90" width="28" height="28" rx="0"/><rect class="dg-cell-b" x="392" y="90" width="28" height="28" rx="0"/><rect class="dg-cell-b" x="420" y="90" width="28" height="28" rx="0"/><rect class="dg-cell-b" x="448" y="90" width="28" height="28" rx="0"/><rect class="dg-cell-b" x="364" y="118" width="28" height="28" rx="0"/><rect class="dg-cell-b" x="392" y="118" width="28" height="28" rx="0"/><rect class="dg-cell-b" x="420" y="118" width="28" height="28" rx="0"/><rect class="dg-cell-b" x="448" y="118" width="28" height="28" rx="0"/><rect class="dg-cell-b" x="364" y="146" width="28" height="28" rx="0"/><rect class="dg-cell-b" x="392" y="146" width="28" height="28" rx="0"/><rect class="dg-cell-b" x="420" y="146" width="28" height="28" rx="0"/><rect class="dg-cell-b" x="448" y="146" width="28" height="28" rx="0"/><text class="dg-t-b" x="420" y="192" text-anchor="middle" style="font-size:14px">4 × 4 = 16, a surprise</text><text class="dg-t-muted" x="280" y="38" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">setWidth(5); setHeight(4);</text></svg><figcaption>The same two calls. In the square, setting the height to 4 silently changed the width as well, so code written for rectangles gets a wrong answer.</figcaption></figure>

### I: Interface segregation principle

*Clients should not be forced to depend on methods they don't use.*

A single `Worker` interface with `work()` and `eat()` forces a `Robot` class to implement `eat()`. Split it into `Workable` and `Eatable`, and let each class implement only what applies.

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,694px)" class="dg" viewBox="0 0 620 215" role="img" aria-labelledby="oop-isp-t"><title id="oop-isp-t">A fat Worker interface forces Robot to have eat(); two small interfaces do not.</title><defs><marker id="ah-oop-isp" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-isp-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-isp-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><path class="dg-line" d="M65,150 V137 H130" stroke-dasharray="5 4"/><path class="dg-line" d="M130,125 V137" stroke-dasharray="5 4"/><path class="dg-line" d="M195,150 V137 H130" stroke-dasharray="5 4"/><path class="dg-line" d="M130,125 V137" stroke-dasharray="5 4"/><path class="dg-line" d="M365,150 V123.5 H365" stroke-dasharray="5 4"/><path class="dg-line" d="M365,97 V123.5" stroke-dasharray="5 4"/><path class="dg-line" d="M515,150 V125 H410" stroke-dasharray="5 4"/><path class="dg-line" d="M410,97 V125" stroke-dasharray="5 4"/><path class="dg-line" d="M560,150 V123.5 H560" stroke-dasharray="5 4"/><path class="dg-line" d="M560,97 V123.5" stroke-dasharray="5 4"/><text class="dg-t-strong" x="130" y="14" text-anchor="middle" style="font-size:14px">one big interface</text><text class="dg-t-strong" x="455" y="14" text-anchor="middle" style="font-size:14px">two small ones</text><rect class="dg-cell" x="60" y="30" width="140" height="82" rx="4"/><rect class="dg-cell-b" x="60" y="30" width="140" height="30" rx="4"/><text class="dg-t-b" x="130" y="45" text-anchor="middle" style="font-size:14px">Worker</text><text class="" x="70" y="75.5" text-anchor="start" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:12.5px">work()</text><text class="" x="70" y="96.5" text-anchor="start" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:12.5px">eat()</text><rect class="dg-cell-a" x="315" y="34" width="130" height="50" rx="5"/><text class="dg-t-a" x="380.0" y="59.0" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">Workable</text><rect class="dg-cell-a" x="475" y="34" width="130" height="50" rx="5"/><text class="dg-t-a" x="540.0" y="59.0" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">Eatable</text><rect class="dg-cell" x="10" y="150" width="110" height="38" rx="5"/><text x="65" y="169" text-anchor="middle" style="font-size:14px">Human</text><path class="dg-cell" d="M130,112 l-8,13 h16 Z"/><rect class="dg-cell" x="140" y="150" width="110" height="38" rx="5"/><text x="195" y="169" text-anchor="middle" style="font-size:14px">Robot</text><path class="dg-cell" d="M130,112 l-8,13 h16 Z"/><text class="dg-t-b" x="195" y="204" text-anchor="middle" style="font-size:13px">eat() makes no sense</text><rect class="dg-cell-c" x="315" y="150" width="110" height="38" rx="5"/><text class="dg-t-c" x="370" y="169" text-anchor="middle" style="font-size:14px">Robot</text><rect class="dg-cell-c" x="485" y="150" width="110" height="38" rx="5"/><text class="dg-t-c" x="540" y="169" text-anchor="middle" style="font-size:14px">Human</text><path class="dg-cell" d="M365,84 l-8,13 h16 Z"/><path class="dg-cell" d="M410,84 l-8,13 h16 Z"/><path class="dg-cell" d="M560,84 l-8,13 h16 Z"/></svg><figcaption>On the right the robot promises only what it can do, and the human signs both contracts.</figcaption></figure>

### D: Dependency inversion principle

*High-level modules should not depend on low-level modules; both should depend on abstractions.*

```java
// VIOLATION: OrderService creates its own MySQL database,
// so it can never work with anything else
class OrderService {
    private MySqlDatabase db = new MySqlDatabase();
}
```

```java
// FOLLOWING DIP: depend on an interface
interface Database {
    void save(Order order);
}

class OrderService {

    // Only the interface is mentioned here
    private final Database db;

    // Dependency injection: whoever creates the service
    // decides which database to hand over
    OrderService(Database db) {
        this.db = db;
    }

    void placeOrder(Order order) {
        db.save(order);
    }
}
```

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,717px)" class="dg" viewBox="0 0 640 210" role="img" aria-labelledby="oop-dip-t"><title id="oop-dip-t">OrderService depends directly on MySqlDatabase, or both depend on the Database interface.</title><defs><marker id="ah-oop-dip" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-dip-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-dip-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line-b" x1="110" y1="76" x2="110" y2="154" marker-end="url(#ah-oop-dip-b)"/><line class="dg-line-a" x1="410" y1="50" x2="478" y2="50" marker-end="url(#ah-oop-dip-a)"/><path class="dg-line" d="M397,156 V125 H555" stroke-dasharray="5 4"/><path class="dg-line" d="M555,83 V125" stroke-dasharray="5 4"/><path class="dg-line" d="M567,156 V125 H555" stroke-dasharray="5 4"/><path class="dg-line" d="M555,83 V125" stroke-dasharray="5 4"/><text class="dg-t-strong" x="110" y="14" text-anchor="middle" style="font-size:14px">before</text><text class="dg-t-strong" x="340" y="14" text-anchor="middle" style="font-size:14px">after</text><rect class="dg-cell-a" x="35" y="34" width="150" height="42" rx="5"/><text class="dg-t-a" x="110" y="55" text-anchor="middle" style="font-size:14px">OrderService</text><rect class="dg-cell-b" x="35" y="156" width="150" height="42" rx="5"/><text class="dg-t-b" x="110" y="177" text-anchor="middle" style="font-size:14px">MySqlDatabase</text><text class="dg-t-b" x="120" y="115" style="font-size:13px">welded to it</text><rect class="dg-cell-a" x="270" y="34" width="140" height="42" rx="5"/><text class="dg-t-a" x="340" y="55" text-anchor="middle" style="font-size:14px">OrderService</text><rect class="dg-cell" x="480" y="26" width="150" height="44" rx="4"/><rect class="dg-cell" x="480" y="26" width="150" height="44" rx="4"/><text class="dg-t-muted" x="555" y="39" text-anchor="middle" style="font-size:11.5px">«interface»</text><text class="dg-t-strong" x="555" y="55" text-anchor="middle" style="font-size:14px">Database</text><text class="dg-t-a" x="444" y="36" text-anchor="middle" style="font-size:13px">uses</text><rect class="dg-cell-c" x="330" y="156" width="135" height="42" rx="5"/><text class="dg-t-c" x="397.5" y="177" text-anchor="middle" style="font-size:14px">MySqlDatabase</text><path class="dg-cell" d="M555,70 l-8,13 h16 Z"/><rect class="dg-cell-c" x="500" y="156" width="135" height="42" rx="5"/><text class="dg-t-c" x="567.5" y="177" text-anchor="middle" style="font-size:14px">FakeDatabase</text><path class="dg-cell" d="M555,70 l-8,13 h16 Z"/><text class="dg-t-c" x="315" y="116" text-anchor="middle" style="font-size:13px">the arrow now</text><text class="dg-t-c" x="315" y="134" text-anchor="middle" style="font-size:13px">points up</text></svg><figcaption>After the change both sides depend on the interface. The fake database is used in tests, so no real server is needed.</figcaption></figure>

**What is being inverted?** Normally the high-level class points down at the low-level one. Now `OrderService` points at the `Database` interface, and `MySqlDatabase` points **up** at it too. The low-level arrow has turned round.

Now `OrderService` works with any database, including a fake one in unit tests.

| Principle | One-line summary |
|---|---|
| **S**ingle responsibility | One reason to change |
| **O**pen/closed | Extend without modifying |
| **L**iskov substitution | Subtypes must be substitutable for their base types |
| **I**nterface segregation | Many small interfaces beat one large one |
| **D**ependency inversion | Depend on abstractions, not concrete classes |

## 3. Design patterns

A **design pattern** is a reusable, named solution to a common design problem. The "Gang of Four" catalogued 23, in three groups:

- **Creational:** how objects are created (Singleton, Factory Method, Abstract Factory, Builder, Prototype).
- **Structural:** how classes and objects are composed (Adapter, Decorator, Facade, Composite, Proxy).
- **Behavioural:** how objects interact and share responsibility (Observer, Strategy, Command, Iterator, State, Template Method).

### Singleton (creational)

Ensures a class has **only one instance**, with a global access point: for example, a configuration manager or logger.

```java
public class Config {

    // The one and only object, created when the class is loaded
    private static final Config INSTANCE = new Config();

    // Private constructor: nobody outside can write new Config()
    private Config() {
    }

    // The only way to get the object
    public static Config getInstance() {
        return INSTANCE;
    }
}
```

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,627px)" class="dg" viewBox="0 0 560 165" role="img" aria-labelledby="oop-singleton-t"><title id="oop-singleton-t">Every call to getInstance returns the same Config object.</title><defs><marker id="ah-oop-singleton" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-singleton-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-singleton-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line-a" x1="110" y1="27" x2="198" y2="79" marker-end="url(#ah-oop-singleton-a)"/><line class="dg-line-a" x1="110" y1="79" x2="198" y2="79" marker-end="url(#ah-oop-singleton-a)"/><line class="dg-line-a" x1="110" y1="131" x2="198" y2="79" marker-end="url(#ah-oop-singleton-a)"/><line class="dg-line-a" x1="350" y1="79" x2="408" y2="79" marker-end="url(#ah-oop-singleton-a)"/><rect class="dg-cell" x="10" y="8" width="100" height="38" rx="5"/><text x="60" y="27" text-anchor="middle" style="font-size:14px">logger</text><rect class="dg-cell" x="10" y="60" width="100" height="38" rx="5"/><text x="60" y="79" text-anchor="middle" style="font-size:14px">server</text><rect class="dg-cell" x="10" y="112" width="100" height="38" rx="5"/><text x="60" y="131" text-anchor="middle" style="font-size:14px">screen</text><rect class="dg-cell-a" x="200" y="58" width="150" height="42" rx="5"/><text class="dg-t-a" x="275.0" y="79.0" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">getInstance()</text><rect class="dg-cell-c" x="410" y="52" width="140" height="54" rx="5"/><text class="dg-t-c" x="480" y="79" text-anchor="middle" style="font-size:14px">the one Config</text><rect class="dg-cell-dim" x="200" y="8" width="150" height="32" rx="5"/><text class="dg-t-muted" x="275.0" y="24.0" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:12.5px">new Config()</text><text class="dg-t-b" x="360" y="24" style="font-size:13px">constructor is private</text></svg><figcaption>The only way in is getInstance(), and it always hands out the same object.</figcaption></figure>

**Check:** `Config.getInstance() == Config.getInstance()` is always `true`: both calls return the same object.

Use sparingly: singletons are global state, which makes testing harder.

### Factory Method (creational)

Lets code create objects through a method instead of naming the concrete class, so the exact type can vary.

```java
// What every notification can do
interface Notification {
    void send(String message);
}

class EmailNotification implements Notification {
    @Override
    public void send(String message) {
        System.out.println("Email: " + message);
    }
}

class SmsNotification implements Notification {
    @Override
    public void send(String message) {
        System.out.println("SMS: " + message);
    }
}

// The only class that knows the concrete names above
class NotificationFactory {

    // Returns the interface type, so callers never see the real class
    static Notification create(String type) {
        return switch (type) {
            case "email" -> new EmailNotification();
            case "sms"   -> new SmsNotification();
            default      -> throw new IllegalArgumentException(type);
        };
    }
}

// Using the factory
Notification n = NotificationFactory.create("sms");
n.send("Hi");    // prints SMS: Hi
```

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,694px)" class="dg" viewBox="0 0 620 170" role="img" aria-labelledby="oop-factory-t"><title id="oop-factory-t">The program asks the factory for &quot;sms&quot; and receives some Notification.</title><defs><marker id="ah-oop-factory" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-factory-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-factory-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line-a" x1="115" y1="74" x2="233" y2="74" marker-end="url(#ah-oop-factory-a)"/><line class="dg-line-b" x1="235" y1="94" x2="117" y2="94" marker-end="url(#ah-oop-factory-b)" stroke-dasharray="5 4"/><line class="dg-line" x1="365" y1="82" x2="453" y2="42" marker-end="url(#ah-oop-factory)" stroke-dasharray="5 4"/><line class="dg-line-a" x1="365" y1="82" x2="453" y2="122" marker-end="url(#ah-oop-factory-a)"/><rect class="dg-cell" x="5" y="60" width="110" height="44" rx="5"/><text x="60" y="82" text-anchor="middle" style="font-size:14px">program</text><rect class="dg-cell-a" x="235" y="60" width="130" height="44" rx="5"/><text class="dg-t-a" x="300" y="82" text-anchor="middle" style="font-size:14px">factory</text><text class="dg-t-a" x="174" y="60" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:12px">create("sms")</text><text class="dg-t-b" x="174" y="110" text-anchor="middle" style="font-size:13px">a Notification</text><rect class="dg-cell-dim" x="455" y="20" width="160" height="44" rx="5"/><text x="535" y="42" text-anchor="middle" style="font-size:14px">EmailNotification</text><rect class="dg-cell-c" x="455" y="100" width="160" height="44" rx="5"/><text class="dg-t-c" x="535" y="122" text-anchor="middle" style="font-size:14px">SmsNotification</text><text class="dg-t-muted" x="300" y="154" text-anchor="middle" style="font-size:13px">only the factory knows these names</text></svg><figcaption>The program orders by description and receives something it can call send() on.</figcaption></figure>

**What it gives you:** the rest of the program says `NotificationFactory.create("sms").send("Hi")` and never mentions `SmsNotification`. Adding WhatsApp later means one new class and one new line in the factory.

### Observer (behavioural)

When one object (the **subject**) changes, all its registered **observers** are notified automatically. Used for event listeners, GUI updates, and publish/subscribe systems.

```java
// Anything that wants to be told about a new temperature
interface Observer {
    void update(int temperature);
}

// The subject: the object being watched
class WeatherStation {

    // Everyone who has subscribed so far
    private final List<Observer> observers = new ArrayList<>();

    void subscribe(Observer o) {
        observers.add(o);
    }

    void setTemperature(int t) {
        // Tell every subscriber about the change
        for (Observer o : observers) {
            o.update(t);
        }
    }
}

// Using it: each observer here is a one-line lambda
WeatherStation station = new WeatherStation();
station.subscribe(t -> System.out.println("Phone: " + t));
station.subscribe(t -> System.out.println("Display: " + t));

station.setTemperature(30);
// prints Phone: 30
// prints Display: 30
```

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,672px)" class="dg" viewBox="0 0 600 190" role="img" aria-labelledby="oop-observer-t"><title id="oop-observer-t">The weather station calls update(30) on each subscribed observer.</title><defs><marker id="ah-oop-observer" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-observer-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-observer-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line-a" x1="180" y1="92" x2="428" y2="32" marker-end="url(#ah-oop-observer-a)"/><line class="dg-line-a" x1="180" y1="92" x2="428" y2="94" marker-end="url(#ah-oop-observer-a)"/><rect class="dg-cell-a" x="10" y="62" width="170" height="60" rx="5"/><text class="dg-t-a" x="95" y="82" text-anchor="middle" style="font-size:14px">WeatherStation</text><text class="dg-t-a" x="95" y="104" text-anchor="middle" style="font-size:14px">28 → 30</text><rect class="dg-cell-c" x="430" y="10" width="160" height="44" rx="5"/><text class="dg-t-c" x="510" y="32" text-anchor="middle" style="font-size:14px">phone app</text><rect class="dg-cell-c" x="430" y="72" width="160" height="44" rx="5"/><text class="dg-t-c" x="510" y="94" text-anchor="middle" style="font-size:14px">wall display</text><rect class="dg-cell-dim" x="430" y="134" width="160" height="44" rx="5"/><text x="510" y="156" text-anchor="middle" style="font-size:14px">heating</text><text class="dg-t-a" x="300" y="40" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">update(30)</text><text class="dg-t-muted" x="420" y="156" text-anchor="end" style="font-size:13px">not subscribed, not told</text></svg><figcaption>One change, one message to everyone on the list. New observers join the list without any change to the station.</figcaption></figure>

**Trace:** a phone app and a wall display both subscribe. `setTemperature(30)` calls `update(30)` on each. The station does not know what they are. It only knows that they have an `update` method.

**An everyday picture:** subscribing to a YouTube channel. You don't keep checking for new videos. The channel tells every subscriber.

### Strategy (behavioural)

Defines a family of interchangeable algorithms behind one interface, so the algorithm can be chosen at run time.

```java
// The family of algorithms: different ways to pay
interface PaymentStrategy {
    void pay(double amount);
}

class CardPayment implements PaymentStrategy {
    @Override
    public void pay(double amount) {
        System.out.println("Card: " + amount);
    }
}

class BkashPayment implements PaymentStrategy {
    @Override
    public void pay(double amount) {
        System.out.println("bKash: " + amount);
    }
}

class Checkout {

    // Checkout knows only the interface, not the concrete classes
    private PaymentStrategy strategy;

    // The algorithm can be swapped while the program runs
    void setStrategy(PaymentStrategy s) {
        strategy = s;
    }

    // Passes the work to whichever strategy is set
    void complete(double amount) {
        strategy.pay(amount);
    }
}

// Using it
Checkout checkout = new Checkout();

checkout.setStrategy(new CardPayment());
checkout.complete(500);    // prints Card: 500.0

checkout.setStrategy(new BkashPayment());
checkout.complete(500);    // prints bKash: 500.0
```

Strategy replaces long `if`/`switch` chains with polymorphism, following the open/closed principle.

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,672px)" class="dg" viewBox="0 0 600 190" role="img" aria-labelledby="oop-strategy-t"><title id="oop-strategy-t">Checkout holds a PaymentStrategy that can be a CardPayment or a BkashPayment.</title><defs><marker id="ah-oop-strategy" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-strategy-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-strategy-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line" x1="154" y1="54" x2="290" y2="54"/><path class="dg-line" d="M302,140 V113 H385" stroke-dasharray="5 4"/><path class="dg-line" d="M385,79 V113" stroke-dasharray="5 4"/><path class="dg-line" d="M472,140 V113 H385" stroke-dasharray="5 4"/><path class="dg-line" d="M385,79 V113" stroke-dasharray="5 4"/><rect class="dg-cell-a" x="10" y="30" width="120" height="48" rx="5"/><text class="dg-t-a" x="70" y="54" text-anchor="middle" style="font-size:14px">Checkout</text><rect class="dg-cell" x="290" y="22" width="190" height="44" rx="4"/><rect class="dg-cell" x="290" y="22" width="190" height="44" rx="4"/><text class="dg-t-muted" x="385" y="35" text-anchor="middle" style="font-size:11.5px">«interface»</text><text class="dg-t-strong" x="385" y="51" text-anchor="middle" style="font-size:14px">PaymentStrategy</text><path class="dg-cell" d="M130,54 l12,-7 l12,7 l-12,7 Z"/><rect class="dg-cell-c" x="230" y="140" width="145" height="42" rx="5"/><text class="dg-t-c" x="302.5" y="161" text-anchor="middle" style="font-size:14px">CardPayment</text><path class="dg-cell" d="M385,66 l-8,13 h16 Z"/><rect class="dg-cell-c" x="400" y="140" width="145" height="42" rx="5"/><text class="dg-t-c" x="472.5" y="161" text-anchor="middle" style="font-size:14px">BkashPayment</text><path class="dg-cell" d="M385,66 l-8,13 h16 Z"/><text class="dg-t-muted" x="70" y="110" text-anchor="middle" style="font-size:13px">complete(500) calls</text><text class="dg-t-muted" x="70" y="128" text-anchor="middle" style="font-size:13px">strategy.pay(500)</text></svg><figcaption>Checkout has one slot, and setStrategy changes what is in it. There is no if anywhere in Checkout.</figcaption></figure>

**Factory or Strategy?** A factory decides **which object to create**. A strategy decides **which behaviour to run**, and it can be swapped while the program is running.

### Adapter and Decorator (structural)

- **Adapter** converts one interface into another that clients expect, like a plug adapter: wrapping an old library class so it fits a new interface.
- **Decorator** adds behaviour to an object dynamically by wrapping it in another object with the same interface. Java I/O does this: `new BufferedReader(new FileReader("f.txt"))` adds buffering to a reader.

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,717px)" class="dg" viewBox="0 0 640 215" role="img" aria-labelledby="oop-wrap-t"><title id="oop-wrap-t">An adapter changes the interface; a decorator keeps it and adds behaviour.</title><defs><marker id="ah-oop-wrap" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-wrap-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-wrap-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line-a" x1="75" y1="102" x2="113" y2="102" marker-end="url(#ah-oop-wrap-a)"/><rect class="dg-cell-a" x="115" y="50" width="180" height="106" rx="10"/><line class="dg-line-a" x1="405" y1="102" x2="443" y2="102" marker-end="url(#ah-oop-wrap-a)"/><rect class="dg-cell-a" x="445" y="50" width="190" height="106" rx="10"/><text class="dg-t-strong" x="150" y="14" text-anchor="middle">Adapter</text><text class="dg-t-strong" x="480" y="14" text-anchor="middle">Decorator</text><rect class="dg-cell" x="5" y="80" width="70" height="44" rx="5"/><text x="40" y="102" text-anchor="middle" style="font-size:14px">caller</text><text class="dg-t-a" x="205" y="68" text-anchor="middle" style="font-size:14px">print(text)</text><rect class="dg-cell-b" x="135" y="92" width="140" height="46" rx="5"/><text class="dg-t-b" x="205" y="115" text-anchor="middle" style="font-size:14px">oldPrint(bytes)</text><rect class="dg-cell" x="335" y="80" width="70" height="44" rx="5"/><text x="370" y="102" text-anchor="middle" style="font-size:14px">caller</text><text class="dg-t-a" x="540" y="68" text-anchor="middle" style="font-size:14px">read() + buffering</text><rect class="dg-cell-a" x="465" y="92" width="150" height="46" rx="5"/><text class="dg-t-a" x="540" y="115" text-anchor="middle" style="font-size:14px">read()</text><text class="dg-t-b" x="150" y="190" text-anchor="middle" style="font-size:14px">outside and inside differ</text><text class="dg-t-a" x="480" y="190" text-anchor="middle" style="font-size:14px">outside and inside match</text></svg><figcaption>Both wrap one object in another. Look at the two names: an adapter translates, a decorator adds something and passes the call on.</figcaption></figure>

**Telling them apart:** an adapter **changes the interface** and keeps the behaviour. A decorator **keeps the interface** and adds behaviour, so decorators can be stacked one on another.

## Summary

- Aim for high cohesion and low coupling; depend on interfaces.
- SOLID: single responsibility, open/closed, Liskov substitution, interface segregation, dependency inversion.
- Patterns come in creational, structural and behavioural families.
- Singleton (one instance), Factory (create without naming the class), Observer (notify subscribers), Strategy (swap algorithms), Adapter (convert interfaces), Decorator (wrap to add behaviour).

## Check yourself

<details>
<summary>Which SOLID principle does a long if-else chain over object types usually violate?</summary>

The open/closed principle: adding a new type means modifying the chain. Replacing it with polymorphism lets new types be added as new classes.
</details>

<details>
<summary>How does the Singleton pattern stop other code creating instances?</summary>

Its constructor is private, so only the class itself can call it. Other code obtains the single instance through a static method such as `getInstance()`.
</details>

<details>
<summary>Which pattern does Java's BufferedReader(new FileReader(...)) illustrate?</summary>

Decorator: `BufferedReader` wraps another `Reader` and adds buffering while presenting the same `Reader` interface.
</details>
