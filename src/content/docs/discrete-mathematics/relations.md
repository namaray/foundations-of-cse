---
title: Relations
description: Properties of relations, matrix and digraph representations, closures and Warshall's algorithm, equivalence relations and partitions, partial orders, Hasse diagrams and lattices.
sidebar:
  label: "6. Relations"
  order: 6
lesson:
  module: Sets, functions and relations
  prerequisites:
    - label: Sets
      link: /discrete-mathematics/sets/
  outcomes:
    - Test a relation for reflexivity, symmetry, antisymmetry and transitivity
    - Find the equivalence classes of an equivalence relation
    - Draw the Hasse diagram of a partial order
  keyIdea: A **relation** on a set is a set of ordered pairs. Four properties classify it. **Equivalence relations** (reflexive, symmetric, transitive) split a set into groups; **partial orders** (reflexive, antisymmetric, transitive) arrange it in a hierarchy.
---

## 1. What a relation is

A **relation** $R$ from $A$ to $B$ is a subset of $A \times B$. We write $a \,R\, b$ when $(a, b) \in R$. A relation **on** $A$ is a subset of $A \times A$.

**Example.** On $A = \{1, 2, 3, 4\}$, "divides": $R = \{(1,1), (1,2), (1,3), (1,4), \allowbreak (2,2), (2,4), (3,3), (4,4)\}$.

A set with $n$ elements has $2^{n^2}$ relations on it, one for each subset of the $n^2$ pairs.

### Representations

