---
title: Proof Techniques
description: Direct proof, proof by contrapositive, contradiction, cases, existence and counterexample, mathematical induction and strong induction, with classic worked proofs.
sidebar:
  label: "3. Proof techniques"
  order: 3
lesson:
  module: Logic and proof
  prerequisites:
    - label: Predicates and quantifiers
      link: /discrete-mathematics/predicate-logic/
  outcomes:
    - Choose a suitable proof method for a given statement
    - Write a proof by contradiction, such as the irrationality of √2
    - Prove a formula with mathematical induction, stating the base case and inductive step clearly
    - Tell when strong induction is needed
  keyIdea: A proof is a chain of justified steps from what you know to what you want. **Direct** proof goes forwards, **contrapositive** proves $\neg q \to \neg p$ instead, **contradiction** shows the opposite is impossible, and **induction** proves a statement for every natural number in two steps.
---

Most statements you will prove have the form "if $p$ then $q$" or "for every $n$, $P(n)$". This lesson gives a method for each situation, with a model proof you can imitate.

## 1. Direct proof

To prove $p \to q$: **assume $p$**, then reason step by step until you reach $q$.

**Claim.** If $n$ is odd, then $n^2$ is odd.

**Proof.** Suppose $n$ is odd, so $n = 2k + 1$ for some integer $k$. Then

$$
n^2 = 4k^2 + 4k + 1 = 2(2k^2 + 2k) + 1,
$$

which is odd. $\blacksquare$

Useful definitions: $n$ is **even** if $n = 2k$, **odd** if $n = 2k + 1$, and $a$ **divides** $b$ ($a \mid b$) if $b = ak$ for some integer $k$.

## 2. Proof by contrapositive

Since $p \to q \equiv \neg q \to \neg p$, you can instead **assume $\neg q$ and prove $\neg p$**. This helps when $\neg q$ gives you something concrete to work with.

**Claim.** If $n^2$ is even, then $n$ is even.

**Proof.** We prove the contrapositive: if $n$ is odd, then $n^2$ is odd. That is exactly the direct proof above. $\blacksquare$

## 3. Proof by contradiction

To prove a statement $S$: **assume $\neg S$** and derive something impossible, such as $r \land \neg r$. Then $\neg S$ must be false, so $S$ is true.

**Claim.** $\sqrt{2}$ is irrational.

**Proof.** Suppose instead that $\sqrt{2} = a/b$ with integers $a, b$, $b \ne 0$, and the fraction in lowest terms (no common factor).

1. Squaring gives $a^2 = 2b^2$, so $a^2$ is even.
2. By the contrapositive proof above, $a$ is even: $a = 2c$.
3. Then $4c^2 = 2b^2$, so $b^2 = 2c^2$ is even, and $b$ is even.
4. Now $a$ and $b$ are both even, contradicting "lowest terms".

So $\sqrt{2}$ is irrational. $\blacksquare$

**Another classic: there are infinitely many primes.** Suppose there are only finitely many, $p_1, \dots, p_n$. Let $N = p_1 p_2 \cdots p_n + 1$. Dividing $N$ by any $p_i$ leaves remainder 1, so no $p_i$ divides $N$. But every integer greater than 1 has a prime factor, so there is a prime not in the list. Contradiction. $\blacksquare$

## 4. Other methods

- **Proof by cases:** split into cases that cover every possibility and prove each one. For example, to show $n^2 + n$ is even, consider $n$ even and $n$ odd separately.
- **Existence proof:** to prove $\exists x\, P(x)$, give a specific example (constructive) or show one must exist without naming it (non-constructive).
- **Disproof by counterexample:** to show $\forall x\, P(x)$ is false, give one $x$ where $P(x)$ fails. "Every prime is odd" is false: 2.
- **Biconditional:** to prove $p \leftrightarrow q$, prove both $p \to q$ and $q \to p$.

## 5. Mathematical induction

