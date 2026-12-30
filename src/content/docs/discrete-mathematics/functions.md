---
title: Functions
description: Domain, codomain and range, injective, surjective and bijective functions, inverses and composition, floor and ceiling, and counting functions between finite sets.
sidebar:
  label: "5. Functions"
  order: 5
lesson:
  module: Sets, functions and relations
  prerequisites:
    - label: Sets
      link: /discrete-mathematics/sets/
  outcomes:
    - Decide whether a function is one-to-one, onto, or both
    - Find the composition of two functions and the inverse of a bijection
    - Count the functions, one-to-one functions and onto functions between two finite sets
  keyIdea: >-
    A **function** $f: A \to B$ assigns exactly one output in $B$ to every input in $A$. It is **one-to-one** if different inputs give different outputs, **onto** if every element of $B$ is hit, and a **bijection** if both; only bijections have inverses.
---

## 1. What a function is

A function $f: A \to B$ assigns to **each** element of $A$ **exactly one** element of $B$.

- $A$ is the **domain** and $B$ the **codomain**.
- $f(a)$ is the **image** of $a$; $a$ is a **preimage** of $f(a)$.
- The **range** is the set of outputs actually used: $\{f(a) : a \in A\} \subseteq B$.

**Example.** $f: \mathbb{Z} \to \mathbb{Z}$, $f(x) = x^2$. The codomain is $\mathbb{Z}$, but the range is $\{0, 1, 4, 9, \dots\}$.

