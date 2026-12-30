---
title: Counting
description: The sum and product rules, permutations and combinations, counting with repetition, the pigeonhole principle, inclusion–exclusion, derangements, and the binomial theorem.
sidebar:
  label: "7. Counting"
  order: 7
lesson:
  module: Counting
  prerequisites:
    - label: Sets
      link: /discrete-mathematics/sets/
  outcomes:
    - Decide whether a problem needs the sum rule, product rule, permutations or combinations
    - Count selections with repetition using stars and bars
    - Apply the pigeonhole principle to prove that something must happen
    - Expand powers of a binomial and use Pascal's identity
  keyIdea: Ask two questions. **Does order matter?** (permutations if yes, combinations if no). **Is repetition allowed?** Most counting problems are one of the four answers, combined with the sum rule (either/or) and the product rule (first this, then that).
---

## 1. Sum and product rules

- **Sum rule:** if a task can be done in one of $m$ ways **or** one of $n$ ways, with no overlap, there are $m + n$ ways.
- **Product rule:** if a task is a sequence of a step with $m$ ways **and then** a step with $n$ ways, there are $m \times n$ ways.

**Examples.**

- A student picks one project from 5 AI topics or 7 networking topics: $5 + 7 = 12$ choices.
- A password is 2 letters followed by 3 digits: $26^2 \times 10^3 = 676{,}000$.
- Bit strings of length 8: $2^8 = 256$.

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,672px)" class="dg" viewBox="0 0 600 235" role="img" aria-labelledby="dm-prod-t"><title id="dm-prod-t">Tree of choices: 3 shirts, then 2 trousers for each, gives 6 outfits.</title><defs><marker id="ah-dm-prod" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-dm-prod-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-dm-prod-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line" x1="300" y1="20" x2="105" y2="66"/><line class="dg-line" x1="105" y1="100" x2="58" y2="146"/><line class="dg-line" x1="105" y1="100" x2="152" y2="146"/><line class="dg-line" x1="300" y1="20" x2="300" y2="66"/><line class="dg-line" x1="300" y1="100" x2="253" y2="146"/><line class="dg-line" x1="300" y1="100" x2="347" y2="146"/><line class="dg-line" x1="300" y1="20" x2="495" y2="66"/><line class="dg-line" x1="495" y1="100" x2="448" y2="146"/><line class="dg-line" x1="495" y1="100" x2="542" y2="146"/><circle class="dg-head" cx="300" cy="20" r="6"/><rect class="dg-cell-a" x="61" y="66" width="88" height="34" rx="5"/><text class="dg-t-a" x="105" y="83" text-anchor="middle">shirt 1</text><rect class="dg-cell-b" x="16" y="146" width="84" height="34" rx="5"/><text class="dg-t-b" x="58" y="163" text-anchor="middle" style="font-size:13px">trouser A</text><text class="dg-t-strong" x="58" y="200" text-anchor="middle">1A</text><rect class="dg-cell-b" x="110" y="146" width="84" height="34" rx="5"/><text class="dg-t-b" x="152" y="163" text-anchor="middle" style="font-size:13px">trouser B</text><text class="dg-t-strong" x="152" y="200" text-anchor="middle">1B</text><rect class="dg-cell-a" x="256" y="66" width="88" height="34" rx="5"/><text class="dg-t-a" x="300" y="83" text-anchor="middle">shirt 2</text><rect class="dg-cell-b" x="211" y="146" width="84" height="34" rx="5"/><text class="dg-t-b" x="253" y="163" text-anchor="middle" style="font-size:13px">trouser A</text><text class="dg-t-strong" x="253" y="200" text-anchor="middle">2A</text><rect class="dg-cell-b" x="305" y="146" width="84" height="34" rx="5"/><text class="dg-t-b" x="347" y="163" text-anchor="middle" style="font-size:13px">trouser B</text><text class="dg-t-strong" x="347" y="200" text-anchor="middle">2B</text><rect class="dg-cell-a" x="451" y="66" width="88" height="34" rx="5"/><text class="dg-t-a" x="495" y="83" text-anchor="middle">shirt 3</text><rect class="dg-cell-b" x="406" y="146" width="84" height="34" rx="5"/><text class="dg-t-b" x="448" y="163" text-anchor="middle" style="font-size:13px">trouser A</text><text class="dg-t-strong" x="448" y="200" text-anchor="middle">3A</text><rect class="dg-cell-b" x="500" y="146" width="84" height="34" rx="5"/><text class="dg-t-b" x="542" y="163" text-anchor="middle" style="font-size:13px">trouser B</text><text class="dg-t-strong" x="542" y="200" text-anchor="middle">3B</text><text class="dg-t-muted" x="300" y="225" text-anchor="middle">3 × 2 = 6 outfits</text></svg><figcaption>The product rule as a tree. Every shirt branches into every pair of trousers, so the number of leaves is 3 × 2.</figcaption></figure>

