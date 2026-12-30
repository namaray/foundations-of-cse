---
title: Functional Dependencies
description: Functional dependencies, Armstrong's axioms, attribute closure, finding candidate keys, closure of a set of FDs, and minimal (canonical) covers.
sidebar:
  label: "5. Functional dependencies"
  order: 5
lesson:
  module: Normalization
  prerequisites:
    - label: Relational model
      link: /database-systems/relational-model/
  outcomes:
    - Compute the closure of a set of attributes
    - Find all candidate keys of a relation from its functional dependencies
    - Find a minimal cover of a set of dependencies
  keyIdea: >-
    A functional dependency $X \to Y$ says that equal $X$ values always come with equal $Y$ values. Armstrong's axioms derive every FD that follows from a given set, and the **attribute closure** $X^+$ is the workhorse: $X$ is a superkey exactly when $X^+$ contains every attribute.
---

## 1. What a functional dependency is

$X \to Y$ (read "$X$ determines $Y$") means: any two rows that agree on $X$ must agree on $Y$.

In Student(sid, name, dept, dept_head):

- $\text{sid} \to \text{name}, \text{dept}$: a student ID identifies one name and department.
- $\text{dept} \to \text{dept\_head}$: each department has one head.
- $\text{name} \to \text{sid}$ does **not** hold: two students can share a name.

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,694px)" class="dg" viewBox="0 0 620 190" role="img" aria-labelledby="db-fd-t"><title id="db-fd-t">Rows that agree on dept agree on dept_head, but rows that agree on name differ in sid.</title><defs><marker id="ah-db-fd" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-db-fd-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-db-fd-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><text class="dg-t-c" x="15" y="32" style="font-size:14px">dept → dept_head holds</text><rect class="dg-cell-head" x="15" y="45" width="48" height="28" rx="0"/><text class="dg-t-strong" x="39" y="59" text-anchor="middle" style="font-size:13px">sid</text><rect class="dg-cell-head" x="63" y="45" width="62" height="28" rx="0"/><text class="dg-t-strong" x="94" y="59" text-anchor="middle" style="font-size:13px">name</text><rect class="dg-cell-head" x="125" y="45" width="55" height="28" rx="0"/><text class="dg-t-strong" x="152.5" y="59" text-anchor="middle" style="font-size:13px">dept</text><rect class="dg-cell-head" x="180" y="45" width="88" height="28" rx="0"/><text class="dg-t-strong" x="224" y="59" text-anchor="middle" style="font-size:13px">dept_head</text><rect class="dg-cell" x="15" y="73" width="48" height="28" rx="0"/><text x="39" y="87" text-anchor="middle" style="font-size:13px">101</text><rect class="dg-cell" x="63" y="73" width="62" height="28" rx="0"/><text x="94" y="87" text-anchor="middle" style="font-size:13px">Rina</text><rect class="dg-cell" x="15" y="101" width="48" height="28" rx="0"/><text x="39" y="115" text-anchor="middle" style="font-size:13px">102</text><rect class="dg-cell" x="63" y="101" width="62" height="28" rx="0"/><text x="94" y="115" text-anchor="middle" style="font-size:13px">Tanvir</text><rect class="dg-cell" x="15" y="129" width="48" height="28" rx="0"/><text x="39" y="143" text-anchor="middle" style="font-size:13px">103</text><rect class="dg-cell" x="63" y="129" width="62" height="28" rx="0"/><text x="94" y="143" text-anchor="middle" style="font-size:13px">Rina</text><rect class="dg-cell" x="125" y="129" width="55" height="28" rx="0"/><text x="152.5" y="143" text-anchor="middle" style="font-size:13px">EEE</text><rect class="dg-cell" x="180" y="129" width="88" height="28" rx="0"/><text x="224" y="143" text-anchor="middle" style="font-size:13px">Sultana</text><rect class="dg-cell-c" x="125" y="73" width="55" height="28" rx="0"/><text class="dg-t-c" x="152.5" y="87" text-anchor="middle" style="font-size:13px">CSE</text><rect class="dg-cell-c" x="180" y="73" width="88" height="28" rx="0"/><text class="dg-t-c" x="224" y="87" text-anchor="middle" style="font-size:13px">Karim</text><rect class="dg-cell-c" x="125" y="101" width="55" height="28" rx="0"/><text class="dg-t-c" x="152.5" y="115" text-anchor="middle" style="font-size:13px">CSE</text><rect class="dg-cell-c" x="180" y="101" width="88" height="28" rx="0"/><text class="dg-t-c" x="224" y="115" text-anchor="middle" style="font-size:13px">Karim</text><text class="dg-t-b" x="345" y="32" style="font-size:14px">name → sid fails</text><rect class="dg-cell-head" x="345" y="45" width="48" height="28" rx="0"/><text class="dg-t-strong" x="369" y="59" text-anchor="middle" style="font-size:13px">sid</text><rect class="dg-cell-head" x="393" y="45" width="62" height="28" rx="0"/><text class="dg-t-strong" x="424" y="59" text-anchor="middle" style="font-size:13px">name</text><rect class="dg-cell-head" x="455" y="45" width="55" height="28" rx="0"/><text class="dg-t-strong" x="482.5" y="59" text-anchor="middle" style="font-size:13px">dept</text><rect class="dg-cell-head" x="510" y="45" width="88" height="28" rx="0"/><text class="dg-t-strong" x="554" y="59" text-anchor="middle" style="font-size:13px">dept_head</text><rect class="dg-cell" x="455" y="73" width="55" height="28" rx="0"/><text x="482.5" y="87" text-anchor="middle" style="font-size:13px">CSE</text><rect class="dg-cell" x="510" y="73" width="88" height="28" rx="0"/><text x="554" y="87" text-anchor="middle" style="font-size:13px">Karim</text><rect class="dg-cell" x="345" y="101" width="48" height="28" rx="0"/><text x="369" y="115" text-anchor="middle" style="font-size:13px">102</text><rect class="dg-cell" x="393" y="101" width="62" height="28" rx="0"/><text x="424" y="115" text-anchor="middle" style="font-size:13px">Tanvir</text><rect class="dg-cell" x="455" y="101" width="55" height="28" rx="0"/><text x="482.5" y="115" text-anchor="middle" style="font-size:13px">CSE</text><rect class="dg-cell" x="510" y="101" width="88" height="28" rx="0"/><text x="554" y="115" text-anchor="middle" style="font-size:13px">Karim</text><rect class="dg-cell" x="455" y="129" width="55" height="28" rx="0"/><text x="482.5" y="143" text-anchor="middle" style="font-size:13px">EEE</text><rect class="dg-cell" x="510" y="129" width="88" height="28" rx="0"/><text x="554" y="143" text-anchor="middle" style="font-size:13px">Sultana</text><rect class="dg-cell-b" x="345" y="73" width="48" height="28" rx="0"/><text class="dg-t-b" x="369" y="87" text-anchor="middle" style="font-size:13px">101</text><rect class="dg-cell-b" x="393" y="73" width="62" height="28" rx="0"/><text class="dg-t-b" x="424" y="87" text-anchor="middle" style="font-size:13px">Rina</text><rect class="dg-cell-b" x="345" y="129" width="48" height="28" rx="0"/><text class="dg-t-b" x="369" y="143" text-anchor="middle" style="font-size:13px">103</text><rect class="dg-cell-b" x="393" y="129" width="62" height="28" rx="0"/><text class="dg-t-b" x="424" y="143" text-anchor="middle" style="font-size:13px">Rina</text><text class="dg-t-muted" x="141" y="178" text-anchor="middle">same dept, same head</text><text class="dg-t-muted" x="471" y="178" text-anchor="middle">same name, different sid</text></svg><figcaption>To test X → Y, look for two rows that agree on X. If they ever disagree on Y, the dependency fails.</figcaption></figure>