- **Matrix:** $M_{ij} = 1$ if $a_i \,R\, a_j$, else 0.
- **Directed graph:** one vertex per element, an arrow $a \to b$ for each pair, and a loop for $(a, a)$.

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,627px)" class="dg" viewBox="0 0 560 260" role="img" aria-labelledby="dm-divrel-t"><title id="dm-divrel-t">The relation divides on {1,2,3,4} as a matrix and as a directed graph.</title><defs><marker id="ah-dm-divrel" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-dm-divrel-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-dm-divrel-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line" x1="368" y1="75" x2="470" y2="75" marker-end="url(#ah-dm-divrel)"/><line class="dg-line" x1="350" y1="93" x2="350" y2="165" marker-end="url(#ah-dm-divrel)"/><line class="dg-line" x1="364.2" y1="86.1" x2="474.3" y2="172.6" marker-end="url(#ah-dm-divrel)"/><line class="dg-line" x1="490" y1="93" x2="490" y2="165" marker-end="url(#ah-dm-divrel)"/><path class="dg-line-b" d="M333.0,69.1 C291.0,63.9 338.9,16.0 343.4,56.1" marker-end="url(#ah-dm-divrel-b)"/><path class="dg-line-b" d="M495.9,58.0 C501.1,16.0 549.0,63.9 508.9,68.4" marker-end="url(#ah-dm-divrel-b)"/><path class="dg-line-b" d="M344.1,202.0 C338.9,244.0 291.0,196.1 331.1,191.6" marker-end="url(#ah-dm-divrel-b)"/><path class="dg-line-b" d="M507.0,190.9 C549.0,196.1 501.1,244.0 496.6,203.9" marker-end="url(#ah-dm-divrel-b)"/><text class="dg-t-a" x="75" y="38" text-anchor="middle">1</text><text class="dg-t-a" x="35" y="72" text-anchor="middle">1</text><rect class="dg-cell-b" x="54" y="51" width="42" height="42" rx="2"/><text class="dg-t-b" x="75" y="72" text-anchor="middle">1</text><rect class="dg-cell-a" x="96" y="51" width="42" height="42" rx="2"/><text class="dg-t-a" x="117" y="72" text-anchor="middle">1</text><rect class="dg-cell-a" x="138" y="51" width="42" height="42" rx="2"/><text class="dg-t-a" x="159" y="72" text-anchor="middle">1</text><rect class="dg-cell-a" x="180" y="51" width="42" height="42" rx="2"/><text class="dg-t-a" x="201" y="72" text-anchor="middle">1</text><text class="dg-t-a" x="117" y="38" text-anchor="middle">2</text><text class="dg-t-a" x="35" y="114" text-anchor="middle">2</text><rect class="dg-cell" x="54" y="93" width="42" height="42" rx="2"/><text x="75" y="114" text-anchor="middle">0</text><rect class="dg-cell-b" x="96" y="93" width="42" height="42" rx="2"/><text class="dg-t-b" x="117" y="114" text-anchor="middle">1</text><rect class="dg-cell" x="138" y="93" width="42" height="42" rx="2"/><text x="159" y="114" text-anchor="middle">0</text><rect class="dg-cell-a" x="180" y="93" width="42" height="42" rx="2"/><text class="dg-t-a" x="201" y="114" text-anchor="middle">1</text><text class="dg-t-a" x="159" y="38" text-anchor="middle">3</text><text class="dg-t-a" x="35" y="156" text-anchor="middle">3</text><rect class="dg-cell" x="54" y="135" width="42" height="42" rx="2"/><text x="75" y="156" text-anchor="middle">0</text><rect class="dg-cell" x="96" y="135" width="42" height="42" rx="2"/><text x="117" y="156" text-anchor="middle">0</text><rect class="dg-cell-b" x="138" y="135" width="42" height="42" rx="2"/><text class="dg-t-b" x="159" y="156" text-anchor="middle">1</text><rect class="dg-cell" x="180" y="135" width="42" height="42" rx="2"/><text x="201" y="156" text-anchor="middle">0</text><text class="dg-t-a" x="201" y="38" text-anchor="middle">4</text><text class="dg-t-a" x="35" y="198" text-anchor="middle">4</text><rect class="dg-cell" x="54" y="177" width="42" height="42" rx="2"/><text x="75" y="198" text-anchor="middle">0</text><rect class="dg-cell" x="96" y="177" width="42" height="42" rx="2"/><text x="117" y="198" text-anchor="middle">0</text><rect class="dg-cell" x="138" y="177" width="42" height="42" rx="2"/><text x="159" y="198" text-anchor="middle">0</text><rect class="dg-cell-b" x="180" y="177" width="42" height="42" rx="2"/><text class="dg-t-b" x="201" y="198" text-anchor="middle">1</text><text class="dg-t-strong" x="138" y="242" text-anchor="middle">matrix</text><circle class="dg-cell" cx="350" cy="75" r="18"/><text x="350" y="75" text-anchor="middle">1</text><circle class="dg-cell" cx="490" cy="75" r="18"/><text x="490" y="75" text-anchor="middle">2</text><circle class="dg-cell" cx="350" cy="185" r="18"/><text x="350" y="185" text-anchor="middle">3</text><circle class="dg-cell" cx="490" cy="185" r="18"/><text x="490" y="185" text-anchor="middle">4</text><text class="dg-t-strong" x="420" y="242" text-anchor="middle">directed graph</text></svg><ul class="dg-legend"><li><span class="dg-swatch a"></span>pair with a ≠ b</li><li><span class="dg-swatch b"></span>pair (a, a)</li></ul><figcaption>Row a, column b is 1 when a divides b. Each 1 off the diagonal is an arrow; each 1 on the diagonal is a loop.</figcaption></figure>

## 2. Properties

