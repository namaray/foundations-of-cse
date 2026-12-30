---
title: Boolean Algebra
description: Boolean operations and functions, the laws of Boolean algebra and duality, sum-of-products and product-of-sums forms, minterms and maxterms, and functional completeness.
sidebar:
  label: "12. Boolean algebra"
  order: 12
lesson:
  module: Boolean algebra
  prerequisites:
    - label: Propositional logic
      link: /discrete-mathematics/propositional-logic/
  outcomes:
    - Simplify Boolean expressions with the laws of Boolean algebra
    - Write a Boolean function as a sum of minterms or a product of maxterms
    - Explain why NAND alone can build any Boolean function
  keyIdea: Boolean algebra is propositional logic written with $0$, $1$, $+$, $\cdot$ and complement. Every Boolean function can be written as a **sum of products** read straight from its truth table, and the same laws used in logic simplify it.
---

Boolean algebra is the algebra behind digital circuits. This lesson covers the mathematics; circuit design and Karnaugh maps are in [Digital Logic Design](/digital-logic-design/).

## 1. Operations

On the set $\{0, 1\}$:

| Operation | Notation | Logic equivalent | Result is 1 when |
|---|---|---|---|
| Complement | $\overline{x}$ or $x'$ | $\neg$ | $x = 0$ |
| Sum (OR) | $x + y$ | $\lor$ | at least one is 1 |
| Product (AND) | $x \cdot y$ or $xy$ | $\land$ | both are 1 |

Note that $1 + 1 = 1$ here: Boolean addition is not ordinary addition.

A **Boolean function** of $n$ variables maps each of the $2^n$ input combinations to 0 or 1. There are $2^{2^n}$ such functions; for $n = 2$, that is 16.

## 2. Laws

| Law | Form | Dual |
|---|---|---|
| Identity | $x + 0 = x$ | $x \cdot 1 = x$ |
| Domination | $x + 1 = 1$ | $x \cdot 0 = 0$ |
| Idempotent | $x + x = x$ | $x \cdot x = x$ |
| Complement | $x + \overline{x} = 1$ | $x \cdot \overline{x} = 0$ |
| Involution | $\overline{\overline{x}} = x$ | |
| Commutative | $x + y = y + x$ | $xy = yx$ |
| Distributive | $x(y + z) = xy + xz$ | $x + yz = (x + y)(x + z)$ |
| Absorption | $x + xy = x$ | $x(x + y) = x$ |
| De Morgan | $\overline{x + y} = \overline{x}\,\overline{y}$ | $\overline{xy} = \overline{x} + \overline{y}$ |
| Consensus | $xy + \overline{x}z + yz = xy + \overline{x}z$ | |

**Duality.** Swapping $+$ with $\cdot$ and 0 with 1 in any valid identity gives another valid identity. That is why the laws come in pairs.

