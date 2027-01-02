---
title: "Discrete Mathematics: demo class prep"
description: "Demo classes and follow-up questions for Discrete Mathematics."
sidebar:
  label: "Discrete Mathematics"
  order: 3
tableOfContents:
  maxHeadingLevel: 2
---

12 topics you could be asked to teach, with the basics first. Open a topic to see a short class, what to put on the whiteboard, and follow-up questions with answers.

To practise, read the steps once, close the page, and teach the topic aloud. [How to run the session](/demo-class/)

## 1. Sets and Venn diagrams

**In one sentence:** A set is a collection of different things, and a Venn diagram shows how two sets overlap.

<details class="demo-topic">
<summary>Class, whiteboard and questions<span class="sr-only">: Sets and Venn diagrams</span></summary>

### Your class

| Step | Say | Write or draw |
|---|---|---|
| 1. Hook | Some of you like tea, some like coffee, and some like both. How can I draw that? | Two overlapping circles. Pause for an answer. |
| 2. Define | A set is a collection of distinct objects. Order does not matter, and repeats do not count. | {1, 2, 3} = {3, 1, 2, 2} |
| 3. Show | Let A be 1, 2, 3, 4 and B be 3, 4, 5, 6. Where does 3 go? In the overlap. | The Venn diagram, one number at a time |
| 4. Operations | Union is everything in either. Intersection is the overlap. Difference is what is in A but not in B. | A ∪ B, A ∩ B, A − B |
| 5. Count | 4 plus 4 is 8, but the union has only 6. Why? We counted 3 and 4 twice, so subtract them. | 4 + 4 − 2 = 6 |
| 6. Check | What is B − A? | Take answers. {5, 6}. It is not the same as A − B. |

### Your whiteboard

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,515px)" class="dg" viewBox="0 0 460 230" role="img" aria-labelledby="dm-setex-t"><title id="dm-setex-t">Venn diagram of A = {1,2,3,4} and B = {3,4,5,6} in U = {1..8}.</title><defs><marker id="ah-dm-setex" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-dm-setex-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-dm-setex-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><rect class="dg-cell" x="10" y="10" width="440" height="210" rx="6"/><circle class="dg-cell" cx="180" cy="118" r="82"/><circle class="dg-cell" cx="280" cy="118" r="82"/><path class="dg-region" fill-rule="evenodd" d="M230.0,53.0 A82,82 0 0 1 230.0,183.0 A82,82 0 0 1 230.0,53.0 Z"/><rect class="dg-outline" x="10" y="10" width="440" height="210" rx="6"/><circle class="dg-outline" cx="180" cy="118" r="82"/><circle class="dg-outline" cx="280" cy="118" r="82"/><text class="dg-t-strong" x="120" y="28" text-anchor="middle">A</text><text class="dg-t-strong" x="340" y="28" text-anchor="middle">B</text><text class="dg-t-muted" x="434" y="28" text-anchor="middle">U</text><text x="135" y="98" text-anchor="middle">1</text><text x="135" y="138" text-anchor="middle">2</text><text x="230" y="98" text-anchor="middle">3</text><text x="230" y="138" text-anchor="middle">4</text><text x="325" y="98" text-anchor="middle">5</text><text x="325" y="138" text-anchor="middle">6</text><text x="415" y="98" text-anchor="middle">7</text><text x="415" y="138" text-anchor="middle">8</text></svg><figcaption>A = {1, 2, 3, 4} and B = {3, 4, 5, 6}, inside U = {1, …, 8}. Each number goes in exactly one region.</figcaption></figure>

```text
A ∪ B = {1, 2, 3, 4, 5, 6}     in A or B (or both)
A ∩ B = {3, 4}                 in both
A − B = {1, 2}                 in A, not in B
A′    = {5, 6, 7, 8}           in U, not in A

|A ∪ B| = |A| + |B| − |A ∩ B|
   6    =  4  +  4  −    2
```

### Follow-up questions

**The basics**

1. **What is the difference between a subset and a proper subset?** A ⊆ B means every element of A is in B, and they may be equal. A proper subset, A ⊂ B, cannot be equal to B.
2. **What is a power set?** The set of all subsets. A set with n elements has 2ⁿ subsets, because each element is either in or out.
3. **Is the empty set a subset of every set?** Yes. It has no element that could break the rule.
4. **What is the difference between ∅ and {∅}?** ∅ has no elements. {∅} has one element, which is the empty set.

**Going deeper**

5. **State De Morgan's laws.** (A ∪ B)′ = A′ ∩ B′, and (A ∩ B)′ = A′ ∪ B′. Not in either means outside both.
6. **What is the formula for three sets?** |A ∪ B ∪ C| = |A| + |B| + |C| − |A ∩ B| − |A ∩ C| − |B ∩ C| + |A ∩ B ∩ C|.
7. **Where are sets used in computer science?** In databases, where tables are sets of rows, in SQL `UNION` and `INTERSECT`, and in data types such as Python's `set`.

**About teaching**

8. **How would you involve the class?** Ask who likes tea and who likes coffee, and place real names in the diagram. Then count the union together.

**Common mistake:** adding the sizes of two sets and forgetting to subtract the overlap.

Full lesson: [Sets](/discrete-mathematics/sets/)

</details>

## 2. Truth tables and "if … then"

**In one sentence:** A truth table lists every possible case, so we can see exactly when a statement is true.

<details class="demo-topic">
<summary>Class, whiteboard and questions<span class="sr-only">: Truth tables and &quot;if … then&quot;</span></summary>

### Your class

| Step | Say | Write or draw |
|---|---|---|
| 1. Hook | I say: "If it rains, I will bring an umbrella." It does not rain, and I bring one anyway. Did I lie? | p: it rains, q: I bring an umbrella. Pause. |
| 2. Define | A proposition is a sentence that is either true or false. We join them with and, or, not, and if–then. | ∧ ∨ ¬ → |
| 3. Show | With two propositions there are four cases. I will fill the table for p implies q. | The table, row by row |
| 4. Explain | I lied only once: it rained and I had no umbrella. That is the only false row. | Circle the row T, F, F |
| 5. Surprise | When it does not rain, I promised nothing. So the statement counts as true. | Mark the last two rows |
| 6. Check | Is "if q then p" the same statement? | Take answers. No. Having an umbrella does not mean it rained. |

### Your whiteboard

```text
p: it rains       q: I bring an umbrella

p   q     p → q
T   T       T       promise kept
T   F       F       promise broken  ← the only false case
F   T       T       no rain, no promise
F   F       T       no rain, no promise
```

```text
p → q      if p then q
q → p      converse           NOT the same
¬q → ¬p    contrapositive     the same as p → q
```

### Follow-up questions

**The basics**

1. **How many rows does a truth table need?** 2ⁿ rows for n variables, because each variable can be true or false.
2. **What are a tautology and a contradiction?** A tautology is always true, such as p ∨ ¬p. A contradiction is always false, such as p ∧ ¬p.
3. **What is the difference between "or" and "exclusive or"?** p ∨ q is true when at least one is true. p ⊕ q is true when exactly one is true.
4. **What does p ↔ q mean?** Both have the same truth value. It is the same as (p → q) ∧ (q → p).