| Property | Definition | In the matrix | In the digraph |
|---|---|---|---|
| Reflexive | $a \,R\, a$ for every $a$ | all 1s on the diagonal | a loop at every vertex |
| Irreflexive | $a \,R\, a$ for no $a$ | all 0s on the diagonal | no loops |
| Symmetric | $a \,R\, b \Rightarrow b \,R\, a$ | $M = M^T$ | every arrow has a reverse |
| Antisymmetric | $a \,R\, b \land b \,R\, a \Rightarrow a = b$ | no pair of 1s at $(i,j)$ and $(j,i)$, $i \ne j$ | no two-way arrows between different vertices |
| Transitive | $a \,R\, b \land b \,R\, c \Rightarrow a \,R\, c$ | — | every two-step path has a shortcut |

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,717px)" class="dg" viewBox="0 0 640 185" role="img" aria-labelledby="dm-props-t"><title id="dm-props-t">Small digraphs showing reflexive, symmetric, antisymmetric and transitive.</title><defs><marker id="ah-dm-props" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-dm-props-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-dm-props-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line" x1="63" y1="85" x2="95" y2="85" marker-end="url(#ah-dm-props)"/><path class="dg-line-b" d="M37.2,68.8 C11.1,35.5 78.9,35.5 53.7,67.0" marker-end="url(#ah-dm-props-b)"/><path class="dg-line-b" d="M107.2,68.8 C81.1,35.5 148.9,35.5 123.7,67.0" marker-end="url(#ah-dm-props-b)"/><path class="dg-line-a" d="M218.9,73.6 Q244,53 269.2,72.7" marker-end="url(#ah-dm-props-a)"/><path class="dg-line-a" d="M271.1,96.4 Q246,117 220.8,97.3" marker-end="url(#ah-dm-props-a)"/><line class="dg-line-a" x1="383" y1="85" x2="425" y2="85" marker-end="url(#ah-dm-props-a)"/><line class="dg-line" x1="535.8" y1="90.6" x2="558" y2="61" marker-end="url(#ah-dm-props)"/><line class="dg-line" x1="580.8" y1="59.4" x2="603" y2="89" marker-end="url(#ah-dm-props)"/><line class="dg-line-b" x1="543" y1="105" x2="595" y2="105" marker-end="url(#ah-dm-props-b)"/><circle class="dg-cell" cx="45" cy="85" r="18"/><text x="45" y="85" text-anchor="middle">a</text><circle class="dg-cell" cx="115" cy="85" r="18"/><text x="115" y="85" text-anchor="middle">b</text><circle class="dg-cell" cx="205" cy="85" r="18"/><text x="205" y="85" text-anchor="middle">a</text><circle class="dg-cell" cx="285" cy="85" r="18"/><text x="285" y="85" text-anchor="middle">b</text><circle class="dg-cell" cx="365" cy="85" r="18"/><text x="365" y="85" text-anchor="middle">a</text><circle class="dg-cell" cx="445" cy="85" r="18"/><text x="445" y="85" text-anchor="middle">b</text><circle class="dg-cell" cx="525" cy="105" r="18"/><text x="525" y="105" text-anchor="middle">a</text><circle class="dg-cell" cx="570" cy="45" r="18"/><text x="570" y="45" text-anchor="middle">b</text><circle class="dg-cell" cx="615" cy="105" r="18"/><text x="615" y="105" text-anchor="middle">c</text><text class="dg-t-strong" x="80" y="148" text-anchor="middle">reflexive</text><text class="dg-t-muted" x="80" y="170" text-anchor="middle">loop on every vertex</text><text class="dg-t-strong" x="245" y="148" text-anchor="middle">symmetric</text><text class="dg-t-muted" x="245" y="170" text-anchor="middle">always two-way</text><text class="dg-t-strong" x="405" y="148" text-anchor="middle">antisymmetric</text><text class="dg-t-muted" x="405" y="170" text-anchor="middle">never two-way</text><text class="dg-t-strong" x="565" y="148" text-anchor="middle">transitive</text><text class="dg-t-muted" x="565" y="170" text-anchor="middle">shortcut a → c</text></svg><figcaption>What to look for in the directed graph.</figcaption></figure>

**Examples on $\mathbb{Z}$:**

| Relation | Reflexive | Symmetric | Antisymmetric | Transitive |
|---|---|---|---|---|
| $a = b$ | Yes | Yes | Yes | Yes |
| $a \le b$ | Yes | No | Yes | Yes |
| $a < b$ | No | No | Yes | Yes |
| $a \equiv b \pmod 3$ | Yes | Yes | No | Yes |
| $a \mid b$ on positive integers | Yes | No | Yes | Yes |

:::caution[Symmetric and antisymmetric are not opposites]
A relation can be both (equality) or neither ($\{(1,2), (2,1), (1,3)\}$ on $\{1,2,3\}$).
:::

## 3. Closures

The **closure** of $R$ for a property is the smallest relation containing $R$ that has the property.