To prove $P(n)$ for every integer $n \ge n_0$:

1. **Base case:** prove $P(n_0)$.
2. **Inductive step:** assume $P(k)$ for an arbitrary $k \ge n_0$ (the **inductive hypothesis**) and prove $P(k + 1)$.

Like dominoes: the first one falls, and each one knocks over the next, so they all fall.

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,672px)" class="dg" viewBox="0 0 600 230" role="img" aria-labelledby="dm-domino-t"><title id="dm-domino-t">Induction as dominoes. With a base case all fall; without one, none is pushed.</title><defs><marker id="ah-dm-domino" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-dm-domino-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-dm-domino-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line-a" x1="118" y1="49" x2="163" y2="49" marker-end="url(#ah-dm-domino-a)"/><line class="dg-line-a" x1="223" y1="49" x2="268" y2="49" marker-end="url(#ah-dm-domino-a)"/><line class="dg-line-a" x1="328" y1="49" x2="373" y2="49" marker-end="url(#ah-dm-domino-a)"/><line class="dg-line-a" x1="433" y1="49" x2="478" y2="49" marker-end="url(#ah-dm-domino-a)"/><line class="dg-line-b" x1="15" y1="49" x2="58" y2="49" marker-end="url(#ah-dm-domino-b)"/><line class="dg-line" x1="118" y1="164" x2="163" y2="164" marker-end="url(#ah-dm-domino)" stroke-dasharray="5 4"/><line class="dg-line" x1="223" y1="164" x2="268" y2="164" marker-end="url(#ah-dm-domino)" stroke-dasharray="5 4"/><line class="dg-line" x1="328" y1="164" x2="373" y2="164" marker-end="url(#ah-dm-domino)" stroke-dasharray="5 4"/><line class="dg-line" x1="433" y1="164" x2="478" y2="164" marker-end="url(#ah-dm-domino)" stroke-dasharray="5 4"/><rect class="dg-cell-b" x="60" y="20" width="58" height="58" rx="5"/><text class="dg-t-b" x="89" y="49" text-anchor="middle" style="font-size:14px">P(1)</text><rect class="dg-cell-c" x="165" y="20" width="58" height="58" rx="5"/><text class="dg-t-c" x="194" y="49" text-anchor="middle" style="font-size:14px">P(2)</text><rect class="dg-cell-c" x="270" y="20" width="58" height="58" rx="5"/><text class="dg-t-c" x="299" y="49" text-anchor="middle" style="font-size:14px">P(3)</text><rect class="dg-cell-c" x="375" y="20" width="58" height="58" rx="5"/><text class="dg-t-c" x="404" y="49" text-anchor="middle" style="font-size:14px">P(4)</text><rect class="dg-cell-c" x="480" y="20" width="58" height="58" rx="5"/><text class="dg-t-c" x="509" y="49" text-anchor="middle" style="font-size:14px">…</text><text class="dg-t-muted" x="300" y="96" text-anchor="middle">Base case + inductive step: everything falls</text><rect class="dg-cell-dim" x="60" y="135" width="58" height="58" rx="5"/><text x="89" y="164" text-anchor="middle" style="font-size:14px">P(1)</text><rect class="dg-cell-dim" x="165" y="135" width="58" height="58" rx="5"/><text x="194" y="164" text-anchor="middle" style="font-size:14px">P(2)</text><rect class="dg-cell-dim" x="270" y="135" width="58" height="58" rx="5"/><text x="299" y="164" text-anchor="middle" style="font-size:14px">P(3)</text><rect class="dg-cell-dim" x="375" y="135" width="58" height="58" rx="5"/><text x="404" y="164" text-anchor="middle" style="font-size:14px">P(4)</text><rect class="dg-cell-dim" x="480" y="135" width="58" height="58" rx="5"/><text x="509" y="164" text-anchor="middle" style="font-size:14px">…</text><text class="dg-t-muted" x="300" y="211" text-anchor="middle">Inductive step only: nothing starts the chain</text></svg><ul class="dg-legend"><li><span class="dg-swatch b"></span>base case</li><li><span class="dg-swatch c"></span>proved by the chain</li><li><span class="dg-swatch dim"></span>never proved</li></ul><figcaption>Each arrow is the inductive step P(k) ⇒ P(k + 1). The base case is the push that makes the first one true.</figcaption></figure>