**Going deeper**

5. **Write p → q without the arrow.** ¬p ∨ q. Its truth table is the same.
6. **What is the negation of p → q?** p ∧ ¬q: it rained and I had no umbrella. It is not another "if" statement.
7. **Is "x + 1 = 5" a proposition?** No, because its truth depends on x. It becomes one when x has a value or a quantifier.

**About teaching**

8. **Students don't accept that false → true is true. What do you say?** Ask, "Did I break my promise?" If it did not rain, nobody can say that I lied. Not broken means true.

**Common mistake:** thinking a statement and its converse mean the same thing.

Full lesson: [Propositional Logic](/discrete-mathematics/propositional-logic/)

</details>

## 3. Quantifiers: "for all" and "there exists"

**In one sentence:** "For all" says something is true for every case, and "there exists" says it is true for at least one.

<details class="demo-topic">
<summary>Class, whiteboard and questions<span class="sr-only">: Quantifiers: &quot;for all&quot; and &quot;there exists&quot;</span></summary>

### Your class

| Step | Say | Write or draw |
|---|---|---|
| 1. Hook | I say "All students here have a laptop." How many students do you need to prove me wrong? | Title. Pause for an answer. |
| 2. Define | Just one. "For all" is a claim about everyone. "There exists" is a claim about at least one. | ∀ for all, ∃ there exists |
| 3. Show | Let L(x) mean "x has a laptop". Now I can write both sentences in symbols. | ∀x L(x) and ∃x L(x) |
| 4. Prove | To prove "for all", check every case. To break it, show one case that fails: a counterexample. | The proof table |
| 5. Negate | The opposite of "all have a laptop" is not "none has". It is "someone does not". | ¬∀x L(x) ≡ ∃x ¬L(x) |
| 6. Check | What is the opposite of "some student is late"? | Take answers. "No student is late", which means every student is on time. |

### Your whiteboard

```text
L(x): x has a laptop

∀x L(x)      every student has a laptop
∃x L(x)      at least one student has a laptop

            to show TRUE         to show FALSE
∀x          check every case     find ONE counterexample
∃x          find ONE example     check every case

NEGATION:  flip the quantifier, then negate inside

¬∀x L(x)  ≡  ∃x ¬L(x)     someone has no laptop
¬∃x L(x)  ≡  ∀x ¬L(x)     nobody has a laptop
```

### Follow-up questions

**The basics**

1. **What is a predicate?** A statement with a variable, such as "x is even". It becomes true or false when x gets a value.
2. **What is the domain?** The set of values the variable can take. "Every x has x² ≥ x" is true for integers but false for real numbers, for example 0.5.
3. **What is a counterexample?** One case that makes a "for all" statement false. "All primes are odd" is broken by 2.
4. **Write "Every student passed" in symbols.** ∀x (S(x) → P(x)), if x ranges over all people. S(x) means x is a student, and P(x) means x passed.

**Going deeper**

5. **Write "Some student passed" in symbols.** ∃x (S(x) ∧ P(x)). Use "and" with ∃, and "implies" with ∀.
6. **Does the order of ∀ and ∃ matter?** Yes. ∀x ∃y: everyone loves someone, maybe a different person each time. ∃y ∀x: there is one person whom everyone loves.
7. **If the domain is empty, is ∀x P(x) true?** Yes. There is no case that breaks it. This is called vacuously true.

**About teaching**

8. **How would you make the negation easy?** Use the class. Say a false sentence about everyone, and let one student prove you wrong by standing up.

**Common mistake:** writing the negation of "all are" as "none are".

Full lesson: [Predicate Logic](/discrete-mathematics/predicate-logic/)

</details>

## 4. Mathematical induction

**In one sentence:** Induction proves a statement for every whole number by proving the first case and showing that each case leads to the next.

<details class="demo-topic">
<summary>Class, whiteboard and questions<span class="sr-only">: Mathematical induction</span></summary>

### Your class

| Step | Say | Write or draw |
|---|---|---|
| 1. Hook | How do you make a thousand dominoes fall without touching each one? | A row of dominoes. Pause for an answer. |
| 2. Define | Two things are needed. The first one falls, and each one knocks down the next. | 1. Base case   2. Inductive step |
| 3. Claim | Let's prove that 1 + 2 + … + n equals n(n + 1)/2. | The formula |
| 4. Base | For n = 1, the left side is 1, and the right side is 1 × 2 / 2, also 1. The first domino falls. | n = 1: 1 = 1 ✓ |
| 5. Step | Assume it works for k. Now add k + 1 to both sides, and we get the same formula with k + 1. | The algebra, line by line |
| 6. Check | What if I prove the step but forget the base case? | Take answers. The dominoes are ready, but nobody pushed the first one. |

### Your whiteboard

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,672px)" class="dg" viewBox="0 0 600 230" role="img" aria-labelledby="dm-domino-t"><title id="dm-domino-t">Induction as dominoes. With a base case all fall; without one, none is pushed.</title><defs><marker id="ah-dm-domino" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-dm-domino-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-dm-domino-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line-a" x1="118" y1="49" x2="163" y2="49" marker-end="url(#ah-dm-domino-a)"/><line class="dg-line-a" x1="223" y1="49" x2="268" y2="49" marker-end="url(#ah-dm-domino-a)"/><line class="dg-line-a" x1="328" y1="49" x2="373" y2="49" marker-end="url(#ah-dm-domino-a)"/><line class="dg-line-a" x1="433" y1="49" x2="478" y2="49" marker-end="url(#ah-dm-domino-a)"/><line class="dg-line-b" x1="15" y1="49" x2="58" y2="49" marker-end="url(#ah-dm-domino-b)"/><line class="dg-line" x1="118" y1="164" x2="163" y2="164" marker-end="url(#ah-dm-domino)" stroke-dasharray="5 4"/><line class="dg-line" x1="223" y1="164" x2="268" y2="164" marker-end="url(#ah-dm-domino)" stroke-dasharray="5 4"/><line class="dg-line" x1="328" y1="164" x2="373" y2="164" marker-end="url(#ah-dm-domino)" stroke-dasharray="5 4"/><line class="dg-line" x1="433" y1="164" x2="478" y2="164" marker-end="url(#ah-dm-domino)" stroke-dasharray="5 4"/><rect class="dg-cell-b" x="60" y="20" width="58" height="58" rx="5"/><text class="dg-t-b" x="89" y="49" text-anchor="middle" style="font-size:14px">P(1)</text><rect class="dg-cell-c" x="165" y="20" width="58" height="58" rx="5"/><text class="dg-t-c" x="194" y="49" text-anchor="middle" style="font-size:14px">P(2)</text><rect class="dg-cell-c" x="270" y="20" width="58" height="58" rx="5"/><text class="dg-t-c" x="299" y="49" text-anchor="middle" style="font-size:14px">P(3)</text><rect class="dg-cell-c" x="375" y="20" width="58" height="58" rx="5"/><text class="dg-t-c" x="404" y="49" text-anchor="middle" style="font-size:14px">P(4)</text><rect class="dg-cell-c" x="480" y="20" width="58" height="58" rx="5"/><text class="dg-t-c" x="509" y="49" text-anchor="middle" style="font-size:14px">…</text><text class="dg-t-muted" x="300" y="96" text-anchor="middle">Base case + inductive step: everything falls</text><rect class="dg-cell-dim" x="60" y="135" width="58" height="58" rx="5"/><text x="89" y="164" text-anchor="middle" style="font-size:14px">P(1)</text><rect class="dg-cell-dim" x="165" y="135" width="58" height="58" rx="5"/><text x="194" y="164" text-anchor="middle" style="font-size:14px">P(2)</text><rect class="dg-cell-dim" x="270" y="135" width="58" height="58" rx="5"/><text x="299" y="164" text-anchor="middle" style="font-size:14px">P(3)</text><rect class="dg-cell-dim" x="375" y="135" width="58" height="58" rx="5"/><text x="404" y="164" text-anchor="middle" style="font-size:14px">P(4)</text><rect class="dg-cell-dim" x="480" y="135" width="58" height="58" rx="5"/><text x="509" y="164" text-anchor="middle" style="font-size:14px">…</text><text class="dg-t-muted" x="300" y="211" text-anchor="middle">Inductive step only: nothing starts the chain</text></svg><ul class="dg-legend"><li><span class="dg-swatch b"></span>base case</li><li><span class="dg-swatch c"></span>proved by the chain</li><li><span class="dg-swatch dim"></span>never proved</li></ul><figcaption>The base case pushes the first domino. The inductive step makes sure each one hits the next.</figcaption></figure>

