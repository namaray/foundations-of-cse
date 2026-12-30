---
title: Sets
description: Set notation, subsets and power sets, set operations and identities, Venn diagrams, Cartesian products, inclusion–exclusion for two and three sets, and countable vs uncountable sets.
sidebar:
  label: "4. Sets"
  order: 4
lesson:
  module: Sets, functions and relations
  outcomes:
    - Compute unions, intersections, differences, complements and power sets
    - Prove set identities using laws or membership tables
    - Count elements with inclusion–exclusion
    - Explain the difference between countable and uncountable sets
  keyIdea: A **set** is an unordered collection of distinct objects. Set operations mirror the logical connectives (union is OR, intersection is AND, complement is NOT), so the same laws, including De Morgan's, apply.
---

## 1. Notation

- **Roster:** $A = \{1, 2, 3\}$. Order and repetition do not matter: $\{1, 2, 2\} = \{2, 1\}$.
- **Set-builder:** $E = \{x \in \mathbb{Z} : x \text{ is even}\}$.
- **Membership:** $2 \in A$, $5 \notin A$.
- **Empty set:** $\emptyset = \{\}$. Note that $\{\emptyset\}$ is not empty: it has one element.
- **Standard sets:** $\mathbb{N}$ (natural numbers), $\mathbb{Z}$ (integers), $\mathbb{Q}$ (rationals), $\mathbb{R}$ (reals).
<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,694px)" class="dg" viewBox="0 0 620 210" role="img" aria-labelledby="dm-numsets-t"><title id="dm-numsets-t">Nested number sets: N inside Z inside Q inside R.</title><defs><marker id="ah-dm-numsets" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-dm-numsets-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-dm-numsets-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><rect class="dg-cell" x="10" y="10" width="600" height="190" rx="14"/><text class="dg-t-strong" x="80" y="92" text-anchor="middle">ℝ reals</text><text x="80" y="118" text-anchor="middle">√2, π, −√5</text><rect class="dg-cell-a" x="150" y="30" width="445" height="150" rx="14"/><text class="dg-t-a" x="220" y="92" text-anchor="middle">ℚ rationals</text><text x="220" y="118" text-anchor="middle">1/2, −3/4</text><rect class="dg-cell-b" x="300" y="50" width="280" height="110" rx="14"/><text class="dg-t-b" x="370" y="92" text-anchor="middle">ℤ integers</text><text x="370" y="118" text-anchor="middle">−1, −2, −3</text><rect class="dg-cell-c" x="440" y="70" width="125" height="70" rx="14"/><text class="dg-t-c" x="502" y="92" text-anchor="middle">ℕ naturals</text><text x="502" y="118" text-anchor="middle">1, 2, 3</text></svg><figcaption>Each set contains the next: ℕ ⊂ ℤ ⊂ ℚ ⊂ ℝ. The numbers shown in a box belong to that set but not to the next one in.</figcaption></figure>

- **Cardinality** $|A|$: the number of elements. $|\{1, 2, 3\}| = 3$.

## 2. Subsets and power sets

$A \subseteq B$ ($A$ is a **subset** of $B$) if every element of $A$ is in $B$. $A \subset B$ (**proper** subset) also requires $A \ne B$.

- $\emptyset \subseteq A$ and $A \subseteq A$ for every set $A$.
- $A = B$ exactly when $A \subseteq B$ and $B \subseteq A$. This is how equality of sets is usually proved.

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,672px)" class="dg" viewBox="0 0 600 170" role="img" aria-labelledby="dm-setrel-t"><title id="dm-setrel-t">Three ways two sets can relate: subset, overlapping, disjoint.</title><defs><marker id="ah-dm-setrel" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-dm-setrel-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-dm-setrel-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><circle class="dg-cell-b" cx="100" cy="72" r="62"/><circle class="dg-cell-a" cx="100" cy="86" r="34"/><text class="dg-t-b" x="100" y="30" text-anchor="middle">B</text><text class="dg-t-a" x="100" y="86" text-anchor="middle">A</text><circle class="dg-cell" cx="270" cy="72" r="52"/><circle class="dg-cell" cx="330" cy="72" r="52"/><circle class="dg-outline" cx="270" cy="72" r="52"/><circle class="dg-outline" cx="330" cy="72" r="52"/><text class="dg-t-a" x="246" y="72" text-anchor="middle">A</text><text class="dg-t-b" x="354" y="72" text-anchor="middle">B</text><circle class="dg-cell-a" cx="455" cy="72" r="42"/><circle class="dg-cell-b" cx="550" cy="72" r="42"/><text class="dg-t-a" x="455" y="72" text-anchor="middle">A</text><text class="dg-t-b" x="550" y="72" text-anchor="middle">B</text><text class="dg-t-strong" x="100" y="156" text-anchor="middle">A ⊆ B</text><text class="dg-t-strong" x="300" y="156" text-anchor="middle">overlapping</text><text class="dg-t-strong" x="502" y="156" text-anchor="middle">disjoint</text></svg><figcaption>Subset: every element of A is also in B. Overlapping: some elements are shared. Disjoint: none are.</figcaption></figure>