A rule fails to be a function if some input has **no** output, or **more than one**.

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,706px)" class="dg" viewBox="0 0 630 250" role="img" aria-labelledby="dm-func-t"><title id="dm-func-t">A valid function, and two rules that are not functions.</title><defs><marker id="ah-dm-func" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-dm-func-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-dm-func-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><ellipse class="dg-cell" cx="37" cy="115" rx="30" ry="85"/><ellipse class="dg-cell" cx="163" cy="115" rx="30" ry="85"/><line class="dg-line-a" x1="51" y1="55" x2="148" y2="55" marker-end="url(#ah-dm-func-a)"/><line class="dg-line-a" x1="51" y1="115" x2="148" y2="115" marker-end="url(#ah-dm-func-a)"/><line class="dg-line-a" x1="50.3" y1="172.1" x2="148.9" y2="118.4" marker-end="url(#ah-dm-func-a)"/><ellipse class="dg-cell" cx="252" cy="115" rx="30" ry="85"/><ellipse class="dg-cell" cx="378" cy="115" rx="30" ry="85"/><line class="dg-line-a" x1="266" y1="55" x2="363" y2="55" marker-end="url(#ah-dm-func-a)"/><line class="dg-line-a" x1="266" y1="115" x2="363" y2="115" marker-end="url(#ah-dm-func-a)"/><ellipse class="dg-cell" cx="467" cy="115" rx="30" ry="85"/><ellipse class="dg-cell" cx="593" cy="115" rx="30" ry="85"/><line class="dg-line-b" x1="481" y1="55" x2="578" y2="55" marker-end="url(#ah-dm-func-b)"/><line class="dg-line-b" x1="480.3" y1="57.9" x2="578.9" y2="111.6" marker-end="url(#ah-dm-func-b)"/><line class="dg-line-a" x1="481" y1="115" x2="578" y2="115" marker-end="url(#ah-dm-func-a)"/><line class="dg-line-a" x1="481" y1="175" x2="578" y2="175" marker-end="url(#ah-dm-func-a)"/><text class="dg-t-strong" x="27" y="55" text-anchor="middle">a</text><circle class="dg-head" cx="45" cy="55" r="4.5"/><text class="dg-t-strong" x="27" y="115" text-anchor="middle">b</text><circle class="dg-head" cx="45" cy="115" r="4.5"/><text class="dg-t-strong" x="27" y="175" text-anchor="middle">c</text><circle class="dg-head" cx="45" cy="175" r="4.5"/><text class="dg-t-c" x="173" y="55" text-anchor="middle">1</text><circle class="dg-head" cx="155" cy="55" r="4.5"/><text class="dg-t-c" x="173" y="115" text-anchor="middle">2</text><circle class="dg-head" cx="155" cy="115" r="4.5"/><text class="dg-t-strong" x="173" y="175" text-anchor="middle">3</text><circle class="dg-head" cx="155" cy="175" r="4.5"/><text class="dg-t-muted" x="37" y="17" text-anchor="middle">A</text><text class="dg-t-muted" x="163" y="17" text-anchor="middle">B</text><text class="dg-t-strong" x="100" y="220" text-anchor="middle">function</text><text class="dg-t-muted" x="100" y="240" text-anchor="middle">range {1, 2}, 3 is unused</text><text class="dg-t-strong" x="242" y="55" text-anchor="middle">a</text><circle class="dg-head" cx="260" cy="55" r="4.5"/><text class="dg-t-strong" x="242" y="115" text-anchor="middle">b</text><circle class="dg-head" cx="260" cy="115" r="4.5"/><text class="dg-t-b" x="242" y="175" text-anchor="middle">c</text><circle class="dg-head" cx="260" cy="175" r="4.5"/><text class="dg-t-strong" x="388" y="55" text-anchor="middle">1</text><circle class="dg-head" cx="370" cy="55" r="4.5"/><text class="dg-t-strong" x="388" y="115" text-anchor="middle">2</text><circle class="dg-head" cx="370" cy="115" r="4.5"/><text class="dg-t-strong" x="388" y="175" text-anchor="middle">3</text><circle class="dg-head" cx="370" cy="175" r="4.5"/><text class="dg-t-muted" x="252" y="17" text-anchor="middle">A</text><text class="dg-t-muted" x="378" y="17" text-anchor="middle">B</text><text class="dg-t-strong" x="315" y="220" text-anchor="middle">not a function</text><text class="dg-t-muted" x="315" y="240" text-anchor="middle">c has no output</text><text class="dg-t-b" x="457" y="55" text-anchor="middle">a</text><circle class="dg-head" cx="475" cy="55" r="4.5"/><text class="dg-t-strong" x="457" y="115" text-anchor="middle">b</text><circle class="dg-head" cx="475" cy="115" r="4.5"/><text class="dg-t-strong" x="457" y="175" text-anchor="middle">c</text><circle class="dg-head" cx="475" cy="175" r="4.5"/><text class="dg-t-strong" x="603" y="55" text-anchor="middle">1</text><circle class="dg-head" cx="585" cy="55" r="4.5"/><text class="dg-t-strong" x="603" y="115" text-anchor="middle">2</text><circle class="dg-head" cx="585" cy="115" r="4.5"/><text class="dg-t-strong" x="603" y="175" text-anchor="middle">3</text><circle class="dg-head" cx="585" cy="175" r="4.5"/><text class="dg-t-muted" x="467" y="17" text-anchor="middle">A</text><text class="dg-t-muted" x="593" y="17" text-anchor="middle">B</text><text class="dg-t-strong" x="530" y="220" text-anchor="middle">not a function</text><text class="dg-t-muted" x="530" y="240" text-anchor="middle">a has two outputs</text></svg><figcaption>Every input needs exactly one arrow. It is fine for outputs to be shared or unused: the range is the part of the codomain that is hit.</figcaption></figure>

## 2. One-to-one, onto and bijective

| Property | Also called | Definition | Test |
|---|---|---|---|
| One-to-one | injective | $f(a_1) = f(a_2) \Rightarrow a_1 = a_2$ | no output is hit twice |
| Onto | surjective | every $b \in B$ has some $a$ with $f(a) = b$ | range = codomain |
| Bijective | one-to-one correspondence | both of the above | every output hit exactly once |

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,717px)" class="dg" viewBox="0 0 640 235" role="img" aria-labelledby="dm-inj-t"><title id="dm-inj-t">Four arrow diagrams: one-to-one only, onto only, bijection, neither.</title><defs><marker id="ah-dm-inj" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-dm-inj-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-dm-inj-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><ellipse class="dg-cell" cx="32" cy="95" rx="28" ry="85"/><ellipse class="dg-cell" cx="128" cy="95" rx="28" ry="85"/><line class="dg-line-a" x1="46" y1="35" x2="113" y2="35" marker-end="url(#ah-dm-inj-a)"/><line class="dg-line-a" x1="45.8" y1="96.5" x2="113.2" y2="113.3" marker-end="url(#ah-dm-inj-a)"/><line class="dg-line-a" x1="46" y1="155" x2="113" y2="155" marker-end="url(#ah-dm-inj-a)"/><ellipse class="dg-cell" cx="192" cy="95" rx="28" ry="85"/><ellipse class="dg-cell" cx="288" cy="95" rx="28" ry="85"/><line class="dg-line-a" x1="206" y1="35" x2="273" y2="35" marker-end="url(#ah-dm-inj-a)"/><line class="dg-line-a" x1="205.8" y1="76.5" x2="273.2" y2="93.3" marker-end="url(#ah-dm-inj-a)"/><line class="dg-line-a" x1="205.8" y1="113.5" x2="273.2" y2="96.7" marker-end="url(#ah-dm-inj-a)"/><line class="dg-line-a" x1="206" y1="155" x2="273" y2="155" marker-end="url(#ah-dm-inj-a)"/><ellipse class="dg-cell" cx="352" cy="95" rx="28" ry="85"/><ellipse class="dg-cell" cx="448" cy="95" rx="28" ry="85"/><line class="dg-line-a" x1="364.8" y1="38.6" x2="434.4" y2="90.8" marker-end="url(#ah-dm-inj-a)"/><line class="dg-line-a" x1="364.8" y1="91.4" x2="434.4" y2="39.2" marker-end="url(#ah-dm-inj-a)"/><line class="dg-line-a" x1="366" y1="155" x2="433" y2="155" marker-end="url(#ah-dm-inj-a)"/><ellipse class="dg-cell" cx="512" cy="95" rx="28" ry="85"/><ellipse class="dg-cell" cx="608" cy="95" rx="28" ry="85"/><line class="dg-line-a" x1="526" y1="35" x2="593" y2="35" marker-end="url(#ah-dm-inj-a)"/><line class="dg-line-a" x1="524.8" y1="91.4" x2="594.4" y2="39.2" marker-end="url(#ah-dm-inj-a)"/><line class="dg-line-a" x1="524.8" y1="151.4" x2="594.4" y2="99.2" marker-end="url(#ah-dm-inj-a)"/><text class="dg-t-strong" x="22" y="35" text-anchor="middle">a</text><circle class="dg-head" cx="40" cy="35" r="4.5"/><text class="dg-t-strong" x="22" y="95" text-anchor="middle">b</text><circle class="dg-head" cx="40" cy="95" r="4.5"/><text class="dg-t-strong" x="22" y="155" text-anchor="middle">c</text><circle class="dg-head" cx="40" cy="155" r="4.5"/><text class="dg-t-strong" x="138" y="35" text-anchor="middle">1</text><circle class="dg-head" cx="120" cy="35" r="4.5"/><text class="dg-t-strong" x="138" y="75" text-anchor="middle">2</text><circle class="dg-head" cx="120" cy="75" r="4.5"/><text class="dg-t-strong" x="138" y="115" text-anchor="middle">3</text><circle class="dg-head" cx="120" cy="115" r="4.5"/><text class="dg-t-strong" x="138" y="155" text-anchor="middle">4</text><circle class="dg-head" cx="120" cy="155" r="4.5"/><text class="dg-t-strong" x="80" y="200" text-anchor="middle">one-to-one only</text><text class="dg-t-muted" x="80" y="220" text-anchor="middle">2 is never hit</text><text class="dg-t-strong" x="182" y="35" text-anchor="middle">a</text><circle class="dg-head" cx="200" cy="35" r="4.5"/><text class="dg-t-strong" x="182" y="75" text-anchor="middle">b</text><circle class="dg-head" cx="200" cy="75" r="4.5"/><text class="dg-t-strong" x="182" y="115" text-anchor="middle">c</text><circle class="dg-head" cx="200" cy="115" r="4.5"/><text class="dg-t-strong" x="182" y="155" text-anchor="middle">d</text><circle class="dg-head" cx="200" cy="155" r="4.5"/><text class="dg-t-strong" x="298" y="35" text-anchor="middle">1</text><circle class="dg-head" cx="280" cy="35" r="4.5"/><text class="dg-t-strong" x="298" y="95" text-anchor="middle">2</text><circle class="dg-head" cx="280" cy="95" r="4.5"/><text class="dg-t-strong" x="298" y="155" text-anchor="middle">3</text><circle class="dg-head" cx="280" cy="155" r="4.5"/><text class="dg-t-strong" x="240" y="200" text-anchor="middle">onto only</text><text class="dg-t-muted" x="240" y="220" text-anchor="middle">2 is hit twice</text><text class="dg-t-strong" x="342" y="35" text-anchor="middle">a</text><circle class="dg-head" cx="360" cy="35" r="4.5"/><text class="dg-t-strong" x="342" y="95" text-anchor="middle">b</text><circle class="dg-head" cx="360" cy="95" r="4.5"/><text class="dg-t-strong" x="342" y="155" text-anchor="middle">c</text><circle class="dg-head" cx="360" cy="155" r="4.5"/><text class="dg-t-strong" x="458" y="35" text-anchor="middle">1</text><circle class="dg-head" cx="440" cy="35" r="4.5"/><text class="dg-t-strong" x="458" y="95" text-anchor="middle">2</text><circle class="dg-head" cx="440" cy="95" r="4.5"/><text class="dg-t-strong" x="458" y="155" text-anchor="middle">3</text><circle class="dg-head" cx="440" cy="155" r="4.5"/><text class="dg-t-strong" x="400" y="200" text-anchor="middle">bijection</text><text class="dg-t-muted" x="400" y="220" text-anchor="middle">each hit exactly once</text><text class="dg-t-strong" x="502" y="35" text-anchor="middle">a</text><circle class="dg-head" cx="520" cy="35" r="4.5"/><text class="dg-t-strong" x="502" y="95" text-anchor="middle">b</text><circle class="dg-head" cx="520" cy="95" r="4.5"/><text class="dg-t-strong" x="502" y="155" text-anchor="middle">c</text><circle class="dg-head" cx="520" cy="155" r="4.5"/><text class="dg-t-strong" x="618" y="35" text-anchor="middle">1</text><circle class="dg-head" cx="600" cy="35" r="4.5"/><text class="dg-t-strong" x="618" y="95" text-anchor="middle">2</text><circle class="dg-head" cx="600" cy="95" r="4.5"/><text class="dg-t-strong" x="618" y="155" text-anchor="middle">3</text><circle class="dg-head" cx="600" cy="155" r="4.5"/><text class="dg-t-strong" x="560" y="200" text-anchor="middle">neither</text><text class="dg-t-muted" x="560" y="220" text-anchor="middle">1 hit twice, 3 missed</text></svg><figcaption>Look at the right-hand side. One-to-one: no point has two arrows coming in. Onto: no point is left without an arrow.</figcaption></figure>

**Examples** with domain and codomain as stated:

| Function | One-to-one? | Onto? |
|---|---|---|
| $f: \mathbb{Z} \to \mathbb{Z}$, $f(x) = x + 1$ | Yes | Yes (bijection) |
| $f: \mathbb{Z} \to \mathbb{Z}$, $f(x) = 2x$ | Yes | No: odd numbers are missed |
| $f: \mathbb{Z} \to \mathbb{Z}$, $f(x) = x^2$ | No: $f(2) = f(-2)$ | No: negatives are missed |
| $f: \mathbb{R} \to \mathbb{R}$, $f(x) = x^3$ | Yes | Yes (bijection) |

**Proving one-to-one.** For $f(x) = 3x + 5$: suppose $3a + 5 = 3b + 5$; then $3a = 3b$, so $a = b$.

**Proving onto.** For $f: \mathbb{R} \to \mathbb{R}$, $f(x) = 3x + 5$: given any $y$, take $x = (y - 5)/3$; then $f(x) = y$.

For finite sets with $|A| = |B|$, one-to-one and onto are equivalent: either implies the other.

## 3. Inverses and composition

If $f: A \to B$ is a bijection, its **inverse** $f^{-1}: B \to A$ sends each $b$ back to the unique $a$ with $f(a) = b$. Only bijections have inverses.

**Example.** $f(x) = 3x + 5$ has inverse $f^{-1}(y) = (y - 5)/3$.

The **composition** of $g: A \to B$ and $f: B \to C$ is $(f \circ g)(x) = f(g(x))$: apply $g$ first.

**Example.** $f(x) = x^2$, $g(x) = x + 1$:

- $(f \circ g)(x) = (x + 1)^2$
- $(g \circ f)(x) = x^2 + 1$

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,627px)" class="dg" viewBox="0 0 560 230" role="img" aria-labelledby="dm-comp-t"><title id="dm-comp-t">Composition: g sends 1 to 2, then f sends 2 to 4, so f after g sends 1 to 4.</title><defs><marker id="ah-dm-comp" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-dm-comp-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-dm-comp-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><ellipse class="dg-cell" cx="70" cy="95" rx="42" ry="78"/><ellipse class="dg-cell" cx="280" cy="95" rx="42" ry="78"/><ellipse class="dg-cell" cx="490" cy="95" rx="42" ry="78"/><line class="dg-line-a" x1="88" y1="50" x2="262" y2="50" marker-end="url(#ah-dm-comp-a)"/><line class="dg-line-b" x1="298" y1="50" x2="470" y2="50" marker-end="url(#ah-dm-comp-b)"/><line class="dg-line-a" x1="88" y1="95" x2="262" y2="95" marker-end="url(#ah-dm-comp-a)"/><line class="dg-line-b" x1="298" y1="95" x2="470" y2="95" marker-end="url(#ah-dm-comp-b)"/><line class="dg-line-a" x1="88" y1="140" x2="262" y2="140" marker-end="url(#ah-dm-comp-a)"/><line class="dg-line-b" x1="298" y1="140" x2="470" y2="140" marker-end="url(#ah-dm-comp-b)"/><path class="dg-line" d="M70,176 C130,222 430,222 488,177" marker-end="url(#ah-dm-comp)"/><text class="dg-t-strong" x="70" y="50" text-anchor="middle">1</text><text class="dg-t-strong" x="70" y="95" text-anchor="middle">2</text><text class="dg-t-strong" x="70" y="140" text-anchor="middle">3</text><text class="dg-t-strong" x="280" y="50" text-anchor="middle">2</text><text class="dg-t-strong" x="280" y="95" text-anchor="middle">3</text><text class="dg-t-strong" x="280" y="140" text-anchor="middle">4</text><text class="dg-t-strong" x="490" y="50" text-anchor="middle">4</text><text class="dg-t-strong" x="490" y="95" text-anchor="middle">9</text><text class="dg-t-strong" x="490" y="140" text-anchor="middle">16</text><text class="dg-t-a" x="175" y="30" text-anchor="middle">g(x) = x + 1</text><text class="dg-t-b" x="385" y="30" text-anchor="middle">f(x) = x²</text><text class="dg-t-strong" x="280" y="194" text-anchor="middle">(f ∘ g)(x) = (x + 1)²</text></svg><figcaption>f ∘ g means g first, then f. Follow 1: g sends it to 2, and f sends 2 to 4.</figcaption></figure>

Composition is **not** commutative in general, but it is associative.

## 4. Floor and ceiling

- $\lfloor x \rfloor$ (**floor**): the largest integer $\le x$. $\lfloor 2.7 \rfloor = 2$, $\lfloor -2.7 \rfloor = -3$.
- $\lceil x \rceil$ (**ceiling**): the smallest integer $\ge x$. $\lceil 2.1 \rceil = 3$, $\lceil -2.1 \rceil = -2$.

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,717px)" class="dg" viewBox="0 0 640 130" role="img" aria-labelledby="dm-floor-t"><title id="dm-floor-t">Number line: floor moves left, ceiling moves right.</title><defs><marker id="ah-dm-floor" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-dm-floor-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-dm-floor-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line" x1="10" y1="80" x2="630" y2="80"/><line class="dg-line" x1="24" y1="74" x2="24" y2="86"/><line class="dg-line" x1="98" y1="74" x2="98" y2="86"/><line class="dg-line" x1="172" y1="74" x2="172" y2="86"/><line class="dg-line" x1="246" y1="74" x2="246" y2="86"/><line class="dg-line" x1="320" y1="74" x2="320" y2="86"/><line class="dg-line" x1="394" y1="74" x2="394" y2="86"/><line class="dg-line" x1="468" y1="74" x2="468" y2="86"/><line class="dg-line" x1="542" y1="74" x2="542" y2="86"/><line class="dg-line" x1="616" y1="74" x2="616" y2="86"/><path class="dg-line-a" d="M120.2,72 Q109.1,38 98.0,70" marker-end="url(#ah-dm-floor-a)"/><path class="dg-line-b" d="M120.2,72 Q146.1,38 172.0,70" marker-end="url(#ah-dm-floor-b)"/><path class="dg-line-a" d="M519.8,72 Q493.9,38 468.0,70" marker-end="url(#ah-dm-floor-a)"/><path class="dg-line-b" d="M519.8,72 Q530.9,38 542.0,70" marker-end="url(#ah-dm-floor-b)"/><text class="dg-t-muted" x="24" y="102" text-anchor="middle">−4</text><text class="dg-t-strong" x="98" y="102" text-anchor="middle">−3</text><text class="dg-t-strong" x="172" y="102" text-anchor="middle">−2</text><text class="dg-t-muted" x="246" y="102" text-anchor="middle">−1</text><text class="dg-t-muted" x="320" y="102" text-anchor="middle">0</text><text class="dg-t-muted" x="394" y="102" text-anchor="middle">1</text><text class="dg-t-strong" x="468" y="102" text-anchor="middle">2</text><text class="dg-t-strong" x="542" y="102" text-anchor="middle">3</text><text class="dg-t-muted" x="616" y="102" text-anchor="middle">4</text><circle class="dg-head-b" cx="120.2" cy="80" r="5.5"/><text class="dg-t-b" x="120.2" y="122" text-anchor="middle">−2.7</text><text class="dg-t-a" x="92" y="38" text-anchor="middle">floor</text><text class="dg-t-b" x="180" y="38">ceiling</text><circle class="dg-head-b" cx="519.8" cy="80" r="5.5"/><text class="dg-t-b" x="519.8" y="122" text-anchor="middle">2.7</text><text class="dg-t-a" x="462" y="38" text-anchor="end">floor</text><text class="dg-t-b" x="550" y="38" text-anchor="middle">ceiling</text></svg><figcaption>Floor always moves left and ceiling always moves right. That is why ⌊−2.7⌋ is −3, not −2.</figcaption></figure>

