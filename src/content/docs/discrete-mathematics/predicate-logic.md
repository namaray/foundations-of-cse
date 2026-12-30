---
title: Predicates and Quantifiers
description: Predicates, universal and existential quantifiers, negating quantified statements, nested quantifiers, translating English, and rules of inference with quantifiers.
sidebar:
  label: "2. Predicates and quantifiers"
  order: 2
lesson:
  module: Logic and proof
  prerequisites:
    - label: Propositional logic
      link: /discrete-mathematics/propositional-logic/
  outcomes:
    - Translate English sentences into quantified statements and back
    - Negate a statement with one or more quantifiers
    - Explain why the order of nested quantifiers matters
  keyIdea: A **predicate** such as $P(x)$ becomes a proposition once you choose $x$ or **quantify** it. $\forall x\, P(x)$ says $P$ holds for every $x$ in the domain; $\exists x\, P(x)$ says it holds for at least one. Negation swaps $\forall$ and $\exists$.
---

Propositional logic cannot express "every student passed" or "some number is prime", because those statements are about many objects at once. Predicate logic adds variables and quantifiers.

## 1. Predicates

A **predicate** is a statement with variables, such as $P(x)$: "$x > 3$". It is not a proposition until the variable has a value: $P(5)$ is true and $P(2)$ is false.

The **domain** (or universe of discourse) is the set of values the variable may take. The truth of a quantified statement depends on the domain.

## 2. Quantifiers

| Quantifier | Notation | Meaning | True when | False when |
|---|---|---|---|---|
| Universal | $\forall x\, P(x)$ | for every $x$, $P(x)$ | $P(x)$ holds for every $x$ | some $x$ makes $P(x)$ false (a **counterexample**) |
| Existential | $\exists x\, P(x)$ | there is an $x$ with $P(x)$ | at least one $x$ makes $P(x)$ true | $P(x)$ is false for every $x$ |

Over a finite domain $\{x_1, \dots, x_n\}$:

$$
\forall x\, P(x) \equiv P(x_1) \land \dots \land P(x_n), \qquad \exists x\, P(x) \equiv P(x_1) \lor \dots \lor P(x_n)
$$

**Example.** Domain: integers. $\forall x\, (x^2 \ge 0)$ is true. $\exists x\, (x^2 = 2)$ is false over the integers but true over the real numbers.

**Uniqueness:** $\exists! x\, P(x)$ means exactly one $x$ satisfies $P$.

## 3. Translating English

Two patterns cover most sentences:

| English | Logic | Note |
|---|---|---|
| "Every $S$ is $P$" | $\forall x\, (S(x) \to P(x))$ | use $\to$ with $\forall$ |
| "Some $S$ is $P$" | $\exists x\, (S(x) \land P(x))$ | use $\land$ with $\exists$ |

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,694px)" class="dg" viewBox="0 0 620 190" role="img" aria-labelledby="dm-quant-t"><title id="dm-quant-t">Every S is P: S inside P. Some S is P: S and P overlap. No S is P: S and P are apart.</title><defs><marker id="ah-dm-quant" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-dm-quant-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-dm-quant-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><circle class="dg-cell-a" cx="105" cy="90" r="75"/><circle class="dg-cell-b" cx="105" cy="105" r="40"/><text class="dg-t-a" x="105" y="38" text-anchor="middle">P</text><text class="dg-t-b" x="105" y="105" text-anchor="middle">S</text><circle class="dg-cell-b" cx="275" cy="90" r="55"/><circle class="dg-cell-a" cx="345" cy="90" r="55"/><circle class="dg-cell" cx="275" cy="90" r="55"/><circle class="dg-cell" cx="345" cy="90" r="55"/><path class="dg-region-c" fill-rule="evenodd" d="M310.0,47.6 A55,55 0 0 1 310.0,132.4 A55,55 0 0 1 310.0,47.6 Z"/><circle class="dg-outline" cx="275" cy="90" r="55"/><circle class="dg-outline" cx="345" cy="90" r="55"/><text class="dg-t-b" x="250" y="90" text-anchor="middle">S</text><text class="dg-t-a" x="370" y="90" text-anchor="middle">P</text><circle class="dg-head" cx="310" cy="82" r="4.5"/><text class="dg-t-strong" x="310" y="100" text-anchor="middle">x</text><circle class="dg-cell-b" cx="465" cy="90" r="45"/><circle class="dg-cell-a" cx="572" cy="90" r="45"/><text class="dg-t-b" x="465" y="90" text-anchor="middle">S</text><text class="dg-t-a" x="572" y="90" text-anchor="middle">P</text><text class="dg-t-strong" x="105" y="180" text-anchor="middle">Every S is P</text><text class="dg-t-strong" x="310" y="180" text-anchor="middle">Some S is P</text><text class="dg-t-strong" x="522" y="180" text-anchor="middle">No S is P</text></svg><figcaption>&quot;Every&quot; puts S inside P: nothing is in S and outside P. &quot;Some&quot; only needs one x in the overlap. &quot;No S is P&quot; is the negation of &quot;Some S is P&quot;.</figcaption></figure>