## 2. The four basic counts

Choosing $r$ items from $n$:

| | Order matters | Order does not matter |
|---|---|---|
| **No repetition** | $P(n, r) = \dfrac{n!}{(n - r)!}$ | $\dbinom{n}{r} = \dfrac{n!}{r!\,(n - r)!}$ |
| **Repetition allowed** | $n^r$ | $\dbinom{n + r - 1}{r}$ |

**Examples.**

- **Permutation:** a president, secretary and treasurer from 10 people: $P(10, 3) = 10 \cdot 9 \cdot 8 = 720$.
- **Combination:** a committee of 3 from 10 people: $\binom{10}{3} = 120$. Each committee corresponds to $3! = 6$ ordered selections, and $720 / 6 = 120$.
- **With repetition, ordered:** 4-digit PINs: $10^4$.
- **With repetition, unordered:** 6 doughnuts chosen from 4 flavours: $\binom{6 + 4 - 1}{6} = \binom{9}{6} = 84$.

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,672px)" class="dg" viewBox="0 0 600 170" role="img" aria-labelledby="dm-perm-t"><title id="dm-perm-t">Six ordered pairs from A, B, C collapse to three unordered pairs.</title><defs><marker id="ah-dm-perm" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-dm-perm-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-dm-perm-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line" x1="126" y1="58" x2="153" y2="116" marker-end="url(#ah-dm-perm)"/><line class="dg-line" x1="200" y1="58" x2="173" y2="116" marker-end="url(#ah-dm-perm)"/><line class="dg-line" x1="296" y1="58" x2="323" y2="116" marker-end="url(#ah-dm-perm)"/><line class="dg-line" x1="370" y1="58" x2="343" y2="116" marker-end="url(#ah-dm-perm)"/><line class="dg-line" x1="466" y1="58" x2="493" y2="116" marker-end="url(#ah-dm-perm)"/><line class="dg-line" x1="540" y1="58" x2="513" y2="116" marker-end="url(#ah-dm-perm)"/><rect class="dg-cell-a" x="95" y="20" width="62" height="38" rx="5"/><text class="dg-t-a" x="126" y="39" text-anchor="middle">A B</text><rect class="dg-cell-a" x="169" y="20" width="62" height="38" rx="5"/><text class="dg-t-a" x="200" y="39" text-anchor="middle">B A</text><rect class="dg-cell-c" x="118" y="118" width="90" height="38" rx="5"/><text class="dg-t-c" x="163" y="137" text-anchor="middle">{A, B}</text><rect class="dg-cell-a" x="265" y="20" width="62" height="38" rx="5"/><text class="dg-t-a" x="296" y="39" text-anchor="middle">A C</text><rect class="dg-cell-a" x="339" y="20" width="62" height="38" rx="5"/><text class="dg-t-a" x="370" y="39" text-anchor="middle">C A</text><rect class="dg-cell-c" x="288" y="118" width="90" height="38" rx="5"/><text class="dg-t-c" x="333" y="137" text-anchor="middle">{A, C}</text><rect class="dg-cell-a" x="435" y="20" width="62" height="38" rx="5"/><text class="dg-t-a" x="466" y="39" text-anchor="middle">B C</text><rect class="dg-cell-a" x="509" y="20" width="62" height="38" rx="5"/><text class="dg-t-a" x="540" y="39" text-anchor="middle">C B</text><rect class="dg-cell-c" x="458" y="118" width="90" height="38" rx="5"/><text class="dg-t-c" x="503" y="137" text-anchor="middle">{B, C}</text><text class="dg-t-a" x="80" y="39" text-anchor="end">ordered</text><text class="dg-t-c" x="80" y="137" text-anchor="end">unordered</text></svg><ul class="dg-legend"><li><span class="dg-swatch a"></span>permutations: P(3, 2) = 6</li><li><span class="dg-swatch c"></span>combinations: 6 ÷ 2! = 3</li></ul><figcaption>Choosing 2 letters from A, B, C. Each combination is counted 2! = 2 times among the permutations, once per order.</figcaption></figure>

### Stars and bars