```text
Claim:  1 + 2 + … + n  =  n(n + 1) / 2

BASE    n = 1:   1 = 1 × 2 / 2 = 1  ✓

ASSUME  n = k:   1 + 2 + … + k = k(k + 1) / 2

STEP    add (k + 1) to both sides:

        1 + … + k + (k + 1) = k(k + 1)/2 + (k + 1)
                            = (k + 1)(k/2 + 1)
                            = (k + 1)(k + 2) / 2  ✓

So it is true for every n ≥ 1.
```

### Follow-up questions

**The basics**

1. **What are the steps of induction?** Prove the base case. Assume the statement for k. Use that to prove it for k + 1. Conclude that it holds for all n.
2. **What is the inductive hypothesis?** The assumption that the statement is true for n = k.
3. **Is it not circular to assume what you want to prove?** No. We assume it for one value k only, and prove that k leads to k + 1. The base case gives the first true value.
4. **What is the sum from 1 to 100?** 100 × 101 / 2 = 5050.

**Going deeper**

5. **What is strong induction?** You assume the statement for all values up to k, not only k. It helps when a case depends on several earlier ones.
6. **Must the base case be n = 1?** No. Start at the first value the claim is about. For example, 2ⁿ > n² holds for all n ≥ 5.
7. **How is induction connected to programming?** It is the way to prove that recursion and loops are correct. The base case matches the recursion's base case.

**About teaching**

8. **What if the algebra confuses the class?** Show a small case first. Write the sum for 4, add 5, and see that the formula for 5 appears.

**Common mistake:** not using the assumption in the step. If you never used it, you did not do induction.

Full lesson: [Proof Techniques](/discrete-mathematics/proof-techniques/)

</details>

## 5. Proof by contradiction

**In one sentence:** In a proof by contradiction, you assume the opposite of what you want and show that it leads to something impossible.

<details class="demo-topic">
<summary>Class, whiteboard and questions<span class="sr-only">: Proof by contradiction</span></summary>

### Your class

| Step | Say | Write or draw |
|---|---|---|
| 1. Hook | The floor is completely dry. Someone says "It rained in here last night." How do you show that they are wrong? | Title. Pause for an answer. |
| 2. Define | You say: suppose it did. Then the floor would be wet. It is dry, so it did not rain. That is a proof by contradiction. | Assume the opposite → impossible → so it is false |
| 3. Claim | We prove that the square root of 2 is not a fraction. So assume that it is. | √2 = a/b in lowest terms |
| 4. Work | Square both sides: a² = 2b². So a² is even, and that means a is even. Write a = 2c. | a = 2c |
| 5. Finish | Put it back: b² = 2c², so b is even too. But we said the fraction was in lowest terms. That is impossible. | Both even: contradiction |
| 6. Check | Which sentence in the proof was the wrong one? | Take answers. The first: that √2 is a fraction. |

### Your whiteboard

```text
Claim: √2 is irrational (not a fraction)

ASSUME THE OPPOSITE
    √2 = a / b      in lowest terms

FOLLOW THE LOGIC
    2 = a² / b²
    a² = 2b²        so a² is even, so a is even
    let a = 2c
    4c² = 2b²
    b² = 2c²        so b² is even, so b is even

CONTRADICTION
    a and b are both even,
    so a/b was NOT in lowest terms.

So the assumption is false: √2 is irrational.
```

### Follow-up questions

**The basics**

1. **What is an irrational number?** A real number that cannot be written as a fraction of two integers. Examples are √2 and π.
2. **If a² is even, why is a even?** If a were odd, then a² would be odd, because odd × odd is odd. So a must be even.
3. **What does "in lowest terms" mean?** The top and bottom have no common factor except 1. So they cannot both be even.
4. **What other proof methods are there?** Direct proof, contrapositive, induction, proof by cases, and disproof by counterexample.

**Going deeper**

5. **How is contradiction different from contrapositive?** For "if p then q", contrapositive proves "if not q then not p" directly. Contradiction assumes p and not q and looks for any impossible result.
6. **Does this proof work for √4?** No. From a² = 4b² you get only that a is even. Nothing forces b to be even, so there is no contradiction. And √4 is 2.
7. **Name another famous proof by contradiction.** Euclid's proof that there are infinitely many primes, and the proof that the halting problem cannot be solved.

**About teaching**

8. **How do you keep weaker students with you?** Write "Assume the opposite" in a box at the top, and point to it again at the end. Students often forget what was assumed.

**Common mistake:** forgetting to say "in lowest terms". Without it, both numbers being even is not a contradiction.

Full lesson: [Proof Techniques](/discrete-mathematics/proof-techniques/)

</details>

## 6. Equivalence relations

**In one sentence:** An equivalence relation groups things that count as "the same", and it must be reflexive, symmetric and transitive.

<details class="demo-topic">
<summary>Class, whiteboard and questions<span class="sr-only">: Equivalence relations</span></summary>

### Your class

| Step | Say | Write or draw |
|---|---|---|
| 1. Hook | Is 8 o'clock today the same as 8 o'clock tomorrow? In one sense yes. What sense? | Title. Pause for an answer. |
| 2. Define | A relation connects pairs. Three properties make it an equivalence: reflexive, symmetric and transitive. | R, S, T |
| 3. Meet | "Same birthday" works. I have the same birthday as myself. If I match you, you match me. If you also match Rina, I match Rina. | The three properties with arrows |
| 4. Show | Take integers with the same remainder after dividing by 3. 1, 4 and 7 all leave 1. | The three groups |
| 5. Explain | The groups cover every number, and no number is in two groups. We call this a partition. | no gaps, no overlaps |
| 6. Check | Is "is a friend of" an equivalence relation? | Take answers. Usually not: a friend of my friend may not be my friend. |