FDs come from the **meaning** of the data, not from one particular instance. A table can show that an FD does *not* hold (two rows agree on $X$ but differ on $Y$), but no table can prove an FD holds in general.

A dependency is **trivial** if $Y \subseteq X$, such as $\{\text{sid}, \text{name}\} \to \text{name}$.

## 2. Armstrong's axioms

| Rule | Statement |
|---|---|
| **Reflexivity** | If $Y \subseteq X$, then $X \to Y$ |
| **Augmentation** | If $X \to Y$, then $XZ \to YZ$ |
| **Transitivity** | If $X \to Y$ and $Y \to Z$, then $X \to Z$ |

These are **sound** (they only derive true FDs) and **complete** (they derive every FD that follows). Useful derived rules:

- **Union:** $X \to Y$ and $X \to Z$ give $X \to YZ$.
- **Decomposition:** $X \to YZ$ gives $X \to Y$ and $X \to Z$.
- **Pseudo-transitivity:** $X \to Y$ and $WY \to Z$ give $WX \to Z$.

The set of all FDs implied by $F$ is its **closure** $F^+$.

## 3. Attribute closure

The **closure** $X^+$ is the set of all attributes determined by $X$.

**Algorithm:**

1. Start with $X^+ = X$.
2. For each FD $A \to B$ in $F$: if $A \subseteq X^+$, add $B$ to $X^+$.
3. Repeat until nothing changes.