The **power set** $\mathcal{P}(A)$ is the set of all subsets of $A$.

$$
\mathcal{P}(\{a, b\}) = \{\emptyset, \{a\}, \{b\}, \{a, b\}\}, \qquad |\mathcal{P}(A)| = 2^{|A|}
$$

Each element is either in a subset or not, giving 2 choices per element.

## 3. Operations

| Operation | Notation | Definition |
|---|---|---|
| Union | $A \cup B$ | $\{x : x \in A \lor x \in B\}$ |
| Intersection | $A \cap B$ | $\{x : x \in A \land x \in B\}$ |
| Difference | $A - B$ | $\{x : x \in A \land x \notin B\}$ |
| Complement | $\overline{A}$ | $\{x \in U : x \notin A\}$, relative to a universal set $U$ |
| Symmetric difference | $A \oplus B$ | $(A - B) \cup (B - A)$: in exactly one of them |

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,706px)" class="dg" viewBox="0 0 630 350" role="img" aria-labelledby="dm-setops-t"><title id="dm-setops-t">Venn diagrams of union, intersection, both differences, complement and symmetric difference.</title><defs><marker id="ah-dm-setops" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-dm-setops-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-dm-setops-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><rect class="dg-cell" x="10" y="10" width="190" height="130" rx="6"/><circle class="dg-cell" cx="79" cy="82" r="42"/><circle class="dg-cell" cx="131" cy="82" r="42"/><path class="dg-region" fill-rule="evenodd" d="M105.0,115.0 A42,42 0 1 1 105.0,49.0 A42,42 0 0 0 105.0,115.0 Z"/><path class="dg-region" fill-rule="evenodd" d="M105.0,49.0 A42,42 0 0 1 105.0,115.0 A42,42 0 1 0 105.0,49.0 Z"/><path class="dg-region" fill-rule="evenodd" d="M105.0,49.0 A42,42 0 0 1 105.0,115.0 A42,42 0 0 1 105.0,49.0 Z"/><rect class="dg-outline" x="10" y="10" width="190" height="130" rx="6"/><circle class="dg-outline" cx="79" cy="82" r="42"/><circle class="dg-outline" cx="131" cy="82" r="42"/><text class="dg-t-strong" x="52" y="82" text-anchor="middle">A</text><text class="dg-t-strong" x="158" y="82" text-anchor="middle">B</text><text class="dg-t-muted" x="186" y="25" text-anchor="middle">U</text><text class="dg-t-strong" x="105" y="158" text-anchor="middle">A ∪ B</text><rect class="dg-cell" x="220" y="10" width="190" height="130" rx="6"/><circle class="dg-cell" cx="289" cy="82" r="42"/><circle class="dg-cell" cx="341" cy="82" r="42"/><path class="dg-region" fill-rule="evenodd" d="M315.0,49.0 A42,42 0 0 1 315.0,115.0 A42,42 0 0 1 315.0,49.0 Z"/><rect class="dg-outline" x="220" y="10" width="190" height="130" rx="6"/><circle class="dg-outline" cx="289" cy="82" r="42"/><circle class="dg-outline" cx="341" cy="82" r="42"/><text class="dg-t-strong" x="262" y="82" text-anchor="middle">A</text><text class="dg-t-strong" x="368" y="82" text-anchor="middle">B</text><text class="dg-t-muted" x="396" y="25" text-anchor="middle">U</text><text class="dg-t-strong" x="315" y="158" text-anchor="middle">A ∩ B</text><rect class="dg-cell" x="430" y="10" width="190" height="130" rx="6"/><circle class="dg-cell" cx="499" cy="82" r="42"/><circle class="dg-cell" cx="551" cy="82" r="42"/><path class="dg-region" fill-rule="evenodd" d="M525.0,115.0 A42,42 0 1 1 525.0,49.0 A42,42 0 0 0 525.0,115.0 Z"/><path class="dg-region" fill-rule="evenodd" d="M525.0,49.0 A42,42 0 0 1 525.0,115.0 A42,42 0 1 0 525.0,49.0 Z"/><rect class="dg-outline" x="430" y="10" width="190" height="130" rx="6"/><circle class="dg-outline" cx="499" cy="82" r="42"/><circle class="dg-outline" cx="551" cy="82" r="42"/><text class="dg-t-strong" x="472" y="82" text-anchor="middle">A</text><text class="dg-t-strong" x="578" y="82" text-anchor="middle">B</text><text class="dg-t-muted" x="606" y="25" text-anchor="middle">U</text><text class="dg-t-strong" x="525" y="158" text-anchor="middle">A ⊕ B</text><rect class="dg-cell" x="10" y="185" width="190" height="130" rx="6"/><circle class="dg-cell" cx="79" cy="257" r="42"/><circle class="dg-cell" cx="131" cy="257" r="42"/><path class="dg-region" fill-rule="evenodd" d="M105.0,290.0 A42,42 0 1 1 105.0,224.0 A42,42 0 0 0 105.0,290.0 Z"/><rect class="dg-outline" x="10" y="185" width="190" height="130" rx="6"/><circle class="dg-outline" cx="79" cy="257" r="42"/><circle class="dg-outline" cx="131" cy="257" r="42"/><text class="dg-t-strong" x="52" y="257" text-anchor="middle">A</text><text class="dg-t-strong" x="158" y="257" text-anchor="middle">B</text><text class="dg-t-muted" x="186" y="200" text-anchor="middle">U</text><text class="dg-t-strong" x="105" y="333" text-anchor="middle">A − B</text><rect class="dg-cell" x="220" y="185" width="190" height="130" rx="6"/><circle class="dg-cell" cx="289" cy="257" r="42"/><circle class="dg-cell" cx="341" cy="257" r="42"/><path class="dg-region" fill-rule="evenodd" d="M315.0,224.0 A42,42 0 0 1 315.0,290.0 A42,42 0 1 0 315.0,224.0 Z"/><rect class="dg-outline" x="220" y="185" width="190" height="130" rx="6"/><circle class="dg-outline" cx="289" cy="257" r="42"/><circle class="dg-outline" cx="341" cy="257" r="42"/><text class="dg-t-strong" x="262" y="257" text-anchor="middle">A</text><text class="dg-t-strong" x="368" y="257" text-anchor="middle">B</text><text class="dg-t-muted" x="396" y="200" text-anchor="middle">U</text><text class="dg-t-strong" x="315" y="333" text-anchor="middle">B − A</text><rect class="dg-cell" x="430" y="185" width="190" height="130" rx="6"/><circle class="dg-cell" cx="499" cy="257" r="42"/><circle class="dg-cell" cx="551" cy="257" r="42"/><path class="dg-region" fill-rule="evenodd" d="M525.0,224.0 A42,42 0 0 1 525.0,290.0 A42,42 0 1 0 525.0,224.0 Z"/><path class="dg-region" fill-rule="evenodd" d="M430,185 h190 v130 h-190 Z M525.0,290.0 A42,42 0 1 1 525.0,224.0 A42,42 0 1 1 525.0,290.0 Z"/><rect class="dg-outline" x="430" y="185" width="190" height="130" rx="6"/><circle class="dg-outline" cx="499" cy="257" r="42"/><circle class="dg-outline" cx="551" cy="257" r="42"/><text class="dg-t-strong" x="472" y="257" text-anchor="middle">A</text><text class="dg-t-strong" x="578" y="257" text-anchor="middle">B</text><text class="dg-t-muted" x="606" y="200" text-anchor="middle">U</text><text class="dg-t-strong" x="525" y="333" text-anchor="middle"><tspan text-decoration="overline">A</tspan> (complement of A)</text></svg><figcaption>The shaded region is the result. The rectangle is the universal set U.</figcaption></figure>