### Your whiteboard

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,627px)" class="dg" viewBox="0 0 560 185" role="img" aria-labelledby="dm-classes-t"><title id="dm-classes-t">The integers split into three classes modulo 3.</title><defs><marker id="ah-dm-classes" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-dm-classes-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-dm-classes-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><rect class="dg-cell-a" x="10" y="10" width="180" height="135" rx="0"/><text class="dg-t-a" x="100" y="32" text-anchor="middle">[0]</text><text class="dg-t-strong" x="70" y="68" text-anchor="middle">−3</text><text class="dg-t-strong" x="130" y="68" text-anchor="middle">0</text><text class="dg-t-strong" x="70" y="100" text-anchor="middle">3</text><text class="dg-t-strong" x="130" y="100" text-anchor="middle">6</text><text class="dg-t-muted" x="100" y="128" text-anchor="middle">…</text><text class="dg-t-muted" x="100" y="168" text-anchor="middle">remainder 0</text><rect class="dg-cell-b" x="190" y="10" width="180" height="135" rx="0"/><text class="dg-t-b" x="280" y="32" text-anchor="middle">[1]</text><text class="dg-t-strong" x="250" y="68" text-anchor="middle">−2</text><text class="dg-t-strong" x="310" y="68" text-anchor="middle">1</text><text class="dg-t-strong" x="250" y="100" text-anchor="middle">4</text><text class="dg-t-strong" x="310" y="100" text-anchor="middle">7</text><text class="dg-t-muted" x="280" y="128" text-anchor="middle">…</text><text class="dg-t-muted" x="280" y="168" text-anchor="middle">remainder 1</text><rect class="dg-cell-c" x="370" y="10" width="180" height="135" rx="0"/><text class="dg-t-c" x="460" y="32" text-anchor="middle">[2]</text><text class="dg-t-strong" x="430" y="68" text-anchor="middle">−1</text><text class="dg-t-strong" x="490" y="68" text-anchor="middle">2</text><text class="dg-t-strong" x="430" y="100" text-anchor="middle">5</text><text class="dg-t-strong" x="490" y="100" text-anchor="middle">8</text><text class="dg-t-muted" x="460" y="128" text-anchor="middle">…</text><text class="dg-t-muted" x="460" y="168" text-anchor="middle">remainder 2</text></svg><figcaption>Integers with the same remainder after division by 3. Every integer is in exactly one box.</figcaption></figure>

```text
REFLEXIVE     a ~ a                       everyone with themselves
SYMMETRIC     a ~ b  gives  b ~ a         works both ways
TRANSITIVE    a ~ b and b ~ c  give a ~ c    passes along

same birthday     R ✓   S ✓   T ✓    equivalence
less than (<)     R ✗   S ✗   T ✓    not
friend of         R ?   S ✓   T ✗    not
```

### Follow-up questions

**The basics**

1. **What is a relation?** A set of ordered pairs. A relation from A to B is a subset of A × B.
2. **What is an equivalence class?** The group of all elements related to one element. For remainder 1 modulo 3: {…, −2, 1, 4, 7, …}.
3. **Is ≤ an equivalence relation?** No. It is reflexive and transitive, but not symmetric: 2 ≤ 3 but not 3 ≤ 2.
4. **What is the difference between symmetric and antisymmetric?** Symmetric: if a is related to b, then b is related to a. Antisymmetric: both directions are possible only when a = b.

**Going deeper**

5. **What is a partial order?** A relation that is reflexive, antisymmetric and transitive, such as ≤ or "divides". It is drawn as a Hasse diagram.
6. **How many relations are there on a set of n elements?** 2^(n²), because each of the n² pairs is either in the relation or not.
7. **Where is this used in computing?** The sets in a union–find structure, connected components of a graph, and hash buckets are all groups made by an equivalence relation.

**About teaching**

8. **How would you teach the three properties?** Test real relations such as "same birthday", "taller than" and "sits next to". Students find which property fails.

**Common mistake:** thinking symmetric and antisymmetric are opposites. Equality is both, and a relation can also be neither.

Full lesson: [Relations](/discrete-mathematics/relations/)

</details>

## 7. One-to-one and onto functions

**In one sentence:** A one-to-one function never sends two inputs to the same output, and an onto function reaches every output.

<details class="demo-topic">
<summary>Class, whiteboard and questions<span class="sr-only">: One-to-one and onto functions</span></summary>

### Your class

| Step | Say | Write or draw |
|---|---|---|
| 1. Hook | Every student gets one seat. Can two students have the same seat? Can a seat stay empty? | Students → Seats. Pause for an answer. |
| 2. Define | A function gives every input exactly one output. Now we ask two questions about the outputs. | every input: exactly one arrow |
| 3. One-to-one | No two students share a seat. That is one-to-one, or injective. | No seat has two arrows |
| 4. Onto | No seat is empty. That is onto, or surjective. | Every seat has an arrow |
| 5. Both | If both are true, everyone has a seat and no seat is left. That is a bijection, and we can go backwards. | bijection = both |
| 6. Check | f(x) = x² on all integers. Is it one-to-one? | Take answers. No: 2 and −2 both give 4. |