**Example.** Domain: all people. $S(x)$: "$x$ is a student", $P(x)$: "$x$ passed".

- "Every student passed": $\forall x\, (S(x) \to P(x))$.
- "Some student passed": $\exists x\, (S(x) \land P(x))$.

:::caution[Common mistake]
$\forall x\, (S(x) \land P(x))$ says *everyone is a student and passed*, which is far too strong. $\exists x\, (S(x) \to P(x))$ is true as soon as there is one non-student, which is far too weak.
:::

## 4. Negating quantifiers

De Morgan's laws for quantifiers:

$$
\neg \forall x\, P(x) \equiv \exists x\, \neg P(x), \qquad \neg \exists x\, P(x) \equiv \forall x\, \neg P(x)
$$

"Not everyone passed" means "someone did not pass". "Nobody cheated" means "everyone did not cheat".

**Worked example.** Negate "Every student has a laptop or a phone."

$$
\neg \forall x\, \big(S(x) \to (L(x) \lor F(x))\big) \equiv \exists x\, \big(S(x) \land \neg L(x) \land \neg F(x)\big)
$$

"Some student has neither a laptop nor a phone." The steps: swap the quantifier, then use $\neg(p \to q) \equiv p \land \neg q$ and De Morgan.

## 5. Nested quantifiers

With two variables, the **order matters** when the quantifiers differ. Let $L(x, y)$ mean "$x$ loves $y$".

| Statement | Meaning |
|---|---|
| $\forall x\, \exists y\, L(x, y)$ | everyone loves somebody (each person may love a different person) |
| $\exists y\, \forall x\, L(x, y)$ | there is one person whom everybody loves |
| $\forall x\, \forall y\, L(x, y)$ | everyone loves everyone |
| $\exists x\, \exists y\, L(x, y)$ | somebody loves somebody |