**Example.** $U = \{1, \dots, 8\}$, $A = \{1, 2, 3, 4\}$, $B = \{3, 4, 5, 6\}$.

- $A \cup B = \{1, 2, 3, 4, 5, 6\}$, $\;A \cap B = \{3, 4\}$
- $A - B = \{1, 2\}$, $\;\overline{A} = \{5, 6, 7, 8\}$, $\;A \oplus B = \{1, 2, 5, 6\}$

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,515px)" class="dg" viewBox="0 0 460 230" role="img" aria-labelledby="dm-setex-t"><title id="dm-setex-t">Venn diagram of A = {1,2,3,4} and B = {3,4,5,6} in U = {1..8}.</title><defs><marker id="ah-dm-setex" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-dm-setex-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-dm-setex-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><rect class="dg-cell" x="10" y="10" width="440" height="210" rx="6"/><circle class="dg-cell" cx="180" cy="118" r="82"/><circle class="dg-cell" cx="280" cy="118" r="82"/><path class="dg-region" fill-rule="evenodd" d="M230.0,53.0 A82,82 0 0 1 230.0,183.0 A82,82 0 0 1 230.0,53.0 Z"/><rect class="dg-outline" x="10" y="10" width="440" height="210" rx="6"/><circle class="dg-outline" cx="180" cy="118" r="82"/><circle class="dg-outline" cx="280" cy="118" r="82"/><text class="dg-t-strong" x="120" y="28" text-anchor="middle">A</text><text class="dg-t-strong" x="340" y="28" text-anchor="middle">B</text><text class="dg-t-muted" x="434" y="28" text-anchor="middle">U</text><text x="135" y="98" text-anchor="middle">1</text><text x="135" y="138" text-anchor="middle">2</text><text x="230" y="98" text-anchor="middle">3</text><text x="230" y="138" text-anchor="middle">4</text><text x="325" y="98" text-anchor="middle">5</text><text x="325" y="138" text-anchor="middle">6</text><text x="415" y="98" text-anchor="middle">7</text><text x="415" y="138" text-anchor="middle">8</text></svg><figcaption>Each element goes in exactly one region. 3 and 4 are in both sets, so they go in the overlap; 7 and 8 are in neither.</figcaption></figure>