### Your whiteboard

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,717px)" class="dg" viewBox="0 0 640 235" role="img" aria-labelledby="dm-inj-t"><title id="dm-inj-t">Four arrow diagrams: one-to-one only, onto only, bijection, neither.</title><defs><marker id="ah-dm-inj" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-dm-inj-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-dm-inj-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><ellipse class="dg-cell" cx="32" cy="95" rx="28" ry="85"/><ellipse class="dg-cell" cx="128" cy="95" rx="28" ry="85"/><line class="dg-line-a" x1="46" y1="35" x2="113" y2="35" marker-end="url(#ah-dm-inj-a)"/><line class="dg-line-a" x1="45.8" y1="96.5" x2="113.2" y2="113.3" marker-end="url(#ah-dm-inj-a)"/><line class="dg-line-a" x1="46" y1="155" x2="113" y2="155" marker-end="url(#ah-dm-inj-a)"/><ellipse class="dg-cell" cx="192" cy="95" rx="28" ry="85"/><ellipse class="dg-cell" cx="288" cy="95" rx="28" ry="85"/><line class="dg-line-a" x1="206" y1="35" x2="273" y2="35" marker-end="url(#ah-dm-inj-a)"/><line class="dg-line-a" x1="205.8" y1="76.5" x2="273.2" y2="93.3" marker-end="url(#ah-dm-inj-a)"/><line class="dg-line-a" x1="205.8" y1="113.5" x2="273.2" y2="96.7" marker-end="url(#ah-dm-inj-a)"/><line class="dg-line-a" x1="206" y1="155" x2="273" y2="155" marker-end="url(#ah-dm-inj-a)"/><ellipse class="dg-cell" cx="352" cy="95" rx="28" ry="85"/><ellipse class="dg-cell" cx="448" cy="95" rx="28" ry="85"/><line class="dg-line-a" x1="364.8" y1="38.6" x2="434.4" y2="90.8" marker-end="url(#ah-dm-inj-a)"/><line class="dg-line-a" x1="364.8" y1="91.4" x2="434.4" y2="39.2" marker-end="url(#ah-dm-inj-a)"/><line class="dg-line-a" x1="366" y1="155" x2="433" y2="155" marker-end="url(#ah-dm-inj-a)"/><ellipse class="dg-cell" cx="512" cy="95" rx="28" ry="85"/><ellipse class="dg-cell" cx="608" cy="95" rx="28" ry="85"/><line class="dg-line-a" x1="526" y1="35" x2="593" y2="35" marker-end="url(#ah-dm-inj-a)"/><line class="dg-line-a" x1="524.8" y1="91.4" x2="594.4" y2="39.2" marker-end="url(#ah-dm-inj-a)"/><line class="dg-line-a" x1="524.8" y1="151.4" x2="594.4" y2="99.2" marker-end="url(#ah-dm-inj-a)"/><text class="dg-t-strong" x="22" y="35" text-anchor="middle">a</text><circle class="dg-head" cx="40" cy="35" r="4.5"/><text class="dg-t-strong" x="22" y="95" text-anchor="middle">b</text><circle class="dg-head" cx="40" cy="95" r="4.5"/><text class="dg-t-strong" x="22" y="155" text-anchor="middle">c</text><circle class="dg-head" cx="40" cy="155" r="4.5"/><text class="dg-t-strong" x="138" y="35" text-anchor="middle">1</text><circle class="dg-head" cx="120" cy="35" r="4.5"/><text class="dg-t-strong" x="138" y="75" text-anchor="middle">2</text><circle class="dg-head" cx="120" cy="75" r="4.5"/><text class="dg-t-strong" x="138" y="115" text-anchor="middle">3</text><circle class="dg-head" cx="120" cy="115" r="4.5"/><text class="dg-t-strong" x="138" y="155" text-anchor="middle">4</text><circle class="dg-head" cx="120" cy="155" r="4.5"/><text class="dg-t-strong" x="80" y="200" text-anchor="middle">one-to-one only</text><text class="dg-t-muted" x="80" y="220" text-anchor="middle">2 is never hit</text><text class="dg-t-strong" x="182" y="35" text-anchor="middle">a</text><circle class="dg-head" cx="200" cy="35" r="4.5"/><text class="dg-t-strong" x="182" y="75" text-anchor="middle">b</text><circle class="dg-head" cx="200" cy="75" r="4.5"/><text class="dg-t-strong" x="182" y="115" text-anchor="middle">c</text><circle class="dg-head" cx="200" cy="115" r="4.5"/><text class="dg-t-strong" x="182" y="155" text-anchor="middle">d</text><circle class="dg-head" cx="200" cy="155" r="4.5"/><text class="dg-t-strong" x="298" y="35" text-anchor="middle">1</text><circle class="dg-head" cx="280" cy="35" r="4.5"/><text class="dg-t-strong" x="298" y="95" text-anchor="middle">2</text><circle class="dg-head" cx="280" cy="95" r="4.5"/><text class="dg-t-strong" x="298" y="155" text-anchor="middle">3</text><circle class="dg-head" cx="280" cy="155" r="4.5"/><text class="dg-t-strong" x="240" y="200" text-anchor="middle">onto only</text><text class="dg-t-muted" x="240" y="220" text-anchor="middle">2 is hit twice</text><text class="dg-t-strong" x="342" y="35" text-anchor="middle">a</text><circle class="dg-head" cx="360" cy="35" r="4.5"/><text class="dg-t-strong" x="342" y="95" text-anchor="middle">b</text><circle class="dg-head" cx="360" cy="95" r="4.5"/><text class="dg-t-strong" x="342" y="155" text-anchor="middle">c</text><circle class="dg-head" cx="360" cy="155" r="4.5"/><text class="dg-t-strong" x="458" y="35" text-anchor="middle">1</text><circle class="dg-head" cx="440" cy="35" r="4.5"/><text class="dg-t-strong" x="458" y="95" text-anchor="middle">2</text><circle class="dg-head" cx="440" cy="95" r="4.5"/><text class="dg-t-strong" x="458" y="155" text-anchor="middle">3</text><circle class="dg-head" cx="440" cy="155" r="4.5"/><text class="dg-t-strong" x="400" y="200" text-anchor="middle">bijection</text><text class="dg-t-muted" x="400" y="220" text-anchor="middle">each hit exactly once</text><text class="dg-t-strong" x="502" y="35" text-anchor="middle">a</text><circle class="dg-head" cx="520" cy="35" r="4.5"/><text class="dg-t-strong" x="502" y="95" text-anchor="middle">b</text><circle class="dg-head" cx="520" cy="95" r="4.5"/><text class="dg-t-strong" x="502" y="155" text-anchor="middle">c</text><circle class="dg-head" cx="520" cy="155" r="4.5"/><text class="dg-t-strong" x="618" y="35" text-anchor="middle">1</text><circle class="dg-head" cx="600" cy="35" r="4.5"/><text class="dg-t-strong" x="618" y="95" text-anchor="middle">2</text><circle class="dg-head" cx="600" cy="95" r="4.5"/><text class="dg-t-strong" x="618" y="155" text-anchor="middle">3</text><circle class="dg-head" cx="600" cy="155" r="4.5"/><text class="dg-t-strong" x="560" y="200" text-anchor="middle">neither</text><text class="dg-t-muted" x="560" y="220" text-anchor="middle">1 hit twice, 3 missed</text></svg><figcaption>Look at the right-hand side. One-to-one: no point has two arrows coming in. Onto: no point is left out.</figcaption></figure>

```text
function      every input has exactly ONE arrow
one-to-one    no output has two arrows
onto          no output has zero arrows
bijection     every output has exactly ONE arrow
```

### Follow-up questions

**The basics**

1. **What makes something not a function?** An input with no output, or an input with two outputs.
2. **How do you prove that f is one-to-one?** Assume f(a) = f(b) and show that a = b. For f(x) = 2x + 1: 2a + 1 = 2b + 1 gives a = b.
3. **How do you prove that f is onto?** Take any y and find an x with f(x) = y. For f(x) = 2x + 1 on real numbers, x = (y − 1)/2.
4. **Which functions have an inverse?** Only bijections. Each output must come from exactly one input.

**Going deeper**

5. **Is f(x) = 2x + 1 onto for integers?** No. It gives only odd numbers, so no integer x gives 4. The domain and codomain matter.
6. **How many functions are there from a set of m elements to one of n elements?** nᵐ, because each of the m inputs has n choices.
7. **How is this connected to hashing?** A hash function usually has more possible keys than slots, so it cannot be one-to-one. That is why collisions are unavoidable.

**About teaching**

8. **How would you make it active?** Use chairs at the front. Ask students to sit so that it is one-to-one but not onto, then onto but not one-to-one.

**Common mistake:** answering "one-to-one" or "onto" without looking at the domain. x² is one-to-one on positive numbers, but not on all integers.

Full lesson: [Functions](/discrete-mathematics/functions/)

</details>

## 8. Permutations and combinations

**In one sentence:** In a permutation the order matters; in a combination it does not.

<details class="demo-topic">
<summary>Class, whiteboard and questions<span class="sr-only">: Permutations and combinations</span></summary>

### Your class

| Step | Say | Write or draw |
|---|---|---|
| 1. Hook | I choose 2 of you for president and vice-president. Then I choose 2 of you for a team. Is it the same count? | Title. Pause for an answer. |
| 2. Define | For president and vice-president, order matters. That is a permutation. For a team, it does not. That is a combination. | order matters, order does not matter |
| 3. Show | Take three people: A, B, C. In order, I can write AB, BA, AC, CA, BC, CB. That is 6. | The six pairs |
| 4. Group | As a team, AB and BA are the same. So each team was counted twice, and 6 divided by 2 is 3. | Circle the pairs that match |
| 5. Formula | For r people there are r! orders. So combinations are permutations divided by r!. | nCr = nPr / r! |
| 6. Check | A phone PIN has 4 digits. Does order matter? | Take answers. Yes. 1234 and 4321 are different. |

### Your whiteboard

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,672px)" class="dg" viewBox="0 0 600 170" role="img" aria-labelledby="dm-perm-t"><title id="dm-perm-t">Six ordered pairs from A, B, C collapse to three unordered pairs.</title><defs><marker id="ah-dm-perm" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-dm-perm-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-dm-perm-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line" x1="126" y1="58" x2="153" y2="116" marker-end="url(#ah-dm-perm)"/><line class="dg-line" x1="200" y1="58" x2="173" y2="116" marker-end="url(#ah-dm-perm)"/><line class="dg-line" x1="296" y1="58" x2="323" y2="116" marker-end="url(#ah-dm-perm)"/><line class="dg-line" x1="370" y1="58" x2="343" y2="116" marker-end="url(#ah-dm-perm)"/><line class="dg-line" x1="466" y1="58" x2="493" y2="116" marker-end="url(#ah-dm-perm)"/><line class="dg-line" x1="540" y1="58" x2="513" y2="116" marker-end="url(#ah-dm-perm)"/><rect class="dg-cell-a" x="95" y="20" width="62" height="38" rx="5"/><text class="dg-t-a" x="126" y="39" text-anchor="middle">A B</text><rect class="dg-cell-a" x="169" y="20" width="62" height="38" rx="5"/><text class="dg-t-a" x="200" y="39" text-anchor="middle">B A</text><rect class="dg-cell-c" x="118" y="118" width="90" height="38" rx="5"/><text class="dg-t-c" x="163" y="137" text-anchor="middle">{A, B}</text><rect class="dg-cell-a" x="265" y="20" width="62" height="38" rx="5"/><text class="dg-t-a" x="296" y="39" text-anchor="middle">A C</text><rect class="dg-cell-a" x="339" y="20" width="62" height="38" rx="5"/><text class="dg-t-a" x="370" y="39" text-anchor="middle">C A</text><rect class="dg-cell-c" x="288" y="118" width="90" height="38" rx="5"/><text class="dg-t-c" x="333" y="137" text-anchor="middle">{A, C}</text><rect class="dg-cell-a" x="435" y="20" width="62" height="38" rx="5"/><text class="dg-t-a" x="466" y="39" text-anchor="middle">B C</text><rect class="dg-cell-a" x="509" y="20" width="62" height="38" rx="5"/><text class="dg-t-a" x="540" y="39" text-anchor="middle">C B</text><rect class="dg-cell-c" x="458" y="118" width="90" height="38" rx="5"/><text class="dg-t-c" x="503" y="137" text-anchor="middle">{B, C}</text><text class="dg-t-a" x="80" y="39" text-anchor="end">ordered</text><text class="dg-t-c" x="80" y="137" text-anchor="end">unordered</text></svg><ul class="dg-legend"><li><span class="dg-swatch a"></span>permutations: P(3, 2) = 6</li><li><span class="dg-swatch c"></span>combinations: 6 ÷ 2! = 3</li></ul><figcaption>Choosing 2 letters from A, B, C. Each pair on the right is counted twice on the left.</figcaption></figure>