- **Reflexive closure:** add $(a, a)$ for every $a$.
- **Symmetric closure:** add $(b, a)$ for every $(a, b)$.
- **Transitive closure:** add $(a, c)$ whenever $c$ is reachable from $a$ by a path. It is computed with **Warshall's algorithm** in $O(n^3)$, the same triple loop as [Floyd–Warshall](/algorithms/shortest-paths/#5-floydwarshall-all-pairs) using OR and AND instead of min and plus.

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,672px)" class="dg" viewBox="0 0 600 190" role="img" aria-labelledby="dm-closure-t"><title id="dm-closure-t">Transitive closure of 1 to 2 to 3 to 4 adds 1 to 3, 2 to 4 and 1 to 4.</title><defs><marker id="ah-dm-closure" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-dm-closure-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-dm-closure-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line" x1="53" y1="90" x2="90" y2="90" marker-end="url(#ah-dm-closure)"/><line class="dg-line" x1="128" y1="90" x2="165" y2="90" marker-end="url(#ah-dm-closure)"/><line class="dg-line" x1="203" y1="90" x2="240" y2="90" marker-end="url(#ah-dm-closure)"/><line class="dg-line" x1="358" y1="90" x2="395" y2="90" marker-end="url(#ah-dm-closure)"/><line class="dg-line" x1="433" y1="90" x2="470" y2="90" marker-end="url(#ah-dm-closure)"/><line class="dg-line" x1="508" y1="90" x2="545" y2="90" marker-end="url(#ah-dm-closure)"/><path class="dg-line-b" d="M352.6,77.2 Q414,15 475.8,76" marker-end="url(#ah-dm-closure-b)"/><path class="dg-line-b" d="M427.6,102.8 Q489,165 550.8,104" marker-end="url(#ah-dm-closure-b)"/><path class="dg-line-b" d="M351.2,75.9 Q451.5,-50 552.4,74.5" marker-end="url(#ah-dm-closure-b)"/><circle class="dg-cell" cx="35" cy="90" r="18"/><text x="35" y="90" text-anchor="middle">1</text><circle class="dg-cell" cx="110" cy="90" r="18"/><text x="110" y="90" text-anchor="middle">2</text><circle class="dg-cell" cx="185" cy="90" r="18"/><text x="185" y="90" text-anchor="middle">3</text><circle class="dg-cell" cx="260" cy="90" r="18"/><text x="260" y="90" text-anchor="middle">4</text><text class="dg-t-strong" x="147" y="172" text-anchor="middle">R</text><circle class="dg-cell" cx="340" cy="90" r="18"/><text x="340" y="90" text-anchor="middle">1</text><circle class="dg-cell" cx="415" cy="90" r="18"/><text x="415" y="90" text-anchor="middle">2</text><circle class="dg-cell" cx="490" cy="90" r="18"/><text x="490" y="90" text-anchor="middle">3</text><circle class="dg-cell" cx="565" cy="90" r="18"/><text x="565" y="90" text-anchor="middle">4</text><text class="dg-t-strong" x="452" y="172" text-anchor="middle">transitive closure of R</text></svg><figcaption>The added arrows (amber) join every pair that was already connected by a longer path.</figcaption></figure>

## 4. Equivalence relations

An **equivalence relation** is reflexive, symmetric and transitive. It behaves like "is the same as, in some respect".

The **equivalence class** of $a$ is $[a] = \{x : x \,R\, a\}$. The classes are disjoint and cover the whole set, so they form a **partition**. Conversely, every partition defines an equivalence relation ("in the same block").

**Example.** Congruence modulo 3 on $\mathbb{Z}$ has three classes:

$$
[0] = \{\dots, -3, 0, 3, 6, \dots\}, \quad [1] = \{\dots, -2, 1, 4, 7, \dots\}, \quad [2] = \{\dots, -1, 2, 5, 8, \dots\}
$$

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,627px)" class="dg" viewBox="0 0 560 185" role="img" aria-labelledby="dm-classes-t"><title id="dm-classes-t">The integers split into three classes modulo 3.</title><defs><marker id="ah-dm-classes" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-dm-classes-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-dm-classes-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><rect class="dg-cell-a" x="10" y="10" width="180" height="135" rx="0"/><text class="dg-t-a" x="100" y="32" text-anchor="middle">[0]</text><text class="dg-t-strong" x="70" y="68" text-anchor="middle">−3</text><text class="dg-t-strong" x="130" y="68" text-anchor="middle">0</text><text class="dg-t-strong" x="70" y="100" text-anchor="middle">3</text><text class="dg-t-strong" x="130" y="100" text-anchor="middle">6</text><text class="dg-t-muted" x="100" y="128" text-anchor="middle">…</text><text class="dg-t-muted" x="100" y="168" text-anchor="middle">remainder 0</text><rect class="dg-cell-b" x="190" y="10" width="180" height="135" rx="0"/><text class="dg-t-b" x="280" y="32" text-anchor="middle">[1]</text><text class="dg-t-strong" x="250" y="68" text-anchor="middle">−2</text><text class="dg-t-strong" x="310" y="68" text-anchor="middle">1</text><text class="dg-t-strong" x="250" y="100" text-anchor="middle">4</text><text class="dg-t-strong" x="310" y="100" text-anchor="middle">7</text><text class="dg-t-muted" x="280" y="128" text-anchor="middle">…</text><text class="dg-t-muted" x="280" y="168" text-anchor="middle">remainder 1</text><rect class="dg-cell-c" x="370" y="10" width="180" height="135" rx="0"/><text class="dg-t-c" x="460" y="32" text-anchor="middle">[2]</text><text class="dg-t-strong" x="430" y="68" text-anchor="middle">−1</text><text class="dg-t-strong" x="490" y="68" text-anchor="middle">2</text><text class="dg-t-strong" x="430" y="100" text-anchor="middle">5</text><text class="dg-t-strong" x="490" y="100" text-anchor="middle">8</text><text class="dg-t-muted" x="460" y="128" text-anchor="middle">…</text><text class="dg-t-muted" x="460" y="168" text-anchor="middle">remainder 2</text></svg><figcaption>Every integer is in exactly one class: no gaps and no overlaps. Two numbers are related exactly when they are in the same box.</figcaption></figure>

## 5. Partial orders

A **partial order** is reflexive, **antisymmetric** and transitive. A set with a partial order is a **poset**, written $(S, \preceq)$.

- **Comparable:** $a \preceq b$ or $b \preceq a$. In a partial order some pairs may be incomparable: 2 and 3 under "divides".
- **Total order:** every pair is comparable, for example $\le$ on $\mathbb{Z}$.

### Hasse diagrams

A **Hasse diagram** draws a poset compactly: put larger elements higher, draw an edge only between an element and the ones **directly** above it, and leave out loops and edges implied by transitivity.

**Example:** divisibility on $\{1, 2, 3, 4, 6, 12\}$.

<figure class="diagram"><svg style="--dg-min:0px;max-width:min(100%,448px)" class="dg" viewBox="0 0 400 320" role="img" aria-labelledby="dm-hasse12-t"><title id="dm-hasse12-t">Hasse diagram of divisibility on 1, 2, 3, 4, 6, 12.</title><defs><marker id="ah-dm-hasse12" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-dm-hasse12-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-dm-hasse12-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line" x1="209.6" y1="270.3" x2="170.4" y2="214.7"/><line class="dg-line" x1="232.3" y1="271.9" x2="287.7" y2="213.1"/><line class="dg-line" x1="152.7" y1="183.6" x2="127.3" y2="126.4"/><line class="dg-line" x1="172" y1="186.5" x2="228" y2="123.5"/><line class="dg-line" x1="290" y1="185" x2="250" y2="125"/><line class="dg-line" x1="132.7" y1="97.3" x2="187.3" y2="42.7"/><line class="dg-line" x1="232" y1="93.9" x2="208" y2="46.1"/><circle class="dg-cell-b" cx="200" cy="30" r="18"/><text class="dg-t-b" x="200" y="30" text-anchor="middle">12</text><circle class="dg-cell" cx="120" cy="110" r="18"/><text x="120" y="110" text-anchor="middle">4</text><circle class="dg-cell" cx="240" cy="110" r="18"/><text x="240" y="110" text-anchor="middle">6</text><circle class="dg-cell" cx="160" cy="200" r="18"/><text x="160" y="200" text-anchor="middle">2</text><circle class="dg-cell" cx="300" cy="200" r="18"/><text x="300" y="200" text-anchor="middle">3</text><circle class="dg-cell-c" cx="220" cy="285" r="18"/><text class="dg-t-c" x="220" y="285" text-anchor="middle">1</text><text class="dg-t-b" x="230" y="30">greatest</text><text class="dg-t-c" x="250" y="285">least</text></svg><figcaption>Read upwards: a number divides everything you can reach by going up. 4 and 6 are not joined by an upward path, so they are incomparable.</figcaption></figure>

Edges: 1–2, 1–3, 2–4, 2–6, 3–6, 4–12, 6–12. (There is no edge 2–12, because $2 \mid 4 \mid 12$ already implies it.)