**Claim.** For every $n \ge 1$,

$$
1 + 2 + \dots + n = \frac{n(n+1)}{2}.
$$

**Proof.**

- *Base case* $n = 1$: the left side is 1 and the right side is $\frac{1 \cdot 2}{2} = 1$.
- *Inductive step.* Assume $1 + \dots + k = \frac{k(k+1)}{2}$. Then

$$
1 + \dots + k + (k+1) = \frac{k(k+1)}{2} + (k + 1) = \frac{(k+1)(k+2)}{2},
$$

which is the formula for $n = k + 1$. $\blacksquare$

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,515px)" class="dg" viewBox="0 0 460 215" role="img" aria-labelledby="dm-stairs-t"><title id="dm-stairs-t">Two copies of the staircase 1 + 2 + 3 + 4 fill a 4 by 5 rectangle.</title><defs><marker id="ah-dm-stairs" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-dm-stairs-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-dm-stairs-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><rect class="dg-cell-a" x="140" y="40" width="36" height="36" rx="2"/><rect class="dg-cell-b" x="176" y="40" width="36" height="36" rx="2"/><rect class="dg-cell-b" x="212" y="40" width="36" height="36" rx="2"/><rect class="dg-cell-b" x="248" y="40" width="36" height="36" rx="2"/><rect class="dg-cell-b" x="284" y="40" width="36" height="36" rx="2"/><rect class="dg-cell-a" x="140" y="76" width="36" height="36" rx="2"/><rect class="dg-cell-a" x="176" y="76" width="36" height="36" rx="2"/><rect class="dg-cell-b" x="212" y="76" width="36" height="36" rx="2"/><rect class="dg-cell-b" x="248" y="76" width="36" height="36" rx="2"/><rect class="dg-cell-b" x="284" y="76" width="36" height="36" rx="2"/><rect class="dg-cell-a" x="140" y="112" width="36" height="36" rx="2"/><rect class="dg-cell-a" x="176" y="112" width="36" height="36" rx="2"/><rect class="dg-cell-a" x="212" y="112" width="36" height="36" rx="2"/><rect class="dg-cell-b" x="248" y="112" width="36" height="36" rx="2"/><rect class="dg-cell-b" x="284" y="112" width="36" height="36" rx="2"/><rect class="dg-cell-a" x="140" y="148" width="36" height="36" rx="2"/><rect class="dg-cell-a" x="176" y="148" width="36" height="36" rx="2"/><rect class="dg-cell-a" x="212" y="148" width="36" height="36" rx="2"/><rect class="dg-cell-a" x="248" y="148" width="36" height="36" rx="2"/><rect class="dg-cell-b" x="284" y="148" width="36" height="36" rx="2"/><text class="dg-t-a" x="128" y="58" text-anchor="end">1</text><text class="dg-t-a" x="128" y="94" text-anchor="end">2</text><text class="dg-t-a" x="128" y="130" text-anchor="end">3</text><text class="dg-t-a" x="128" y="166" text-anchor="end">4</text><text class="dg-t-strong" x="230" y="22" text-anchor="middle">n + 1 = 5 columns</text><text class="dg-t-strong" x="335" y="112">n = 4 rows</text><text class="dg-t-strong" x="230" y="203" text-anchor="middle">2 × (1 + 2 + 3 + 4) = 4 × 5</text></svg><ul class="dg-legend"><li><span class="dg-swatch a"></span>1 + 2 + 3 + 4</li><li><span class="dg-swatch b"></span>a second copy, turned round</li></ul><figcaption>Why the formula is true for n = 4: two copies of 1 + 2 + 3 + 4 fill a rectangle of n(n + 1) squares, so one copy is half of it.</figcaption></figure>