```text
PERMUTATION (order matters)
    nPr = n! / (n − r)!
    3P2 = 3! / 1! = 6

COMBINATION (order does not matter)
    nCr = n! / (r! (n − r)!)
    3C2 = 3! / (2! × 1!) = 3
```

### Follow-up questions

**The basics**

1. **How do you know which one to use?** Swap two of the chosen items. If the result is different, use a permutation. If it is the same, use a combination.
2. **Why is 0! equal to 1?** There is exactly one way to arrange nothing. It also makes the formulas work, for example nCn = 1.
3. **How many ways can 5 people stand in a line?** 5! = 120.
4. **What are the sum rule and the product rule?** If you choose one option **or** another, add. If you choose one **and then** another, multiply.

**Going deeper**

5. **Why is nCr equal to nC(n − r)?** Choosing r people to take is the same as choosing the n − r people to leave behind.
6. **How many 4-digit PINs are there?** 10⁴ = 10,000, because digits may repeat. Without repeats it is 10 × 9 × 8 × 7 = 5040.
7. **How many ways can you arrange the letters of BOOK?** 4! / 2! = 12, because the two O's are identical.

**About teaching**

8. **How would you begin with weaker students?** List every case for three people by hand. They see why we divide, and the formula is then not something to memorise.

**Common mistake:** using a permutation for a committee or a team. If nobody has a special role, the order does not matter.

Full lesson: [Counting](/discrete-mathematics/counting/)

</details>

## 9. The pigeonhole principle

**In one sentence:** If you put more items than boxes into the boxes, at least one box must hold two or more items.

<details class="demo-topic">
<summary>Class, whiteboard and questions<span class="sr-only">: The pigeonhole principle</span></summary>

### Your class

| Step | Say | Write or draw |
|---|---|---|
| 1. Hook | I have 13 people in this room. I am sure that two were born in the same month. How can I be sure without asking? | 13 people. Pause for an answer. |
| 2. Define | There are only 12 months. 12 people could all be different, but the 13th must repeat. | items > boxes → some box has 2 |
| 3. Show | Four pigeons, three holes. However you place them, one hole gets two. | Three boxes and four dots |
| 4. Extend | With 25 people and 12 months, some month has at least 3. Divide and round up. | ⌈25 / 12⌉ = 3 |
| 5. Explain | The skill is to decide what the items are and what the boxes are. | items = ?   boxes = ? |
| 6. Check | A drawer has black and white socks. How many do I take in the dark to be sure of a matching pair? | Take answers. 3, because there are 2 colours. |

### Your whiteboard