$A$ and $B$ are **disjoint** if $A \cap B = \emptyset$.

## 4. Set identities

The laws match the logical equivalences, with $\cup$ for $\lor$, $\cap$ for $\land$ and complement for $\neg$:

| Law | Identity |
|---|---|
| De Morgan | $\overline{A \cup B} = \overline{A} \cap \overline{B}$, $\quad \overline{A \cap B} = \overline{A} \cup \overline{B}$ |
| Distributive | $A \cap (B \cup C) = (A \cap B) \cup (A \cap C)$ |
| Absorption | $A \cup (A \cap B) = A$ |
| Complement | $A \cup \overline{A} = U$, $\quad A \cap \overline{A} = \emptyset$ |
| Difference | $A - B = A \cap \overline{B}$ |

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,706px)" class="dg" viewBox="0 0 630 175" role="img" aria-labelledby="dm-demorgan-t"><title id="dm-demorgan-t">De Morgan: outside A, intersected with outside B, is everything outside A union B.</title><defs><marker id="ah-dm-demorgan" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-dm-demorgan-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-dm-demorgan-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><rect class="dg-cell" x="10" y="10" width="190" height="130" rx="6"/><circle class="dg-cell" cx="79" cy="82" r="42"/><circle class="dg-cell" cx="131" cy="82" r="42"/><path class="dg-region" fill-rule="evenodd" d="M105.0,49.0 A42,42 0 0 1 105.0,115.0 A42,42 0 1 0 105.0,49.0 Z"/><path class="dg-region" fill-rule="evenodd" d="M10,10 h190 v130 h-190 Z M105.0,115.0 A42,42 0 1 1 105.0,49.0 A42,42 0 1 1 105.0,115.0 Z"/><rect class="dg-outline" x="10" y="10" width="190" height="130" rx="6"/><circle class="dg-outline" cx="79" cy="82" r="42"/><circle class="dg-outline" cx="131" cy="82" r="42"/><text class="dg-t-strong" x="52" y="82" text-anchor="middle">A</text><text class="dg-t-strong" x="158" y="82" text-anchor="middle">B</text><text class="dg-t-strong" x="105" y="160" text-anchor="middle"><tspan text-decoration="overline">A</tspan></text><rect class="dg-cell" x="220" y="10" width="190" height="130" rx="6"/><circle class="dg-cell" cx="289" cy="82" r="42"/><circle class="dg-cell" cx="341" cy="82" r="42"/><path class="dg-region" fill-rule="evenodd" d="M315.0,115.0 A42,42 0 1 1 315.0,49.0 A42,42 0 0 0 315.0,115.0 Z"/><path class="dg-region" fill-rule="evenodd" d="M220,10 h190 v130 h-190 Z M315.0,115.0 A42,42 0 1 1 315.0,49.0 A42,42 0 1 1 315.0,115.0 Z"/><rect class="dg-outline" x="220" y="10" width="190" height="130" rx="6"/><circle class="dg-outline" cx="289" cy="82" r="42"/><circle class="dg-outline" cx="341" cy="82" r="42"/><text class="dg-t-strong" x="262" y="82" text-anchor="middle">A</text><text class="dg-t-strong" x="368" y="82" text-anchor="middle">B</text><text class="dg-t-strong" x="315" y="160" text-anchor="middle"><tspan text-decoration="overline">B</tspan></text><rect class="dg-cell" x="430" y="10" width="190" height="130" rx="6"/><circle class="dg-cell" cx="499" cy="82" r="42"/><circle class="dg-cell" cx="551" cy="82" r="42"/><path class="dg-region-c" fill-rule="evenodd" d="M430,10 h190 v130 h-190 Z M525.0,115.0 A42,42 0 1 1 525.0,49.0 A42,42 0 1 1 525.0,115.0 Z"/><rect class="dg-outline" x="430" y="10" width="190" height="130" rx="6"/><circle class="dg-outline" cx="499" cy="82" r="42"/><circle class="dg-outline" cx="551" cy="82" r="42"/><text class="dg-t-strong" x="472" y="82" text-anchor="middle">A</text><text class="dg-t-strong" x="578" y="82" text-anchor="middle">B</text><text class="dg-t-strong" x="525" y="160" text-anchor="middle"><tspan text-decoration="overline">A</tspan> ∩ <tspan text-decoration="overline">B</tspan> = <tspan text-decoration="overline">A ∪ B</tspan></text><text class="dg-t-strong" x="210" y="75" text-anchor="middle" style="font-size:18px">∩</text><text class="dg-t-strong" x="420" y="75" text-anchor="middle" style="font-size:18px">=</text></svg><figcaption>De Morgan in pictures. Shade everything outside A, then everything outside B. The part shaded in both is exactly what lies outside A ∪ B.</figcaption></figure>