The second statement implies the first, but not the other way round.

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,582px)" class="dg" viewBox="0 0 520 250" role="img" aria-labelledby="dm-nested-t"><title id="dm-nested-t">For all x there exists y: each arrow may go to a different person. There exists y for all x: every arrow goes to the same person.</title><defs><marker id="ah-dm-nested" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-dm-nested-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-dm-nested-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><ellipse class="dg-cell" cx="47" cy="115" rx="30" ry="85"/><ellipse class="dg-cell" cx="203" cy="115" rx="30" ry="85"/><line class="dg-line-a" x1="60.5" y1="57.4" x2="188.6" y2="112.2" marker-end="url(#ah-dm-nested-a)"/><line class="dg-line-a" x1="60.5" y1="112.6" x2="188.6" y2="57.8" marker-end="url(#ah-dm-nested-a)"/><line class="dg-line-a" x1="61" y1="175" x2="188" y2="175" marker-end="url(#ah-dm-nested-a)"/><ellipse class="dg-cell" cx="317" cy="115" rx="30" ry="85"/><ellipse class="dg-cell" cx="473" cy="115" rx="30" ry="85"/><line class="dg-line-b" x1="330.5" y1="57.4" x2="458.6" y2="112.2" marker-end="url(#ah-dm-nested-b)"/><line class="dg-line-b" x1="331" y1="115" x2="458" y2="115" marker-end="url(#ah-dm-nested-b)"/><line class="dg-line-b" x1="330.5" y1="172.6" x2="458.6" y2="117.8" marker-end="url(#ah-dm-nested-b)"/><text class="dg-t-strong" x="37" y="55" text-anchor="middle">1</text><circle class="dg-head" cx="55" cy="55" r="4.5"/><text class="dg-t-strong" x="37" y="115" text-anchor="middle">2</text><circle class="dg-head" cx="55" cy="115" r="4.5"/><text class="dg-t-strong" x="37" y="175" text-anchor="middle">3</text><circle class="dg-head" cx="55" cy="175" r="4.5"/><text class="dg-t-strong" x="213" y="55" text-anchor="middle">a</text><circle class="dg-head" cx="195" cy="55" r="4.5"/><text class="dg-t-strong" x="213" y="115" text-anchor="middle">b</text><circle class="dg-head" cx="195" cy="115" r="4.5"/><text class="dg-t-strong" x="213" y="175" text-anchor="middle">c</text><circle class="dg-head" cx="195" cy="175" r="4.5"/><text class="dg-t-muted" x="47" y="17" text-anchor="middle">x</text><text class="dg-t-muted" x="203" y="17" text-anchor="middle">y</text><text class="dg-t-strong" x="125" y="220" text-anchor="middle">∀x ∃y L(x, y)</text><text class="dg-t-muted" x="125" y="240" text-anchor="middle">each x has its own y</text><text class="dg-t-strong" x="307" y="55" text-anchor="middle">1</text><circle class="dg-head" cx="325" cy="55" r="4.5"/><text class="dg-t-strong" x="307" y="115" text-anchor="middle">2</text><circle class="dg-head" cx="325" cy="115" r="4.5"/><text class="dg-t-strong" x="307" y="175" text-anchor="middle">3</text><circle class="dg-head" cx="325" cy="175" r="4.5"/><text class="dg-t-strong" x="483" y="55" text-anchor="middle">a</text><circle class="dg-head" cx="465" cy="55" r="4.5"/><text class="dg-t-b" x="483" y="115" text-anchor="middle">b</text><circle class="dg-head" cx="465" cy="115" r="4.5"/><text class="dg-t-strong" x="483" y="175" text-anchor="middle">c</text><circle class="dg-head" cx="465" cy="175" r="4.5"/><text class="dg-t-muted" x="317" y="17" text-anchor="middle">x</text><text class="dg-t-muted" x="473" y="17" text-anchor="middle">y</text><text class="dg-t-strong" x="395" y="220" text-anchor="middle">∃y ∀x L(x, y)</text><text class="dg-t-muted" x="395" y="240" text-anchor="middle">one y works for every x</text></svg><figcaption>An arrow from x to y means L(x, y). On the right, everyone also loves somebody, which is why ∃y ∀x implies ∀x ∃y. The left picture shows why the reverse fails.</figcaption></figure>

**A mathematical example.** Over the integers, $\forall x\, \exists y\, (x + y = 0)$ is true (take $y = -x$). But $\exists y\, \forall x\, (x + y = 0)$ is false: no single $y$ works for every $x$.

Quantifiers of the **same** kind can be swapped freely: $\forall x\, \forall y \equiv \forall y\, \forall x$.

**Negating nested quantifiers:** move $\neg$ inwards one quantifier at a time, swapping each one.

$$
\neg \forall x\, \exists y\, P(x, y) \equiv \exists x\, \forall y\, \neg P(x, y)
$$

<details class="go-deeper">
<summary>Go deeper: rules of inference with quantifiers</summary>

| Rule | From | Conclude |
|---|---|---|
| Universal instantiation | $\forall x\, P(x)$ | $P(c)$ for any particular $c$ |
| Universal generalisation | $P(c)$ for an **arbitrary** $c$ | $\forall x\, P(x)$ |
| Existential instantiation | $\exists x\, P(x)$ | $P(c)$ for some (new, unnamed) $c$ |
| Existential generalisation | $P(c)$ for some particular $c$ | $\exists x\, P(x)$ |

**Classic example.** "All humans are mortal. Socrates is human. Therefore Socrates is mortal." Universal instantiation gives $H(\text{Socrates}) \to M(\text{Socrates})$, then modus ponens gives $M(\text{Socrates})$.
</details>

## Summary

- A predicate becomes a proposition when its variables get values or are quantified.
- $\forall$ pairs naturally with $\to$, and $\exists$ pairs naturally with $\land$.
- Negation swaps $\forall$ and $\exists$ and pushes the $\neg$ inside.
- Changing the order of different quantifiers changes the meaning; $\forall x\, \exists y$ is weaker than $\exists y\, \forall x$.
- One counterexample disproves a universal statement; one example proves an existential one.

## Check yourself

<details>
<summary>Negate: "There is a course that every student has taken."</summary>

$\neg \exists c\, \forall s\, T(s, c) \equiv \forall c\, \exists s\, \neg T(s, c)$: "For every course, some student has not taken it."
</details>

<details>
<summary>Is ∀x ∃y (y > x) true over the natural numbers? What about ∃y ∀x (y > x)?</summary>

The first is true: for any $x$, take $y = x + 1$. The second is false: no natural number is larger than every natural number (including itself).
</details>

<details>
<summary>How do you prove "∀x P(x)" is false?</summary>

Give one counterexample: a specific $x$ in the domain for which $P(x)$ is false.
</details>