<figure class="diagram"><svg style="--dg-min:440px;max-width:min(100%,493px)" class="dg" viewBox="0 0 440 130" role="img" aria-labelledby="demo-pigeon-t"><title id="demo-pigeon-t">Four dots in three boxes: one box has two.</title><defs><marker id="ah-demo-pigeon" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-demo-pigeon-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-demo-pigeon-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><rect class="dg-cell" x="40" y="20" width="100" height="70" rx="5"/><circle class="dg-head-a" cx="90" cy="55" r="9"/><text class="dg-t-muted" x="90" y="110" text-anchor="middle">box 1</text><rect class="dg-cell-b" x="170" y="20" width="100" height="70" rx="5"/><circle class="dg-head-b" cx="203" cy="55" r="9"/><circle class="dg-head-b" cx="237" cy="55" r="9"/><text class="dg-t-muted" x="220" y="110" text-anchor="middle">box 2</text><rect class="dg-cell" x="300" y="20" width="100" height="70" rx="5"/><circle class="dg-head-a" cx="350" cy="55" r="9"/><text class="dg-t-muted" x="350" y="110" text-anchor="middle">box 3</text></svg><figcaption>4 items, 3 boxes. However you place them, one box gets at least 2.</figcaption></figure>

```text
n items, k boxes

If n > k, some box has at least 2 items.
In general, some box has at least ⌈n / k⌉ items.

13 people, 12 months     → 2 share a month
25 people, 12 months     → ⌈25/12⌉ = 3 share a month
 3 socks,   2 colours    → a matching pair
```

### Follow-up questions

**The basics**

1. **How do you prove it?** By contradiction. If every box had at most 1 item, there would be at most k items. But there are more than k.
2. **Does it tell you which box has two items?** No. It only says that such a box exists.
3. **How many people are needed so that two surely share a birthday?** 367, because there are 366 possible dates with 29 February.
4. **What is the general form?** With n items in k boxes, some box has at least ⌈n/k⌉ items.

**Going deeper**

5. **How is this used in hashing?** If there are more keys than slots, a collision is certain.
6. **Why can no lossless compression make every file smaller?** There are fewer short files than long ones. Two files would have to share one short version, and you could not tell them apart.
7. **Is this the same as the birthday paradox?** No. Pigeonhole is about certainty, with 367 people. The birthday paradox is about chance: with 23 people it is already more than 50%.

**About teaching**

8. **How would you introduce it?** Use birth months in the real classroom. Count hands month by month until two go up together.

**Common mistake:** mixing up the items and the boxes. Say them aloud before you calculate.

Full lesson: [Counting](/discrete-mathematics/counting/)

</details>

## 10. GCD and Euclid's algorithm

**In one sentence:** Euclid's algorithm finds the greatest common divisor of two numbers by replacing the larger one with the remainder until it reaches 0.

<details class="demo-topic">
<summary>Class, whiteboard and questions<span class="sr-only">: GCD and Euclid&#x27;s algorithm</span></summary>

### Your class

| Step | Say | Write or draw |
|---|---|---|
| 1. Hook | You have a floor of 48 by 18 feet. What is the biggest square tile that fits exactly, with no cutting? | 48 × 18. Pause for an answer. |
| 2. Define | It is the greatest number that divides both. That is the GCD. | gcd(48, 18) = ? |
| 3. Idea | Divide 48 by 18: the remainder is 12. Any number that divides 48 and 18 also divides 12. | gcd(48, 18) = gcd(18, 12) |
| 4. Trace | Do it again. 18 and 12 leave 6. 12 and 6 leave 0. Stop. The answer is 6. | The steps, line by line |
| 5. Code | In code, it is only a loop: replace the pair until b is 0. | The code |
| 6. Check | What is gcd(7, 0)? | Take answers. 7, because every number divides 0. |

### Your whiteboard

```text
gcd(48, 18)

48 = 2 × 18 + 12      →  gcd(18, 12)
18 = 1 × 12 +  6      →  gcd(12,  6)
12 = 2 ×  6 +  0      →  stop

answer: 6             the last non-zero remainder
```

```c
int gcd(int a, int b) {
    while (b != 0) {
        int r = a % b;     // remainder
        a = b;             // shift the pair along
        b = r;
    }
    return a;
}
```

### Follow-up questions

**The basics**

1. **Why does the method work?** If d divides a and b, it also divides a − q·b, which is the remainder. So the pairs (a, b) and (b, r) have the same common divisors.
2. **What does co-prime mean?** The GCD is 1. For example, 8 and 15 are co-prime even though neither is prime.
3. **How do you find the LCM from the GCD?** lcm(a, b) = a × b / gcd(a, b). For 48 and 18: 864 / 6 = 144.
4. **Does the order of a and b matter?** No. If a is smaller, the first step simply swaps them.

**Going deeper**

5. **What is the time complexity?** O(log(min(a, b))) divisions. Every two steps, the larger number is reduced to less than half.
6. **Which inputs are the slowest?** Two Fibonacci numbers in a row, such as 55 and 34. Each step then removes as little as possible.
7. **Where is it used?** To simplify fractions, and in RSA, where the extended version finds the modular inverse for the private key.

**About teaching**

8. **How would you make it visual?** Draw the 48 by 18 rectangle and cut out the largest squares. The last square size is the answer.

**Common mistake:** giving the last quotient as the answer. The answer is the last non-zero remainder.

Full lesson: [Number Theory](/discrete-mathematics/number-theory/)

</details>

## 11. The handshake lemma

**In one sentence:** In any graph, the degrees of all vertices add up to twice the number of edges.

<details class="demo-topic">
<summary>Class, whiteboard and questions<span class="sr-only">: The handshake lemma</span></summary>

### Your class

| Step | Say | Write or draw |
|---|---|---|
| 1. Hook | At a party, everyone counts how many hands they shook. I add all the numbers. Can the total be odd? | Title. Pause for an answer. |
| 2. Define | A graph has vertices and edges. The degree of a vertex is the number of edges that touch it. | vertex = person, edge = handshake |
| 3. Show | Here are four people and four handshakes. Let's count each degree. | The graph, with a degree beside each vertex |
| 4. Add | 3 plus 2 plus 2 plus 1 is 8, and there are 4 edges. 8 is 2 times 4. | sum of degrees = 2 × edges |
| 5. Explain | Each handshake uses two hands, so each edge is counted twice, once at each end. | Mark both ends of one edge |
| 6. Check | Can a graph have exactly three vertices of odd degree? | Take answers. No, the total would be odd. |

### Your whiteboard