**Worked example.** $R(A, B, C, D, E)$ with $F = \{A \to B,\; B \to C,\; CD \to E\}$.

- $\{A\}^+$: start $\{A\}$; $A \to B$ adds $B$; $B \to C$ adds $C$. $CD \to E$ needs $D$, which we lack. Result $\{A, B, C\}$.
- $\{A, D\}^+$: start $\{A, D\}$; add $B$, then $C$; now $CD \subseteq$, so add $E$. Result $\{A, B, C, D, E\}$: **all attributes**.

So $AD$ is a superkey.

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,694px)" class="dg" viewBox="0 0 620 145" role="img" aria-labelledby="db-closure-t"><title id="db-closure-t">Closure of AD grows from AD to ABD to ABCD to ABCDE.</title><defs><marker id="ah-db-closure" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-db-closure-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-db-closure-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line" x1="61" y1="62" x2="169" y2="62" marker-end="url(#ah-db-closure)"/><line class="dg-line" x1="244" y1="62" x2="329" y2="62" marker-end="url(#ah-db-closure)"/><line class="dg-line" x1="427" y1="62" x2="489" y2="62" marker-end="url(#ah-db-closure)"/><rect class="dg-cell-a" x="12" y="45" width="23" height="34" rx="2"/><text class="dg-t-a" x="23.5" y="62" text-anchor="middle" style="font-size:14px">A</text><rect class="dg-cell-a" x="35" y="45" width="23" height="34" rx="2"/><text class="dg-t-a" x="46.5" y="62" text-anchor="middle" style="font-size:14px">D</text><rect class="dg-cell-a" x="172" y="45" width="23" height="34" rx="2"/><text class="dg-t-a" x="183.5" y="62" text-anchor="middle" style="font-size:14px">A</text><rect class="dg-cell-c" x="195" y="45" width="23" height="34" rx="2"/><text class="dg-t-c" x="206.5" y="62" text-anchor="middle" style="font-size:14px">B</text><rect class="dg-cell-a" x="218" y="45" width="23" height="34" rx="2"/><text class="dg-t-a" x="229.5" y="62" text-anchor="middle" style="font-size:14px">D</text><text class="dg-t-strong" x="148" y="27" text-anchor="middle" style="font-size:13px">A → B</text><rect class="dg-cell-a" x="332" y="45" width="23" height="34" rx="2"/><text class="dg-t-a" x="343.5" y="62" text-anchor="middle" style="font-size:14px">A</text><rect class="dg-cell-a" x="355" y="45" width="23" height="34" rx="2"/><text class="dg-t-a" x="366.5" y="62" text-anchor="middle" style="font-size:14px">B</text><rect class="dg-cell-c" x="378" y="45" width="23" height="34" rx="2"/><text class="dg-t-c" x="389.5" y="62" text-anchor="middle" style="font-size:14px">C</text><rect class="dg-cell-a" x="401" y="45" width="23" height="34" rx="2"/><text class="dg-t-a" x="412.5" y="62" text-anchor="middle" style="font-size:14px">D</text><text class="dg-t-strong" x="316" y="27" text-anchor="middle" style="font-size:13px">B → C</text><rect class="dg-cell-a" x="492" y="45" width="23" height="34" rx="2"/><text class="dg-t-a" x="503.5" y="62" text-anchor="middle" style="font-size:14px">A</text><rect class="dg-cell-a" x="515" y="45" width="23" height="34" rx="2"/><text class="dg-t-a" x="526.5" y="62" text-anchor="middle" style="font-size:14px">B</text><rect class="dg-cell-a" x="538" y="45" width="23" height="34" rx="2"/><text class="dg-t-a" x="549.5" y="62" text-anchor="middle" style="font-size:14px">C</text><rect class="dg-cell-a" x="561" y="45" width="23" height="34" rx="2"/><text class="dg-t-a" x="572.5" y="62" text-anchor="middle" style="font-size:14px">D</text><rect class="dg-cell-c" x="584" y="45" width="23" height="34" rx="2"/><text class="dg-t-c" x="595.5" y="62" text-anchor="middle" style="font-size:14px">E</text><text class="dg-t-strong" x="476" y="27" text-anchor="middle" style="font-size:13px">CD → E</text><text class="dg-t-muted" x="12" y="27">start</text><text class="dg-t-muted" x="310" y="118" text-anchor="middle">All five attributes are reached, so AD is a superkey.</text></svg><ul class="dg-legend"><li><span class="dg-swatch a"></span>already in the closure</li><li><span class="dg-swatch c"></span>just added</li></ul><figcaption>Computing {A, D}⁺ one dependency at a time. Each step uses an FD whose whole left side is already in the set.</figcaption></figure>