**Proving an identity by membership.** Show $\overline{A \cap B} = \overline{A} \cup \overline{B}$:

$$
x \in \overline{A \cap B} \iff \neg(x \in A \land x \in B) \iff x \notin A \lor x \notin B \iff x \in \overline{A} \cup \overline{B}
$$

## 5. Cartesian products

$A \times B = \{(a, b) : a \in A, b \in B\}$ is the set of **ordered pairs**. Order matters: $(1, 2) \ne (2, 1)$.

$$
\{1, 2\} \times \{x, y\} = \{(1, x), (1, y), (2, x), (2, y)\}, \qquad |A \times B| = |A| \cdot |B|
$$

<figure class="diagram"><svg style="--dg-min:0px;max-width:min(100%,448px)" class="dg" viewBox="0 0 400 175" role="img" aria-labelledby="dm-cart-t"><title id="dm-cart-t">The Cartesian product of {1,2} and {x,y} as a 2 by 2 grid of pairs.</title><defs><marker id="ah-dm-cart" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-dm-cart-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-dm-cart-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><text class="dg-t-muted" x="70" y="20" text-anchor="middle">A × B</text><text class="dg-t-b" x="165" y="20" text-anchor="middle">x</text><text class="dg-t-b" x="275" y="20" text-anchor="middle">y</text><text class="dg-t-a" x="80" y="65" text-anchor="middle">1</text><rect class="dg-cell" x="115" y="40" width="100" height="50" rx="5"/><text x="165" y="65" text-anchor="middle">(1, x)</text><rect class="dg-cell" x="225" y="40" width="100" height="50" rx="5"/><text x="275" y="65" text-anchor="middle">(1, y)</text><text class="dg-t-a" x="80" y="125" text-anchor="middle">2</text><rect class="dg-cell" x="115" y="100" width="100" height="50" rx="5"/><text x="165" y="125" text-anchor="middle">(2, x)</text><rect class="dg-cell" x="225" y="100" width="100" height="50" rx="5"/><text x="275" y="125" text-anchor="middle">(2, y)</text></svg><figcaption>One row for each element of A and one column for each element of B, so |A × B| = 2 × 2 = 4.</figcaption></figure>