The second distributive law, $x + yz = (x + y)(x + z)$, has no counterpart in ordinary arithmetic. It often catches people out.

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,706px)" class="dg" viewBox="0 0 630 180" role="img" aria-labelledby="dm-dist-t"><title id="dm-dist-t">Venn diagrams showing that x + yz equals (x + y)(x + z).</title><defs><marker id="ah-dm-dist" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-dm-dist-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-dm-dist-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><circle class="dg-cell" cx="105" cy="52" r="40"/><circle class="dg-cell" cx="81" cy="92" r="40"/><circle class="dg-cell" cx="129" cy="92" r="40"/><path class="dg-region" fill-rule="evenodd" d="M65.1,55.3 A40,40 0 1 1 144.9,55.3 A40,40 0 0 0 105.0,60.0 A40,40 0 0 0 65.1,55.3 Z"/><path class="dg-region" fill-rule="evenodd" d="M89.1,88.7 A40,40 0 0 1 65.1,55.3 A40,40 0 1 0 105.0,124.0 A40,40 0 0 1 89.1,88.7 Z"/><path class="dg-region" fill-rule="evenodd" d="M89.1,88.7 A40,40 0 0 1 65.1,55.3 A40,40 0 0 1 105.0,60.0 A40,40 0 0 0 89.1,88.7 Z"/><path class="dg-region" fill-rule="evenodd" d="M144.9,55.3 A40,40 0 0 1 120.9,88.7 A40,40 0 0 0 105.0,60.0 A40,40 0 0 1 144.9,55.3 Z"/><path class="dg-region" fill-rule="evenodd" d="M120.9,88.7 A40,40 0 0 1 89.1,88.7 A40,40 0 0 0 105.0,124.0 A40,40 0 0 0 120.9,88.7 Z"/><path class="dg-region" fill-rule="evenodd" d="M120.9,88.7 A40,40 0 0 1 89.1,88.7 A40,40 0 0 1 105.0,60.0 A40,40 0 0 1 120.9,88.7 Z"/><circle class="dg-outline" cx="105" cy="52" r="40"/><circle class="dg-outline" cx="81" cy="92" r="40"/><circle class="dg-outline" cx="129" cy="92" r="40"/><text class="dg-t-strong" x="105" y="32" text-anchor="middle">x</text><text class="dg-t-strong" x="63" y="104" text-anchor="middle">y</text><text class="dg-t-strong" x="147" y="104" text-anchor="middle">z</text><text class="dg-t-strong" x="105" y="160" text-anchor="middle">x + y</text><circle class="dg-cell" cx="315" cy="52" r="40"/><circle class="dg-cell" cx="291" cy="92" r="40"/><circle class="dg-cell" cx="339" cy="92" r="40"/><path class="dg-region" fill-rule="evenodd" d="M275.1,55.3 A40,40 0 1 1 354.9,55.3 A40,40 0 0 0 315.0,60.0 A40,40 0 0 0 275.1,55.3 Z"/><path class="dg-region" fill-rule="evenodd" d="M354.9,55.3 A40,40 0 0 1 330.9,88.7 A40,40 0 0 1 315.0,124.0 A40,40 0 1 0 354.9,55.3 Z"/><path class="dg-region" fill-rule="evenodd" d="M299.1,88.7 A40,40 0 0 1 275.1,55.3 A40,40 0 0 1 315.0,60.0 A40,40 0 0 0 299.1,88.7 Z"/><path class="dg-region" fill-rule="evenodd" d="M354.9,55.3 A40,40 0 0 1 330.9,88.7 A40,40 0 0 0 315.0,60.0 A40,40 0 0 1 354.9,55.3 Z"/><path class="dg-region" fill-rule="evenodd" d="M330.9,88.7 A40,40 0 0 1 299.1,88.7 A40,40 0 0 0 315.0,124.0 A40,40 0 0 0 330.9,88.7 Z"/><path class="dg-region" fill-rule="evenodd" d="M330.9,88.7 A40,40 0 0 1 299.1,88.7 A40,40 0 0 1 315.0,60.0 A40,40 0 0 1 330.9,88.7 Z"/><circle class="dg-outline" cx="315" cy="52" r="40"/><circle class="dg-outline" cx="291" cy="92" r="40"/><circle class="dg-outline" cx="339" cy="92" r="40"/><text class="dg-t-strong" x="315" y="32" text-anchor="middle">x</text><text class="dg-t-strong" x="273" y="104" text-anchor="middle">y</text><text class="dg-t-strong" x="357" y="104" text-anchor="middle">z</text><text class="dg-t-strong" x="315" y="160" text-anchor="middle">x + z</text><circle class="dg-cell" cx="525" cy="52" r="40"/><circle class="dg-cell" cx="501" cy="92" r="40"/><circle class="dg-cell" cx="549" cy="92" r="40"/><path class="dg-region-c" fill-rule="evenodd" d="M485.1,55.3 A40,40 0 1 1 564.9,55.3 A40,40 0 0 0 525.0,60.0 A40,40 0 0 0 485.1,55.3 Z"/><path class="dg-region-c" fill-rule="evenodd" d="M509.1,88.7 A40,40 0 0 1 485.1,55.3 A40,40 0 0 1 525.0,60.0 A40,40 0 0 0 509.1,88.7 Z"/><path class="dg-region-c" fill-rule="evenodd" d="M564.9,55.3 A40,40 0 0 1 540.9,88.7 A40,40 0 0 0 525.0,60.0 A40,40 0 0 1 564.9,55.3 Z"/><path class="dg-region-c" fill-rule="evenodd" d="M540.9,88.7 A40,40 0 0 1 509.1,88.7 A40,40 0 0 1 525.0,60.0 A40,40 0 0 1 540.9,88.7 Z"/><path class="dg-region-c" fill-rule="evenodd" d="M540.9,88.7 A40,40 0 0 1 509.1,88.7 A40,40 0 0 0 525.0,124.0 A40,40 0 0 0 540.9,88.7 Z"/><circle class="dg-outline" cx="525" cy="52" r="40"/><circle class="dg-outline" cx="501" cy="92" r="40"/><circle class="dg-outline" cx="549" cy="92" r="40"/><text class="dg-t-strong" x="525" y="32" text-anchor="middle">x</text><text class="dg-t-strong" x="483" y="104" text-anchor="middle">y</text><text class="dg-t-strong" x="567" y="104" text-anchor="middle">z</text><text class="dg-t-strong" x="525" y="160" text-anchor="middle">both = x + yz</text><text class="dg-t-strong" x="210" y="78" text-anchor="middle" style="font-size:28px">·</text><text class="dg-t-strong" x="420" y="78" text-anchor="middle" style="font-size:20px">=</text></svg><figcaption>Each circle is where that variable is 1. The part shaded in both of the first two pictures is all of x, plus the overlap of y and z.</figcaption></figure>