They appear throughout algorithm analysis, for example $\lfloor \log_2 n \rfloor + 1$ bits to write $n$, or $\lceil n/k \rceil$ in the pigeonhole principle.

## 5. Counting functions

Let $|A| = m$ and $|B| = n$.

| Count | Formula | Why |
|---|---|---|
| All functions $A \to B$ | $n^m$ | each of the $m$ inputs has $n$ choices |
| One-to-one functions ($m \le n$) | $n(n-1)\cdots(n-m+1) = \dfrac{n!}{(n-m)!}$ | each input needs an unused output |
| Bijections ($m = n$) | $n!$ | arrangements of the outputs |
| Onto functions | $\displaystyle\sum_{k=0}^{n} (-1)^k \binom{n}{k} (n - k)^m$ | inclusion–exclusion on missed outputs |

**Example.** $|A| = 3$, $|B| = 2$: $2^3 = 8$ functions, no one-to-one functions (3 inputs cannot fit into 2 outputs without repeats), and $2^3 - 2 = 6$ onto functions (all except the two constant functions).

## Summary

- A function gives every input exactly one output; the range may be smaller than the codomain.
- One-to-one means no output is reused; onto means every output is used; bijective means both.
- Only bijections have inverses; composition $f \circ g$ applies $g$ first.
- There are $n^m$ functions from an $m$-set to an $n$-set, and $n!/(n-m)!$ of them are one-to-one.

## Check yourself

<details>
<summary>Is f: ℕ → ℕ, f(n) = n + 1 onto?</summary>

No, if $\mathbb{N}$ starts at 0 (or at 1): the first natural number has no preimage. It is one-to-one, though, which shows that for infinite sets one-to-one does not imply onto.
</details>

<details>
<summary>How many functions are there from a 4-element set to a 3-element set? How many are one-to-one?</summary>

$3^4 = 81$ functions, and none are one-to-one, since 4 inputs cannot map to distinct outputs among 3.
</details>

<details>
<summary>If f ∘ g is one-to-one, must g be one-to-one?</summary>

Yes. If $g(a) = g(b)$ then $f(g(a)) = f(g(b))$, so $a = b$ because $f \circ g$ is one-to-one.
</details>