A **relation** from $A$ to $B$ is any subset of $A \times B$. See [Relations](/discrete-mathematics/relations/).

## 6. Inclusion–exclusion

For two sets:

$$
|A \cup B| = |A| + |B| - |A \cap B|
$$

For three sets:

$$
|A \cup B \cup C| = |A| + |B| + |C| - |A \cap B| - |A \cap C| - |B \cap C| + |A \cap B \cap C|
$$

**Worked example.** How many integers from 1 to 100 are divisible by 2, 3 or 5?

- $|A_2| = 50$, $|A_3| = 33$, $|A_5| = 20$
- $|A_2 \cap A_3| = |A_6| = 16$, $\;|A_2 \cap A_5| = |A_{10}| = 10$, $\;|A_3 \cap A_5| = |A_{15}| = 6$
- $|A_2 \cap A_3 \cap A_5| = |A_{30}| = 3$

$$
50 + 33 + 20 - 16 - 10 - 6 + 3 = 74
$$

So 74 numbers are divisible by at least one of them, and $100 - 74 = 26$ by none.

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,560px)" class="dg" viewBox="0 0 500 330" role="img" aria-labelledby="dm-incexc-t"><title id="dm-incexc-t">Three-set Venn diagram: 27, 14 and 7 in one set only, 13, 7 and 3 in two, 3 in all three, 26 outside.</title><defs><marker id="ah-dm-incexc" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-dm-incexc-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-dm-incexc-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><rect class="dg-cell" x="10" y="10" width="480" height="310" rx="6"/><circle class="dg-cell" cx="200" cy="125" r="88"/><circle class="dg-cell" cx="300" cy="125" r="88"/><circle class="dg-cell" cx="250" cy="210" r="88"/><path class="dg-region" fill-rule="evenodd" d="M250.0,52.6 A88,88 0 0 1 287.8,130.5 A88,88 0 0 0 212.2,130.5 A88,88 0 0 1 250.0,52.6 Z"/><path class="dg-region" fill-rule="evenodd" d="M250.0,197.4 A88,88 0 0 1 162.2,204.5 A88,88 0 0 1 212.2,130.5 A88,88 0 0 0 250.0,197.4 Z"/><path class="dg-region" fill-rule="evenodd" d="M287.8,130.5 A88,88 0 0 1 250.0,197.4 A88,88 0 0 0 337.8,204.5 A88,88 0 0 0 287.8,130.5 Z"/><rect class="dg-outline" x="10" y="10" width="480" height="310" rx="6"/><circle class="dg-outline" cx="200" cy="125" r="88"/><circle class="dg-outline" cx="300" cy="125" r="88"/><circle class="dg-outline" cx="250" cy="210" r="88"/><path class="dg-region-b" d="M287.8,130.5 A88,88 0 0 1 250.0,197.4 A88,88 0 0 1 212.2,130.5 A88,88 0 0 1 287.8,130.5 Z"/><circle class="dg-outline" cx="200" cy="125" r="88"/><circle class="dg-outline" cx="300" cy="125" r="88"/><circle class="dg-outline" cx="250" cy="210" r="88"/><text class="dg-t-strong" x="160" y="105" text-anchor="middle" style="font-size:17px">27</text><text class="dg-t-strong" x="340" y="105" text-anchor="middle" style="font-size:17px">14</text><text class="dg-t-strong" x="250" y="258" text-anchor="middle" style="font-size:17px">7</text><text class="dg-t-strong" x="250" y="88" text-anchor="middle" style="font-size:17px">13</text><text class="dg-t-strong" x="190" y="182" text-anchor="middle" style="font-size:17px">7</text><text class="dg-t-strong" x="310" y="182" text-anchor="middle" style="font-size:17px">3</text><text class="dg-t-strong" x="250" y="153" text-anchor="middle" style="font-size:17px">3</text><text class="dg-t-strong" x="440" y="290" text-anchor="middle" style="font-size:17px">26</text><text class="dg-t-a" x="100" y="50" text-anchor="middle">by 2</text><text class="dg-t-a" x="400" y="50" text-anchor="middle">by 3</text><text class="dg-t-a" x="365" y="262" text-anchor="middle">by 5</text><text class="dg-t-muted" x="440" y="268" text-anchor="middle">none</text></svg><ul class="dg-legend"><li><span class="dg-swatch b"></span>divisible by all three</li><li><span class="dg-swatch a"></span>by exactly two</li><li><span class="dg-swatch plain"></span>by one or none</li></ul><figcaption>The same count region by region. Fill the centre first (3), then the pairs (16 − 3 = 13, 10 − 3 = 7, 6 − 3 = 3), then the singles (for example 50 − 13 − 7 − 3 = 27). The seven regions add up to 74.</figcaption></figure>