The last formula counts solutions of $x_1 + x_2 + \dots + x_n = r$ with every $x_i \ge 0$. Write $r$ stars and $n - 1$ bars in a row; the bars split the stars into $n$ groups. Choosing positions for the bars gives $\binom{r + n - 1}{n - 1} = \binom{r + n - 1}{r}$.

**Example.** $x_1 + x_2 + x_3 = 10$ with $x_i \ge 0$: $\binom{12}{2} = 66$ solutions. If each $x_i \ge 1$, substitute $y_i = x_i - 1$ to get $y_1 + y_2 + y_3 = 7$: $\binom{9}{2} = 36$.

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,627px)" class="dg" viewBox="0 0 560 115" role="img" aria-labelledby="dm-stars-t"><title id="dm-stars-t">Three stars, a bar, five stars, a bar, two stars: the solution 3, 5, 2.</title><defs><marker id="ah-dm-stars" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-dm-stars-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-dm-stars-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><path class="dg-line" d="M16,64 v7 h128 v-7"/><path class="dg-line" d="M192,64 v7 h216 v-7"/><path class="dg-line" d="M456,64 v7 h84 v-7"/><rect class="dg-cell-a" x="16" y="15" width="40" height="40" rx="3"/><text class="dg-t-a" x="36" y="35" text-anchor="middle">★</text><rect class="dg-cell-a" x="60" y="15" width="40" height="40" rx="3"/><text class="dg-t-a" x="80" y="35" text-anchor="middle">★</text><rect class="dg-cell-a" x="104" y="15" width="40" height="40" rx="3"/><text class="dg-t-a" x="124" y="35" text-anchor="middle">★</text><text class="dg-t-strong" x="80" y="92" text-anchor="middle">x₁ = 3</text><rect class="dg-cell-b" x="148" y="15" width="40" height="40" rx="3"/><text class="dg-t-b" x="168" y="35" text-anchor="middle">|</text><rect class="dg-cell-a" x="192" y="15" width="40" height="40" rx="3"/><text class="dg-t-a" x="212" y="35" text-anchor="middle">★</text><rect class="dg-cell-a" x="236" y="15" width="40" height="40" rx="3"/><text class="dg-t-a" x="256" y="35" text-anchor="middle">★</text><rect class="dg-cell-a" x="280" y="15" width="40" height="40" rx="3"/><text class="dg-t-a" x="300" y="35" text-anchor="middle">★</text><rect class="dg-cell-a" x="324" y="15" width="40" height="40" rx="3"/><text class="dg-t-a" x="344" y="35" text-anchor="middle">★</text><rect class="dg-cell-a" x="368" y="15" width="40" height="40" rx="3"/><text class="dg-t-a" x="388" y="35" text-anchor="middle">★</text><text class="dg-t-strong" x="300" y="92" text-anchor="middle">x₂ = 5</text><rect class="dg-cell-b" x="412" y="15" width="40" height="40" rx="3"/><text class="dg-t-b" x="432" y="35" text-anchor="middle">|</text><rect class="dg-cell-a" x="456" y="15" width="40" height="40" rx="3"/><text class="dg-t-a" x="476" y="35" text-anchor="middle">★</text><rect class="dg-cell-a" x="500" y="15" width="40" height="40" rx="3"/><text class="dg-t-a" x="520" y="35" text-anchor="middle">★</text><text class="dg-t-strong" x="498" y="92" text-anchor="middle">x₃ = 2</text></svg><ul class="dg-legend"><li><span class="dg-swatch a"></span>star: one unit</li><li><span class="dg-swatch b"></span>bar: separator</li></ul><figcaption>The solution 3 + 5 + 2 = 10. There are 12 positions, and choosing which 2 hold the bars fixes the solution: C(12, 2) = 66.</figcaption></figure>

### Arrangements with identical items

The number of distinct arrangements of $n$ items, where $n_1$ are alike of one kind, $n_2$ of another, and so on, is

$$
\frac{n!}{n_1!\, n_2! \cdots n_k!}
$$

**Example.** Arrangements of the letters of BANANA: $\dfrac{6!}{1!\, 3!\, 2!} = 60$.

## 3. The pigeonhole principle

If $N$ objects are placed in $k$ boxes, some box contains at least $\lceil N / k \rceil$ objects. In particular, if $N > k$, some box contains at least two.

**Examples.**