**Uses of attribute closure:**

- **Is $X$ a superkey?** Check whether $X^+$ contains all attributes.
- **Does $X \to Y$ follow from $F$?** Check whether $Y \subseteq X^+$.

## 4. Finding candidate keys

1. Attributes that appear on **no right-hand side** must be in **every** key.
2. Attributes that appear **only on right-hand sides** are in **no** key.
3. Start from the must-have attributes; if their closure is everything, that is the only key. Otherwise add other attributes one at a time and check minimality.

**Example 1.** In the relation above, $A$ and $D$ never appear on a right-hand side, so every key contains $AD$. Since $\{A, D\}^+$ is everything, **$AD$ is the only candidate key**.

**Example 2.** $R(A, B, C, D)$ with $F = \{AB \to C,\; C \to D,\; D \to A\}$.

- $B$ appears on no right-hand side, so it is in every key. $\{B\}^+ = \{B\}$: not enough.
- Try $AB$: $\{A, B\}^+ = \{A, B, C, D\}$ ✓.
- Try $BC$: $\{B, C\}^+ = \{B, C, D, A\}$ ✓.
- Try $BD$: $\{B, D\}^+ = \{B, D, A, C\}$ ✓.

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,627px)" class="dg" viewBox="0 0 560 195" role="img" aria-labelledby="db-cycle-t"><title id="db-cycle-t">With B present, A gives C, C gives D and D gives A.</title><defs><marker id="ah-db-cycle" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-db-cycle-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-db-cycle-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line-a" x1="199" y1="40" x2="359" y2="40" marker-end="url(#ah-db-cycle-a)"/><line class="dg-line-a" x1="367.2" y1="54.1" x2="294.1" y2="134.5" marker-end="url(#ah-db-cycle-a)"/><line class="dg-line-a" x1="267.2" y1="135.9" x2="194.1" y2="55.5" marker-end="url(#ah-db-cycle-a)"/><line class="dg-line-b" x1="280" y1="71" x2="280" y2="45" marker-end="url(#ah-db-cycle-b)"/><circle class="dg-cell-a" cx="180" cy="40" r="19"/><text class="dg-t-a" x="180" y="40" text-anchor="middle">A</text><circle class="dg-cell-a" cx="380" cy="40" r="19"/><text class="dg-t-a" x="380" y="40" text-anchor="middle">C</text><circle class="dg-cell-a" cx="280" cy="150" r="19"/><text class="dg-t-a" x="280" y="150" text-anchor="middle">D</text><circle class="dg-cell-b" cx="280" cy="88" r="17"/><text class="dg-t-b" x="280" y="88" text-anchor="middle">B</text><text class="dg-t-strong" x="280" y="20" text-anchor="middle">AB → C</text><text class="dg-t-strong" x="350" y="103">C → D</text><text class="dg-t-strong" x="208" y="103" text-anchor="end">D → A</text></svg><figcaption>A, C and D form a loop, so having any one of them together with B gives the rest. B has no arrow coming in, so every key must contain it: AB, BC and BD.</figcaption></figure>

Each is minimal (neither attribute alone works), so the candidate keys are **$AB$, $BC$ and $BD$**. Prime attributes: $A, B, C, D$, which is all of them.

## 5. Minimal (canonical) cover