<details class="go-deeper">
<summary>Go deeper: countable and uncountable sets</summary>

Two sets have the same cardinality if there is a **bijection** between them. A set is **countable** if it is finite or has the same cardinality as $\mathbb{N}$, meaning its elements can be listed as a sequence.

- $\mathbb{Z}$ is countable: list it as $0, 1, -1, 2, -2, \dots$
- $\mathbb{Q}$ is countable: list fractions by increasing numerator plus denominator, skipping repeats.
- $\mathbb{R}$ is **uncountable** (Cantor's diagonal argument). Suppose the reals in $(0, 1)$ could be listed. Build a new number whose $i$-th decimal digit differs from the $i$-th digit of the $i$-th number. It differs from every number in the list, so the list was incomplete.

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,538px)" class="dg" viewBox="0 0 480 235" role="img" aria-labelledby="dm-cantor-t"><title id="dm-cantor-t">Cantor diagonal: change the i-th digit of the i-th number to build a number not in the list.</title><defs><marker id="ah-dm-cantor" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-dm-cantor-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-dm-cantor-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><text class="dg-t-muted" x="70" y="29" text-anchor="middle">1st</text><text class="dg-t-strong" x="125" y="29" text-anchor="middle">0.</text><rect class="dg-cell-b" x="145" y="12" width="42" height="34" rx="3"/><text class="dg-t-b" x="166" y="29" text-anchor="middle">5</text><rect class="dg-cell" x="191" y="12" width="42" height="34" rx="3"/><text x="212" y="29" text-anchor="middle">1</text><rect class="dg-cell" x="237" y="12" width="42" height="34" rx="3"/><text x="258" y="29" text-anchor="middle">0</text><rect class="dg-cell" x="283" y="12" width="42" height="34" rx="3"/><text x="304" y="29" text-anchor="middle">3</text><text class="dg-t-muted" x="350" y="29" text-anchor="middle">…</text><text class="dg-t-muted" x="70" y="67" text-anchor="middle">2nd</text><text class="dg-t-strong" x="125" y="67" text-anchor="middle">0.</text><rect class="dg-cell" x="145" y="50" width="42" height="34" rx="3"/><text x="166" y="67" text-anchor="middle">3</text><rect class="dg-cell-b" x="191" y="50" width="42" height="34" rx="3"/><text class="dg-t-b" x="212" y="67" text-anchor="middle">3</text><rect class="dg-cell" x="237" y="50" width="42" height="34" rx="3"/><text x="258" y="67" text-anchor="middle">3</text><rect class="dg-cell" x="283" y="50" width="42" height="34" rx="3"/><text x="304" y="67" text-anchor="middle">3</text><text class="dg-t-muted" x="350" y="67" text-anchor="middle">…</text><text class="dg-t-muted" x="70" y="105" text-anchor="middle">3rd</text><text class="dg-t-strong" x="125" y="105" text-anchor="middle">0.</text><rect class="dg-cell" x="145" y="88" width="42" height="34" rx="3"/><text x="166" y="105" text-anchor="middle">1</text><rect class="dg-cell" x="191" y="88" width="42" height="34" rx="3"/><text x="212" y="105" text-anchor="middle">4</text><rect class="dg-cell-b" x="237" y="88" width="42" height="34" rx="3"/><text class="dg-t-b" x="258" y="105" text-anchor="middle">1</text><rect class="dg-cell" x="283" y="88" width="42" height="34" rx="3"/><text x="304" y="105" text-anchor="middle">5</text><text class="dg-t-muted" x="350" y="105" text-anchor="middle">…</text><text class="dg-t-muted" x="70" y="143" text-anchor="middle">4th</text><text class="dg-t-strong" x="125" y="143" text-anchor="middle">0.</text><rect class="dg-cell" x="145" y="126" width="42" height="34" rx="3"/><text x="166" y="143" text-anchor="middle">7</text><rect class="dg-cell" x="191" y="126" width="42" height="34" rx="3"/><text x="212" y="143" text-anchor="middle">1</text><rect class="dg-cell" x="237" y="126" width="42" height="34" rx="3"/><text x="258" y="143" text-anchor="middle">8</text><rect class="dg-cell-b" x="283" y="126" width="42" height="34" rx="3"/><text class="dg-t-b" x="304" y="143" text-anchor="middle">2</text><text class="dg-t-muted" x="350" y="143" text-anchor="middle">…</text><text class="dg-t-c" x="70" y="205" text-anchor="middle">new</text><text class="dg-t-strong" x="125" y="205" text-anchor="middle">0.</text><rect class="dg-cell-c" x="145" y="188" width="42" height="34" rx="3"/><text class="dg-t-c" x="166" y="205" text-anchor="middle">6</text><rect class="dg-cell-c" x="191" y="188" width="42" height="34" rx="3"/><text class="dg-t-c" x="212" y="205" text-anchor="middle">4</text><rect class="dg-cell-c" x="237" y="188" width="42" height="34" rx="3"/><text class="dg-t-c" x="258" y="205" text-anchor="middle">2</text><rect class="dg-cell-c" x="283" y="188" width="42" height="34" rx="3"/><text class="dg-t-c" x="304" y="205" text-anchor="middle">3</text><text class="dg-t-muted" x="350" y="205" text-anchor="middle">…</text></svg><figcaption>Here each diagonal digit is increased by 1. The new number differs from the 1st in digit 1, from the 2nd in digit 2, and so on, so it is nowhere in the list.</figcaption></figure>