**Special elements:**

- **Maximal / minimal:** nothing above / below it. **Greatest / least:** above / below everything. Here 12 is greatest and 1 is least.
- **Upper bound** of a subset: an element above all of it. The **least upper bound** (supremum, or *join*) is the smallest such; the **greatest lower bound** (infimum, or *meet*) is the largest lower bound. For divisibility, join is lcm and meet is gcd.

A **lattice** is a poset where every pair has both a join and a meet. Divisibility on the divisors of 12 is a lattice.

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,515px)" class="dg" viewBox="0 0 460 330" role="img" aria-labelledby="dm-hassep-t"><title id="dm-hassep-t">Hasse diagram of the subsets of {a, b, c} ordered by inclusion.</title><defs><marker id="ah-dm-hassep" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-dm-hassep-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-dm-hassep-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line" x1="230" y1="284" x2="100" y2="231"/><line class="dg-line" x1="230" y1="284" x2="230" y2="231"/><line class="dg-line" x1="230" y1="284" x2="360" y2="231"/><line class="dg-line" x1="100" y1="199" x2="100" y2="136"/><line class="dg-line" x1="100" y1="199" x2="230" y2="136"/><line class="dg-line" x1="230" y1="199" x2="100" y2="136"/><line class="dg-line" x1="230" y1="199" x2="360" y2="136"/><line class="dg-line" x1="360" y1="199" x2="230" y2="136"/><line class="dg-line" x1="360" y1="199" x2="360" y2="136"/><line class="dg-line" x1="100" y1="104" x2="230" y2="51"/><line class="dg-line" x1="230" y1="104" x2="230" y2="51"/><line class="dg-line" x1="360" y1="104" x2="230" y2="51"/><rect class="dg-cell-c" x="188" y="283" width="84" height="34" rx="5"/><text class="dg-t-c" x="230" y="300" text-anchor="middle">∅</text><rect class="dg-cell" x="58" y="198" width="84" height="34" rx="5"/><text x="100" y="215" text-anchor="middle">{a}</text><rect class="dg-cell" x="188" y="198" width="84" height="34" rx="5"/><text x="230" y="215" text-anchor="middle">{b}</text><rect class="dg-cell" x="318" y="198" width="84" height="34" rx="5"/><text x="360" y="215" text-anchor="middle">{c}</text><rect class="dg-cell" x="58" y="103" width="84" height="34" rx="5"/><text x="100" y="120" text-anchor="middle">{a, b}</text><rect class="dg-cell" x="188" y="103" width="84" height="34" rx="5"/><text x="230" y="120" text-anchor="middle">{a, c}</text><rect class="dg-cell" x="318" y="103" width="84" height="34" rx="5"/><text x="360" y="120" text-anchor="middle">{b, c}</text><rect class="dg-cell-b" x="188" y="18" width="84" height="34" rx="5"/><text class="dg-t-b" x="230" y="35" text-anchor="middle">{a, b, c}</text></svg><figcaption>All 8 subsets of {a, b, c} ordered by ⊆. Each step up adds one element. The join of two sets is their union, and the meet is their intersection.</figcaption></figure>

A **topological sort** extends a partial order to a total order; see [Graph traversal](/algorithms/graph-traversal/#3-topological-sort).

## Summary

- A relation is a set of ordered pairs; it can be drawn as a matrix or a digraph.
- The four key properties are reflexive, symmetric, antisymmetric and transitive.
- Equivalence relations (reflexive, symmetric, transitive) partition a set into equivalence classes.
- Partial orders (reflexive, antisymmetric, transitive) are drawn as Hasse diagrams; a lattice has a join and meet for every pair.

## Check yourself

<details>
<summary>Is the relation "x and y have the same birthday" an equivalence relation? What are its classes?</summary>

Yes: reflexive, symmetric and transitive. There are at most 366 classes, one for each possible birthday.
</details>

<details>
<summary>Is ⊆ on the power set of {a, b} a total order?</summary>

No. It is a partial order, but $\{a\}$ and $\{b\}$ are incomparable.
</details>

<details>
<summary>How many relations on a 3-element set are reflexive?</summary>

The 3 diagonal pairs must be present, and each of the other $9 - 3 = 6$ pairs is free: $2^6 = 64$.
</details>