A **minimal cover** $F_c$ is a simplified set of FDs equivalent to $F$:

1. Every right-hand side is a **single attribute** (split $X \to YZ$).
2. No left-hand side has an **extraneous** attribute: an attribute you can remove without changing $F^+$.
3. No FD is **redundant** (derivable from the others).

**Worked example.** $F = \{A \to BC,\; B \to C,\; A \to B,\; AB \to C\}$.

1. Split: $A \to B$, $A \to C$, $B \to C$, $A \to B$ (duplicate, drop), $AB \to C$.
2. In $AB \to C$, $A$ is extraneous, because $B \to C$ already holds. It becomes $B \to C$, a duplicate; drop it.
3. $A \to C$ is redundant: $A \to B$ and $B \to C$ give it by transitivity. Drop it.

$$
F_c = \{A \to B,\; B \to C\}
$$

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,627px)" class="dg" viewBox="0 0 560 135" role="img" aria-labelledby="db-cover-t"><title id="db-cover-t">A to C is redundant because A to B and B to C already give it.</title><defs><marker id="ah-db-cover" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-db-cover-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-db-cover-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line-a" x1="58" y1="60" x2="105" y2="60" marker-end="url(#ah-db-cover-a)"/><line class="dg-line-a" x1="143" y1="60" x2="190" y2="60" marker-end="url(#ah-db-cover-a)"/><path class="dg-line-b" d="M53.8,48.5 Q124,-10 194.5,47.4" marker-end="url(#ah-db-cover-b)" stroke-dasharray="5 4"/><line class="dg-line-a" x1="358" y1="60" x2="405" y2="60" marker-end="url(#ah-db-cover-a)"/><line class="dg-line-a" x1="443" y1="60" x2="490" y2="60" marker-end="url(#ah-db-cover-a)"/><line class="dg-line" x1="245" y1="60" x2="300" y2="60" marker-end="url(#ah-db-cover)"/><circle class="dg-cell-a" cx="40" cy="60" r="18"/><text class="dg-t-a" x="40" y="60" text-anchor="middle">A</text><circle class="dg-cell-a" cx="125" cy="60" r="18"/><text class="dg-t-a" x="125" y="60" text-anchor="middle">B</text><circle class="dg-cell-a" cx="210" cy="60" r="18"/><text class="dg-t-a" x="210" y="60" text-anchor="middle">C</text><circle class="dg-cell-a" cx="340" cy="60" r="18"/><text class="dg-t-a" x="340" y="60" text-anchor="middle">A</text><circle class="dg-cell-a" cx="425" cy="60" r="18"/><text class="dg-t-a" x="425" y="60" text-anchor="middle">B</text><circle class="dg-cell-a" cx="510" cy="60" r="18"/><text class="dg-t-a" x="510" y="60" text-anchor="middle">C</text><text class="dg-t-b" x="125" y="115" text-anchor="middle">A → C is implied</text><text class="dg-t-strong" x="425" y="115" text-anchor="middle">minimal cover</text></svg><figcaption>Step 3 as a picture: the dashed arrow can be removed because the path A → B → C already gives the same information.</figcaption></figure>

Minimal covers are the starting point for the 3NF synthesis algorithm in [Normalization](/database-systems/normalization/).

## Summary

- $X \to Y$: rows equal on $X$ are equal on $Y$; FDs come from the meaning of the data.
- Armstrong's axioms (reflexivity, augmentation, transitivity) are sound and complete.
- $X^+$ is computed by repeatedly applying FDs whose left side is already included; $X$ is a superkey iff $X^+$ is every attribute.
- Attributes on no right-hand side belong to every candidate key.
- A minimal cover has single-attribute right sides, no extraneous attributes and no redundant FDs.

## Check yourself

<details>
<summary>R(A, B, C) with F = {A → B, B → C}. What is the candidate key?</summary>

$A$ is on no right-hand side, and $\{A\}^+ = \{A, B, C\}$, so $A$ is the only candidate key.
</details>

<details>
<summary>Does A → C follow from {A → B, B → C}? Show it with closure.</summary>

Yes. $\{A\}^+ = \{A, B, C\}$ contains $C$.
</details>

<details>
<summary>Can you tell from a table with 5 rows that A → B holds?</summary>

No. The rows can only show that it is violated (two rows with the same $A$ and different $B$). Whether it holds depends on what the data means.
</details>