**Another example.** Prove that $3 \mid (n^3 - n)$ for all $n \ge 0$.

- Base: $0^3 - 0 = 0$, which 3 divides.
- Step: $(k+1)^3 - (k+1) = (k^3 - k) + 3k^2 + 3k$. The first part is divisible by 3 by the hypothesis, and $3k^2 + 3k = 3(k^2 + k)$ is too. $\blacksquare$

### Why the base case is needed

The inductive step only proves "**if** $P(k)$ is true, **then** $P(k+1)$ is true". It never shows that any $P(k)$ actually is true. Without a base case, you can "prove" something false.

**False claim.** $n = n + 1$ for every $n \ge 1$.

- *Inductive step:* assume $k = k + 1$. Add 1 to both sides: $k + 1 = k + 2$, which is the claim for $k + 1$. The step is valid.
- *Base case:* $1 = 2$ is false, so the proof fails here.

The dominoes are lined up correctly, but nothing knocks over the first one.

:::tip[Writing induction proofs that get full marks]
State the claim $P(n)$, do the base case explicitly, write the inductive hypothesis in full, and point out exactly where you use it.
:::

## 6. Strong induction

In the inductive step, assume $P(n_0), P(n_0 + 1), \dots, P(k)$ **all** hold, then prove $P(k + 1)$. Use it when $P(k + 1)$ depends on cases further back than $P(k)$.

**Claim.** Every integer $n \ge 2$ is a product of primes.

**Proof.** Base: 2 is prime. Step: consider $k + 1$. If it is prime, we are done. Otherwise $k + 1 = ab$ with $2 \le a, b \le k$. By the strong inductive hypothesis, $a$ and $b$ are products of primes, so $ab$ is too. $\blacksquare$

Ordinary induction would only let us assume the result for $k$, which does not help with $a$ and $b$.

<details class="go-deeper">
<summary>Go deeper: the well-ordering principle</summary>

Every non-empty set of positive integers has a smallest element. Induction, strong induction and well-ordering are equivalent; each can be proved from the others. Well-ordering often gives neat proofs by contradiction: take the *smallest* counterexample and show a smaller one exists.
</details>

## Summary

- **Direct:** assume $p$, derive $q$.
- **Contrapositive:** assume $\neg q$, derive $\neg p$.
- **Contradiction:** assume the statement is false and reach an impossibility.
- **Induction:** prove a base case, then show $P(k) \Rightarrow P(k+1)$.
- **Strong induction:** assume all earlier cases, useful when a case depends on several smaller ones.

## Check yourself

<details>
<summary>What is wrong with this "proof" that all horses are the same colour? Base n = 1 is fine; for k + 1 horses, remove one horse and then another, and the overlapping groups share a colour.</summary>

The inductive step fails going from $k = 1$ to $k + 1 = 2$: the two groups of one horse each do not overlap, so nothing links their colours.
</details>

<details>
<summary>Why does an induction proof need a base case?</summary>

The inductive step only shows that each case implies the next one. The base case gives a first case that is actually true, so the chain has somewhere to start. Without it, false claims such as $n = n + 1$ pass the inductive step.
</details>

<details>
<summary>Which method would you use to prove "if 3n + 2 is odd, then n is odd"?</summary>

Contrapositive: assume $n$ is even, $n = 2k$. Then $3n + 2 = 6k + 2 = 2(3k + 1)$ is even.
</details>

<details>
<summary>When do you need strong induction instead of ordinary induction?</summary>

When proving $P(k+1)$ needs the result for values other than just $k$, for example a factorisation into smaller parts, or a recurrence such as $a_{k+1} = a_k + a_{k-1}$.
</details>