<figure class="diagram"><svg style="--dg-min:400px;max-width:min(100%,448px)" class="dg" viewBox="0 0 400 200" role="img" aria-labelledby="demo-hand-t"><title id="demo-hand-t">Graph with edges AB, AC, AD and BC. Degrees 3, 2, 2, 1.</title><defs><marker id="ah-demo-hand" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-demo-hand-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-demo-hand-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line" x1="181.5" y1="82.3" x2="98.5" y2="47.7"/><line class="dg-line" x1="182.1" y1="98.9" x2="97.9" y2="141.1"/><line class="dg-line" x1="220" y1="90" x2="300" y2="90"/><line class="dg-line" x1="80" y1="60" x2="80" y2="130"/><circle class="dg-cell-b" cx="200" cy="90" r="20"/><text class="dg-t-b" x="200" y="90" text-anchor="middle">A</text><circle class="dg-cell" cx="80" cy="40" r="20"/><text x="80" y="40" text-anchor="middle">B</text><circle class="dg-cell" cx="80" cy="150" r="20"/><text x="80" y="150" text-anchor="middle">C</text><circle class="dg-cell-b" cx="320" cy="90" r="20"/><text class="dg-t-b" x="320" y="90" text-anchor="middle">D</text><text class="dg-t-strong" x="200" y="128" text-anchor="middle">3</text><text class="dg-t-strong" x="30" y="40" text-anchor="middle">2</text><text class="dg-t-strong" x="30" y="150" text-anchor="middle">2</text><text class="dg-t-strong" x="365" y="90" text-anchor="middle">1</text></svg><figcaption>The number beside each vertex is its degree. Amber vertices have an odd degree.</figcaption></figure>

```text
deg(A) = 3
deg(B) = 2
deg(C) = 2
deg(D) = 1
         ──
sum    =  8  =  2 × 4 edges

So the number of odd-degree vertices is always EVEN.
Here: A and D → two of them  ✓
```

### Follow-up questions

**The basics**

1. **What is the degree of a vertex?** The number of edges that touch it. A loop counts twice.
2. **How many edges does a complete graph with n vertices have?** n(n − 1)/2, because each of the n vertices joins n − 1 others, and each edge is counted twice.
3. **Why must the number of odd vertices be even?** The total of all degrees is even. The even degrees add up to an even number, so the odd ones must too, and that needs an even count.
4. **How does this change for directed graphs?** The sum of in-degrees equals the sum of out-degrees, and both equal the number of edges.

**Going deeper**

5. **Can 7 computers each be connected to exactly 3 others?** No. 7 × 3 = 21 is odd, so it is impossible.
6. **Can a simple graph have degrees 4, 3, 2, 1 on four vertices?** No. With four vertices, the highest possible degree is 3.
7. **How many edges does a tree with n vertices have?** n − 1, so its degrees add up to 2(n − 1).

**About teaching**

8. **How would you start the class?** Ask four students to shake some hands and count. The total is always even, and then you ask why.

**Common mistake:** forgetting to count both ends of each edge.

Full lesson: [Graph Theory](/discrete-mathematics/graph-theory/)

</details>

## 12. Euler and Hamilton paths

**In one sentence:** An Euler path uses every edge exactly once, and a Hamilton path visits every vertex exactly once.

<details class="demo-topic">
<summary>Class, whiteboard and questions<span class="sr-only">: Euler and Hamilton paths</span></summary>

### Your class

| Step | Say | Write or draw |
|---|---|---|
| 1. Hook | Can you draw this house without lifting the pen or drawing a line twice? | The house shape. Let the class try. |
| 2. Define | That is an Euler path: every edge exactly once. | Euler = every Edge |
| 3. Rule | Count the lines at each corner. If zero or two corners are odd, it is possible. | The degrees beside each corner |
| 4. Show | The house has two odd corners, both at the bottom. So start at one of them and end at the other. | Draw it, starting at the bottom |
| 5. Compare | A Hamilton path is different. It visits every corner once, and it does not need every edge. | Hamilton = every vertex |
| 6. Check | A postman must walk every street. A salesperson must visit every city. Which is which? | Take answers. Postman is Euler, salesperson is Hamilton. |

### Your whiteboard

<figure class="diagram"><svg style="--dg-min:400px;max-width:min(100%,448px)" class="dg" viewBox="0 0 400 250" role="img" aria-labelledby="demo-euler-t"><title id="demo-euler-t">The house drawing with degrees: roof 2, middle corners 4, bottom corners 3.</title><defs><marker id="ah-demo-euler" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-demo-euler-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-demo-euler-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line" x1="186.2" y1="46.5" x2="123.8" y2="98.5"/><line class="dg-line" x1="213.8" y1="46.5" x2="276.2" y2="98.5"/><line class="dg-line" x1="128" y1="110" x2="272" y2="110"/><line class="dg-line" x1="110" y1="128" x2="110" y2="197"/><line class="dg-line" x1="290" y1="128" x2="290" y2="197"/><line class="dg-line" x1="128" y1="215" x2="272" y2="215"/><line class="dg-line" x1="125.5" y1="119.1" x2="274.5" y2="205.9"/><line class="dg-line" x1="274.5" y1="119.1" x2="125.5" y2="205.9"/><circle class="dg-cell" cx="200" cy="35" r="18"/><text x="200" y="35" text-anchor="middle">2</text><circle class="dg-cell" cx="110" cy="110" r="18"/><text x="110" y="110" text-anchor="middle">4</text><circle class="dg-cell" cx="290" cy="110" r="18"/><text x="290" y="110" text-anchor="middle">4</text><circle class="dg-cell-b" cx="110" cy="215" r="18"/><text class="dg-t-b" x="110" y="215" text-anchor="middle">3</text><circle class="dg-cell-b" cx="290" cy="215" r="18"/><text class="dg-t-b" x="290" y="215" text-anchor="middle">3</text><text class="dg-t-b" x="60" y="215" text-anchor="middle">start</text><text class="dg-t-b" x="338" y="215" text-anchor="middle">end</text></svg><figcaption>The number in each corner is how many lines meet there. Start at one odd corner and finish at the other.</figcaption></figure>

```text
EULER: use every EDGE exactly once (connected graph)

    0 odd vertices       Euler circuit (ends where it began)
    2 odd vertices       Euler path (start at one, end at other)
    more than 2          impossible

HAMILTON: visit every VERTEX exactly once

    no simple test is known
```

### Follow-up questions

**The basics**

1. **What is the difference between a path and a circuit here?** A circuit ends where it started. A path may end somewhere else.
2. **Why must the degrees be even for an Euler circuit?** Each time you enter a vertex you must also leave it. So the edges are used in pairs.
3. **What was the Königsberg bridge problem?** Can you cross all seven bridges once each? Euler showed it is impossible, because all four land areas have an odd degree.
4. **Does the complete graph K₅ have an Euler circuit?** Yes. Every vertex has degree 4, which is even.

**Going deeper**

5. **Why is Hamilton so much harder?** Euler needs only a count of degrees. For Hamilton no fast test is known: it is an NP-complete problem.
6. **Is there any helpful rule for Hamilton circuits?** Dirac's theorem: in a simple graph with n ≥ 3 vertices, if every degree is at least n/2, a Hamilton circuit exists.
7. **How is the travelling salesman problem related?** It asks for the cheapest Hamilton circuit in a weighted graph.

**About teaching**

8. **How do you keep the whole class busy?** Let everyone try the house on paper. Some fail and some succeed, and then you explain why the starting corner matters.

**Common mistake:** mixing up the two. Remember: **E**uler is for **E**dges.

Full lesson: [Graph Theory](/discrete-mathematics/graph-theory/)

</details>