**Worked example.** Simplify $F = xy + x\overline{y} + \overline{x}y$.

$$
\begin{aligned}
F &= x(y + \overline{y}) + \overline{x}y && \text{distributive} \\
&= x + \overline{x}y && \text{complement, identity} \\
&= (x + \overline{x})(x + y) && \text{second distributive law} \\
&= x + y
\end{aligned}
$$

## 3. Canonical forms

A **minterm** is a product containing every variable once, complemented or not. Each minterm is 1 for exactly one input row. A **maxterm** is a sum of every variable once, and is 0 for exactly one row.

- **Sum of products (SOP), or disjunctive normal form:** OR together the minterms of the rows where $F = 1$.
- **Product of sums (POS), or conjunctive normal form:** AND together the maxterms of the rows where $F = 0$. In a maxterm, a variable is complemented when it is 1 in that row.

**Example.** $F(x, y, z)$ is 1 exactly when at least two inputs are 1 (the majority function).

| Row | $x$ | $y$ | $z$ | $F$ | Minterm |
|---|---|---|---|---|---|
| 3 | 0 | 1 | 1 | 1 | $\overline{x}yz$ |
| 5 | 1 | 0 | 1 | 1 | $x\overline{y}z$ |
| 6 | 1 | 1 | 0 | 1 | $xy\overline{z}$ |
| 7 | 1 | 1 | 1 | 1 | $xyz$ |

All other rows give 0. So

$$
F = \overline{x}yz + x\overline{y}z + xy\overline{z} + xyz = \sum m(3, 5, 6, 7)
$$

which simplifies to $F = xy + yz + xz$.

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,560px)" class="dg" viewBox="0 0 500 310" role="img" aria-labelledby="dm-major-t"><title id="dm-major-t">Venn diagram of the majority function: the four regions where at least two variables are 1.</title><defs><marker id="ah-dm-major" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-dm-major-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-dm-major-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><circle class="dg-cell" cx="200" cy="118" r="85"/><circle class="dg-cell" cx="300" cy="118" r="85"/><circle class="dg-cell" cx="250" cy="202" r="85"/><path class="dg-region-c" fill-rule="evenodd" d="M250.0,49.3 A85,85 0 0 1 284.8,124.4 A85,85 0 0 0 215.2,124.4 A85,85 0 0 1 250.0,49.3 Z"/><path class="dg-region-c" fill-rule="evenodd" d="M250.0,186.7 A85,85 0 0 1 165.2,195.6 A85,85 0 0 1 215.2,124.4 A85,85 0 0 0 250.0,186.7 Z"/><path class="dg-region-c" fill-rule="evenodd" d="M284.8,124.4 A85,85 0 0 1 250.0,186.7 A85,85 0 0 0 334.8,195.6 A85,85 0 0 0 284.8,124.4 Z"/><path class="dg-region-c" fill-rule="evenodd" d="M284.8,124.4 A85,85 0 0 1 250.0,186.7 A85,85 0 0 1 215.2,124.4 A85,85 0 0 1 284.8,124.4 Z"/><circle class="dg-outline" cx="200" cy="118" r="85"/><circle class="dg-outline" cx="300" cy="118" r="85"/><circle class="dg-outline" cx="250" cy="202" r="85"/><text class="dg-t-strong" x="250" y="80" text-anchor="middle">m6</text><text class="dg-t-strong" x="190" y="172" text-anchor="middle">m5</text><text class="dg-t-strong" x="310" y="172" text-anchor="middle">m3</text><text class="dg-t-strong" x="250" y="145" text-anchor="middle">m7</text><text class="dg-t-a" x="100" y="60" text-anchor="middle" style="font-size:18px">x</text><text class="dg-t-a" x="400" y="60" text-anchor="middle" style="font-size:18px">y</text><text class="dg-t-a" x="350" y="262" text-anchor="middle" style="font-size:18px">z</text></svg><figcaption>The four minterms fill the three overlaps. m6 and m7 together are the overlap xy, m5 and m7 are xz, and m3 and m7 are yz, which gives F = xy + yz + xz.</figcaption></figure>

## 4. Functional completeness

A set of operations is **functionally complete** if every Boolean function can be built from it.