- Among any 367 people, two share a birthday (366 possible birthdays).
- In a class of 50, at least $\lceil 50/12 \rceil = 5$ were born in the same month.
- **Choose any 5 integers from 1 to 8. Two of them add up to 9.** The pairs $\{1,8\}, \{2,7\}, \{3,6\}, \{4,5\}$ are 4 boxes; 5 numbers put two in the same pair.

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,627px)" class="dg" viewBox="0 0 560 150" role="img" aria-labelledby="dm-pigeon-t"><title id="dm-pigeon-t">Numbers 1, 2, 3, 4, 6 in four boxes; the box {3, 6} gets two.</title><defs><marker id="ah-dm-pigeon" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-dm-pigeon-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-dm-pigeon-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><rect class="dg-cell" x="15" y="15" width="118" height="78" rx="5"/><circle class="dg-cell-a" cx="74" cy="54" r="18"/><text class="dg-t-a" x="74" y="54" text-anchor="middle">1</text><text class="dg-t-strong" x="74" y="112" text-anchor="middle">{1, 8}</text><rect class="dg-cell" x="152" y="15" width="118" height="78" rx="5"/><circle class="dg-cell-a" cx="211" cy="54" r="18"/><text class="dg-t-a" x="211" y="54" text-anchor="middle">2</text><text class="dg-t-strong" x="211" y="112" text-anchor="middle">{2, 7}</text><rect class="dg-cell-b" x="289" y="15" width="118" height="78" rx="5"/><circle class="dg-cell-b" cx="325" cy="54" r="18"/><text class="dg-t-b" x="325" y="54" text-anchor="middle">3</text><circle class="dg-cell-b" cx="371" cy="54" r="18"/><text class="dg-t-b" x="371" y="54" text-anchor="middle">6</text><text class="dg-t-strong" x="348" y="112" text-anchor="middle">{3, 6}</text><rect class="dg-cell" x="426" y="15" width="118" height="78" rx="5"/><circle class="dg-cell-a" cx="485" cy="54" r="18"/><text class="dg-t-a" x="485" y="54" text-anchor="middle">4</text><text class="dg-t-strong" x="485" y="112" text-anchor="middle">{4, 5}</text><text class="dg-t-b" x="280" y="138" text-anchor="middle">3 + 6 = 9</text></svg><figcaption>Five numbers, here 1, 2, 3, 4 and 6, go into four boxes, so one box must hold two. The two numbers in that box add up to 9.</figcaption></figure>

:::tip[Spotting pigeonhole problems]
They say "show that at least", "must" or "guarantee". The work is choosing the boxes cleverly.
:::

## 4. Inclusion–exclusion and derangements