The same diagonal idea shows $|\mathcal{P}(A)| > |A|$ for every set, and is behind the proof that the halting problem is undecidable.
</details>

## Summary

- Sets are unordered and have no duplicates; $A = B$ is proved by showing $A \subseteq B$ and $B \subseteq A$.
- A set with $n$ elements has $2^n$ subsets.
- Union, intersection and complement obey the same laws as $\lor$, $\land$ and $\neg$, including De Morgan's laws.
- $|A \times B| = |A| \cdot |B|$.
- Inclusion–exclusion counts a union by adding single sets, subtracting pairs, and adding back triples.

## Check yourself

<details>
<summary>Is ∅ ∈ {∅, {1}}? Is ∅ ⊆ {1, 2}?</summary>

Yes to both. $\emptyset$ is listed as an element of the first set, and the empty set is a subset of every set.
</details>

<details>
<summary>How many subsets of {a, b, c, d} contain a?</summary>

$2^3 = 8$. Include $a$, then choose freely among the other three elements.
</details>

<details>
<summary>In a class of 40, 25 study C, 20 study Java and 10 study both. How many study neither?</summary>

$|C \cup J| = 25 + 20 - 10 = 35$, so $40 - 35 = 5$ study neither.

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,515px)" class="dg" viewBox="0 0 460 210" role="img" aria-labelledby="dm-class-t"><title id="dm-class-t">C only 15, both 10, Java only 10, neither 5.</title><defs><marker id="ah-dm-class" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-dm-class-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-dm-class-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><rect class="dg-cell" x="10" y="10" width="440" height="190" rx="6"/><circle class="dg-cell" cx="180" cy="108" r="78"/><circle class="dg-cell" cx="280" cy="108" r="78"/><path class="dg-region" fill-rule="evenodd" d="M230.0,48.1 A78,78 0 0 1 230.0,167.9 A78,78 0 0 1 230.0,48.1 Z"/><rect class="dg-outline" x="10" y="10" width="440" height="190" rx="6"/><circle class="dg-outline" cx="180" cy="108" r="78"/><circle class="dg-outline" cx="280" cy="108" r="78"/><text class="dg-t-strong" x="140" y="108" text-anchor="middle" style="font-size:17px">15</text><text class="dg-t-strong" x="230" y="108" text-anchor="middle" style="font-size:17px">10</text><text class="dg-t-strong" x="320" y="108" text-anchor="middle" style="font-size:17px">10</text><text class="dg-t-strong" x="415" y="170" text-anchor="middle" style="font-size:17px">5</text><text class="dg-t-a" x="85" y="40" text-anchor="middle">C</text><text class="dg-t-a" x="375" y="40" text-anchor="middle">Java</text></svg><figcaption>Start with the overlap (10), then 25 − 10 = 15 and 20 − 10 = 10. That leaves 40 − 35 = 5 outside.</figcaption></figure>
</details>