- $\{+, \cdot, \overline{\phantom{x}}\}$ is complete: the SOP form uses only these.
- $\{\cdot, \overline{\phantom{x}}\}$ is complete, because De Morgan gives $x + y = \overline{\overline{x}\,\overline{y}}$. Similarly $\{+, \overline{\phantom{x}}\}$.
- **NAND alone** is complete: $\overline{x} = x \uparrow x$, and AND and OR follow. The same holds for **NOR**.

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,717px)" class="dg" viewBox="0 0 640 215" role="img" aria-labelledby="dm-nand-t"><title id="dm-nand-t">NOT, AND and OR built from NAND gates.</title><defs><marker id="ah-dm-nand" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-dm-nand-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-dm-nand-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><path class="dg-line" d="M22,90 L40,90"/><path class="dg-line" d="M55,80 L40,80 L40,100 L55,100"/><path class="dg-line" d="M107,90 L125,90"/><path class="dg-line" d="M182,78 L205,78"/><path class="dg-line" d="M182,102 L205,102"/><path class="dg-line" d="M257,90 L273,90"/><path class="dg-line" d="M289,80 L273,80 L273,100 L289,100"/><path class="dg-line" d="M341,90 L355,90"/><path class="dg-line" d="M432,50 L445,50"/><path class="dg-line" d="M460,40 L445,40 L445,60 L460,60"/><path class="dg-line" d="M512,50 L526,50 L526,80 L542,80"/><path class="dg-line" d="M432,130 L445,130"/><path class="dg-line" d="M460,120 L445,120 L445,140 L460,140"/><path class="dg-line" d="M512,130 L526,130 L526,100 L542,100"/><path class="dg-line" d="M594,90 L604,90"/><text class="dg-t-strong" x="12" y="90" text-anchor="middle">x</text><path class="dg-cell-a" d="M55,70 h22 a20,20 0 0 1 0,40 h-22 Z"/><circle class="dg-cell-a" cx="102" cy="90" r="5"/><text class="dg-t-strong" x="135" y="90" text-anchor="middle"><tspan text-decoration="overline">x</tspan></text><text class="dg-t-strong" x="172" y="78" text-anchor="middle">x</text><text class="dg-t-strong" x="172" y="102" text-anchor="middle">y</text><path class="dg-cell-a" d="M205,70 h22 a20,20 0 0 1 0,40 h-22 Z"/><circle class="dg-cell-a" cx="252" cy="90" r="5"/><path class="dg-cell-a" d="M289,70 h22 a20,20 0 0 1 0,40 h-22 Z"/><circle class="dg-cell-a" cx="336" cy="90" r="5"/><text class="dg-t-strong" x="369" y="90" text-anchor="middle">xy</text><text class="dg-t-strong" x="422" y="50" text-anchor="middle">x</text><path class="dg-cell-a" d="M460,30 h22 a20,20 0 0 1 0,40 h-22 Z"/><circle class="dg-cell-a" cx="507" cy="50" r="5"/><text class="dg-t-strong" x="422" y="130" text-anchor="middle">y</text><path class="dg-cell-a" d="M460,110 h22 a20,20 0 0 1 0,40 h-22 Z"/><circle class="dg-cell-a" cx="507" cy="130" r="5"/><path class="dg-cell-a" d="M542,70 h22 a20,20 0 0 1 0,40 h-22 Z"/><circle class="dg-cell-a" cx="589" cy="90" r="5"/><text class="dg-t-strong" x="620" y="90" text-anchor="middle" style="font-size:13px">x+y</text><text class="dg-t-strong" x="75" y="180" text-anchor="middle">NOT</text><text class="dg-t-muted" x="75" y="201" text-anchor="middle">1 gate</text><text class="dg-t-strong" x="270" y="180" text-anchor="middle">AND</text><text class="dg-t-muted" x="270" y="201" text-anchor="middle">2 gates</text><text class="dg-t-strong" x="530" y="180" text-anchor="middle">OR</text><text class="dg-t-muted" x="530" y="201" text-anchor="middle">3 gates</text></svg><figcaption>A NAND with its inputs tied together is a NOT. AND is NAND followed by NOT. OR inverts both inputs first, which works by De Morgan.</figcaption></figure>

That is why real chips can be built entirely from NAND gates.

## Summary

- Boolean algebra uses 0 and 1 with OR ($+$), AND ($\cdot$) and complement; $1 + 1 = 1$.
- Its laws mirror those of logic and come in dual pairs; watch out for $x + yz = (x + y)(x + z)$.
- Any function equals the sum of its minterms (rows where it is 1) or the product of its maxterms (rows where it is 0).
- NAND, or NOR, alone is functionally complete.

## Check yourself

<details>
<summary>Simplify x + x̄y.</summary>

$x + \overline{x}y = (x + \overline{x})(x + y) = x + y$.
</details>

<details>
<summary>How many Boolean functions of 3 variables are there?</summary>

$2^{2^3} = 2^8 = 256$.
</details>

<details>
<summary>Express NOT x and x AND y using only NAND.</summary>

$\overline{x} = x \uparrow x$, and $xy = \overline{x \uparrow y} = (x \uparrow y) \uparrow (x \uparrow y)$.
</details>