For counting things that satisfy **at least one** of several conditions, add the single conditions, subtract the overlaps of pairs, add back triples, and so on. See the [worked example in Sets](/discrete-mathematics/sets/#6-inclusionexclusion).

A **derangement** is a permutation where no item stays in its own place: for example, $n$ letters put in $n$ envelopes with every one wrong. Inclusion–exclusion gives

$$
D_n = n! \left(1 - \frac{1}{1!} + \frac{1}{2!} - \frac{1}{3!} + \dots + (-1)^n \frac{1}{n!}\right)
$$

$D_1 = 0$, $D_2 = 1$, $D_3 = 2$, $D_4 = 9$, $D_5 = 44$. As $n$ grows, $D_n / n! \to 1/e \approx 0.368$.

## 5. The binomial theorem

$$
(x + y)^n = \sum_{k=0}^{n} \binom{n}{k} x^{n-k} y^k
$$

**Example.** $(x + y)^4 = x^4 + 4x^3y + 6x^2y^2 + 4xy^3 + y^4$. The coefficient of $x^5y^3$ in $(x + y)^8$ is $\binom{8}{3} = 56$.

**Useful identities:**

- **Pascal's identity:** $\binom{n}{k} = \binom{n-1}{k-1} + \binom{n-1}{k}$. Each row of Pascal's triangle is built from the row above.
- **Symmetry:** $\binom{n}{k} = \binom{n}{n-k}$.
- **Row sum:** $\sum_k \binom{n}{k} = 2^n$ (set $x = y = 1$): the number of subsets of an $n$-set.

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,627px)" class="dg" viewBox="0 0 560 300" role="img" aria-labelledby="dm-pascal-t"><title id="dm-pascal-t">Pascal&#x27;s triangle, rows 0 to 5, showing 4 + 6 = 10.</title><defs><marker id="ah-dm-pascal" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-dm-pascal-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-dm-pascal-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line-a" x1="244.4" y1="235.2" x2="256.4" y2="251.2" marker-end="url(#ah-dm-pascal-a)"/><line class="dg-line-a" x1="293.6" y1="235.2" x2="281.6" y2="251.2" marker-end="url(#ah-dm-pascal-a)"/><text class="dg-t-muted" x="40" y="28" text-anchor="middle">n = 0</text><circle class="dg-cell" cx="305" cy="28" r="19"/><text x="305" y="28" text-anchor="middle">1</text><text class="dg-t-muted" x="40" y="76" text-anchor="middle">n = 1</text><circle class="dg-cell" cx="269" cy="76" r="19"/><text x="269" y="76" text-anchor="middle">1</text><circle class="dg-cell" cx="341" cy="76" r="19"/><text x="341" y="76" text-anchor="middle">1</text><text class="dg-t-muted" x="40" y="124" text-anchor="middle">n = 2</text><circle class="dg-cell" cx="233" cy="124" r="19"/><text x="233" y="124" text-anchor="middle">1</text><circle class="dg-cell" cx="305" cy="124" r="19"/><text x="305" y="124" text-anchor="middle">2</text><circle class="dg-cell" cx="377" cy="124" r="19"/><text x="377" y="124" text-anchor="middle">1</text><text class="dg-t-muted" x="40" y="172" text-anchor="middle">n = 3</text><circle class="dg-cell" cx="197" cy="172" r="19"/><text x="197" y="172" text-anchor="middle">1</text><circle class="dg-cell" cx="269" cy="172" r="19"/><text x="269" y="172" text-anchor="middle">3</text><circle class="dg-cell" cx="341" cy="172" r="19"/><text x="341" y="172" text-anchor="middle">3</text><circle class="dg-cell" cx="413" cy="172" r="19"/><text x="413" y="172" text-anchor="middle">1</text><text class="dg-t-muted" x="40" y="220" text-anchor="middle">n = 4</text><circle class="dg-cell" cx="161" cy="220" r="19"/><text x="161" y="220" text-anchor="middle">1</text><circle class="dg-cell-a" cx="233" cy="220" r="19"/><text class="dg-t-a" x="233" y="220" text-anchor="middle">4</text><circle class="dg-cell-a" cx="305" cy="220" r="19"/><text class="dg-t-a" x="305" y="220" text-anchor="middle">6</text><circle class="dg-cell" cx="377" cy="220" r="19"/><text x="377" y="220" text-anchor="middle">4</text><circle class="dg-cell" cx="449" cy="220" r="19"/><text x="449" y="220" text-anchor="middle">1</text><text class="dg-t-muted" x="40" y="268" text-anchor="middle">n = 5</text><circle class="dg-cell" cx="125" cy="268" r="19"/><text x="125" y="268" text-anchor="middle">1</text><circle class="dg-cell" cx="197" cy="268" r="19"/><text x="197" y="268" text-anchor="middle">5</text><circle class="dg-cell-b" cx="269" cy="268" r="19"/><text class="dg-t-b" x="269" y="268" text-anchor="middle">10</text><circle class="dg-cell" cx="341" cy="268" r="19"/><text x="341" y="268" text-anchor="middle">10</text><circle class="dg-cell" cx="413" cy="268" r="19"/><text x="413" y="268" text-anchor="middle">5</text><circle class="dg-cell" cx="485" cy="268" r="19"/><text x="485" y="268" text-anchor="middle">1</text></svg><figcaption>Each entry is the sum of the two above it: C(4, 1) + C(4, 2) = 4 + 6 = 10 = C(5, 2). Row n lists the coefficients of (x + y)ⁿ.</figcaption></figure>

## Summary

- Sum rule for "or" with no overlap; product rule for "and then".
- Ordered without repetition: $P(n, r)$. Unordered without repetition: $\binom{n}{r}$. Ordered with repetition: $n^r$. Unordered with repetition: $\binom{n + r - 1}{r}$.
- Divide by $n_1!\, n_2! \cdots$ for identical items.
- Pigeonhole: $N$ items in $k$ boxes put at least $\lceil N/k \rceil$ in some box.
- $(x + y)^n$ expands with binomial coefficients $\binom{n}{k}$, which obey Pascal's identity.

## Check yourself

<details>
<summary>How many ways can 5 books be arranged on a shelf if two particular books must be next to each other?</summary>

Glue the two books into one block: $4!$ arrangements of the block and the other 3 books, times $2!$ orders inside the block. $24 \times 2 = 48$.
</details>

<details>
<summary>How many bit strings of length 10 contain exactly four 1s?</summary>

Choose the positions of the 1s: $\binom{10}{4} = 210$.
</details>

<details>
<summary>How many people are needed to guarantee that 3 share a birth month?</summary>

$2 \times 12 + 1 = 25$. With 24 people, it is possible to have exactly 2 in each month.
</details>
