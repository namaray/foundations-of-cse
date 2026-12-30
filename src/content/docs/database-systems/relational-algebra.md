---
title: Relational Algebra
description: Selection, projection, set operations, Cartesian product, rename, the join family (theta, natural, outer) and division, with worked queries on a university schema.
sidebar:
  label: "3. Relational algebra"
  order: 3
lesson:
  module: Query languages
  prerequisites:
    - label: Relational model
      link: /database-systems/relational-model/
  outcomes:
    - Write relational algebra expressions for common queries
    - Explain natural, theta and outer joins and when each is used
    - Use division for "for all" queries
  keyIdea: >-
    Relational algebra is a small set of operators that take tables and return tables, so they compose into queries. **Select** picks rows, **project** picks columns, **join** combines tables, and **division** answers "for all" questions. SQL is built on these ideas, and query optimizers rewrite them.
---

The examples use Student(sid, name, dept, cgpa), Course(cid, title, credits, dept) and Enrolled(sid, cid, grade).

## 1. Basic operators

| Operator | Symbol | Result | Example |
|---|---|---|---|
| Selection | $\sigma_{\text{condition}}(R)$ | Rows of $R$ satisfying the condition | $\sigma_{\text{dept} = \text{'CSE'}}(\text{Student})$ |
| Projection | $\pi_{\text{attributes}}(R)$ | Only those columns (duplicates removed) | $\pi_{\text{name}}(\text{Student})$ |
| Union | $R \cup S$ | Rows in either | |
| Difference | $R - S$ | Rows in $R$ but not $S$ | |
| Intersection | $R \cap S$ | Rows in both; equals $R - (R - S)$ | |
| Cartesian product | $R \times S$ | Every row of $R$ paired with every row of $S$ | |
| Rename | $\rho_{T}(R)$ | The same relation called $T$ | |

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,694px)" class="dg" viewBox="0 0 620 175" role="img" aria-labelledby="db-ops-t"><title id="db-ops-t">Selection keeps rows, projection keeps columns, product pairs every row.</title><defs><marker id="ah-db-ops" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-db-ops-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-db-ops-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><rect class="dg-cell" x="35" y="25" width="22" height="18" rx="0"/><rect class="dg-cell" x="57" y="25" width="22" height="18" rx="0"/><rect class="dg-cell" x="79" y="25" width="22" height="18" rx="0"/><rect class="dg-cell" x="101" y="25" width="22" height="18" rx="0"/><rect class="dg-cell-a" x="35" y="43" width="22" height="18" rx="0"/><rect class="dg-cell-a" x="57" y="43" width="22" height="18" rx="0"/><rect class="dg-cell-a" x="79" y="43" width="22" height="18" rx="0"/><rect class="dg-cell-a" x="101" y="43" width="22" height="18" rx="0"/><rect class="dg-cell" x="35" y="61" width="22" height="18" rx="0"/><rect class="dg-cell" x="57" y="61" width="22" height="18" rx="0"/><rect class="dg-cell" x="79" y="61" width="22" height="18" rx="0"/><rect class="dg-cell" x="101" y="61" width="22" height="18" rx="0"/><rect class="dg-cell-a" x="35" y="79" width="22" height="18" rx="0"/><rect class="dg-cell-a" x="57" y="79" width="22" height="18" rx="0"/><rect class="dg-cell-a" x="79" y="79" width="22" height="18" rx="0"/><rect class="dg-cell-a" x="101" y="79" width="22" height="18" rx="0"/><rect class="dg-cell" x="35" y="97" width="22" height="18" rx="0"/><rect class="dg-cell" x="57" y="97" width="22" height="18" rx="0"/><rect class="dg-cell" x="79" y="97" width="22" height="18" rx="0"/><rect class="dg-cell" x="101" y="97" width="22" height="18" rx="0"/><rect class="dg-cell-a" x="220" y="25" width="22" height="18" rx="0"/><rect class="dg-cell" x="242" y="25" width="22" height="18" rx="0"/><rect class="dg-cell-a" x="264" y="25" width="22" height="18" rx="0"/><rect class="dg-cell" x="286" y="25" width="22" height="18" rx="0"/><rect class="dg-cell-a" x="220" y="43" width="22" height="18" rx="0"/><rect class="dg-cell" x="242" y="43" width="22" height="18" rx="0"/><rect class="dg-cell-a" x="264" y="43" width="22" height="18" rx="0"/><rect class="dg-cell" x="286" y="43" width="22" height="18" rx="0"/><rect class="dg-cell-a" x="220" y="61" width="22" height="18" rx="0"/><rect class="dg-cell" x="242" y="61" width="22" height="18" rx="0"/><rect class="dg-cell-a" x="264" y="61" width="22" height="18" rx="0"/><rect class="dg-cell" x="286" y="61" width="22" height="18" rx="0"/><rect class="dg-cell-a" x="220" y="79" width="22" height="18" rx="0"/><rect class="dg-cell" x="242" y="79" width="22" height="18" rx="0"/><rect class="dg-cell-a" x="264" y="79" width="22" height="18" rx="0"/><rect class="dg-cell" x="286" y="79" width="22" height="18" rx="0"/><rect class="dg-cell-a" x="220" y="97" width="22" height="18" rx="0"/><rect class="dg-cell" x="242" y="97" width="22" height="18" rx="0"/><rect class="dg-cell-a" x="264" y="97" width="22" height="18" rx="0"/><rect class="dg-cell" x="286" y="97" width="22" height="18" rx="0"/><rect class="dg-cell-a" x="372" y="25" width="22" height="18" rx="0"/><rect class="dg-cell-a" x="394" y="25" width="22" height="18" rx="0"/><rect class="dg-cell-a" x="372" y="43" width="22" height="18" rx="0"/><rect class="dg-cell-a" x="394" y="43" width="22" height="18" rx="0"/><text class="dg-t-strong" x="432" y="43" text-anchor="middle" style="font-size:18px">×</text><rect class="dg-cell-b" x="448" y="25" width="22" height="18" rx="0"/><rect class="dg-cell-b" x="470" y="25" width="22" height="18" rx="0"/><rect class="dg-cell-b" x="448" y="43" width="22" height="18" rx="0"/><rect class="dg-cell-b" x="470" y="43" width="22" height="18" rx="0"/><rect class="dg-cell-b" x="448" y="61" width="22" height="18" rx="0"/><rect class="dg-cell-b" x="470" y="61" width="22" height="18" rx="0"/><text class="dg-t-strong" x="508" y="43" text-anchor="middle" style="font-size:18px">=</text><rect class="dg-cell-a" x="524" y="15" width="22" height="18" rx="0"/><rect class="dg-cell-a" x="546" y="15" width="22" height="18" rx="0"/><rect class="dg-cell-b" x="568" y="15" width="22" height="18" rx="0"/><rect class="dg-cell-b" x="590" y="15" width="22" height="18" rx="0"/><rect class="dg-cell-a" x="524" y="33" width="22" height="18" rx="0"/><rect class="dg-cell-a" x="546" y="33" width="22" height="18" rx="0"/><rect class="dg-cell-b" x="568" y="33" width="22" height="18" rx="0"/><rect class="dg-cell-b" x="590" y="33" width="22" height="18" rx="0"/><rect class="dg-cell-a" x="524" y="51" width="22" height="18" rx="0"/><rect class="dg-cell-a" x="546" y="51" width="22" height="18" rx="0"/><rect class="dg-cell-b" x="568" y="51" width="22" height="18" rx="0"/><rect class="dg-cell-b" x="590" y="51" width="22" height="18" rx="0"/><rect class="dg-cell-a" x="524" y="69" width="22" height="18" rx="0"/><rect class="dg-cell-a" x="546" y="69" width="22" height="18" rx="0"/><rect class="dg-cell-b" x="568" y="69" width="22" height="18" rx="0"/><rect class="dg-cell-b" x="590" y="69" width="22" height="18" rx="0"/><rect class="dg-cell-a" x="524" y="87" width="22" height="18" rx="0"/><rect class="dg-cell-a" x="546" y="87" width="22" height="18" rx="0"/><rect class="dg-cell-b" x="568" y="87" width="22" height="18" rx="0"/><rect class="dg-cell-b" x="590" y="87" width="22" height="18" rx="0"/><rect class="dg-cell-a" x="524" y="105" width="22" height="18" rx="0"/><rect class="dg-cell-a" x="546" y="105" width="22" height="18" rx="0"/><rect class="dg-cell-b" x="568" y="105" width="22" height="18" rx="0"/><rect class="dg-cell-b" x="590" y="105" width="22" height="18" rx="0"/><text class="dg-t-strong" x="79" y="143" text-anchor="middle">σ selection</text><text class="dg-t-muted" x="79" y="164" text-anchor="middle">some rows</text><text class="dg-t-strong" x="264" y="143" text-anchor="middle">π projection</text><text class="dg-t-muted" x="264" y="164" text-anchor="middle">some columns</text><text class="dg-t-strong" x="490" y="143" text-anchor="middle">× product</text><text class="dg-t-muted" x="490" y="164" text-anchor="middle">2 × 3 = 6 rows</text></svg><figcaption>Selection cuts a table horizontally and projection cuts it vertically. The product puts every row of one table beside every row of the other.</figcaption></figure>

Union, difference and intersection need **union-compatible** relations: the same number of attributes with matching domains.

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,672px)" class="dg" viewBox="0 0 600 145" role="img" aria-labelledby="db-setops-t"><title id="db-setops-t">Venn diagrams of union, intersection and difference of two relations.</title><defs><marker id="ah-db-setops" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-db-setops-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-db-setops-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><circle class="dg-cell" cx="73" cy="58" r="45"/><circle class="dg-cell" cx="127" cy="58" r="45"/><path class="dg-region" fill-rule="evenodd" d="M100.0,94.0 A45,45 0 1 1 100.0,22.0 A45,45 0 0 0 100.0,94.0 Z"/><path class="dg-region" fill-rule="evenodd" d="M100.0,22.0 A45,45 0 0 1 100.0,94.0 A45,45 0 1 0 100.0,22.0 Z"/><path class="dg-region" fill-rule="evenodd" d="M100.0,22.0 A45,45 0 0 1 100.0,94.0 A45,45 0 0 1 100.0,22.0 Z"/><circle class="dg-outline" cx="73" cy="58" r="45"/><circle class="dg-outline" cx="127" cy="58" r="45"/><text class="dg-t-strong" x="52" y="58" text-anchor="middle">R</text><text class="dg-t-strong" x="148" y="58" text-anchor="middle">S</text><text class="dg-t-strong" x="100" y="128" text-anchor="middle">R ∪ S</text><circle class="dg-cell" cx="273" cy="58" r="45"/><circle class="dg-cell" cx="327" cy="58" r="45"/><path class="dg-region" fill-rule="evenodd" d="M300.0,22.0 A45,45 0 0 1 300.0,94.0 A45,45 0 0 1 300.0,22.0 Z"/><circle class="dg-outline" cx="273" cy="58" r="45"/><circle class="dg-outline" cx="327" cy="58" r="45"/><text class="dg-t-strong" x="252" y="58" text-anchor="middle">R</text><text class="dg-t-strong" x="348" y="58" text-anchor="middle">S</text><text class="dg-t-strong" x="300" y="128" text-anchor="middle">R ∩ S</text><circle class="dg-cell" cx="473" cy="58" r="45"/><circle class="dg-cell" cx="527" cy="58" r="45"/><path class="dg-region" fill-rule="evenodd" d="M500.0,94.0 A45,45 0 1 1 500.0,22.0 A45,45 0 0 0 500.0,94.0 Z"/><circle class="dg-outline" cx="473" cy="58" r="45"/><circle class="dg-outline" cx="527" cy="58" r="45"/><text class="dg-t-strong" x="452" y="58" text-anchor="middle">R</text><text class="dg-t-strong" x="548" y="58" text-anchor="middle">S</text><text class="dg-t-strong" x="500" y="128" text-anchor="middle">R − S</text></svg><figcaption>Each circle is a set of rows, so these work exactly as they do for sets, and duplicates disappear.</figcaption></figure>

Conditions in $\sigma$ can use $=, \ne, <, \le, >, \ge$ combined with $\land$, $\lor$ and $\neg$.

**Example.** Names of CSE students with a CGPA above 3.5:

$$
\pi_{\text{name}}\big(\sigma_{\text{dept} = \text{'CSE'} \,\land\, \text{cgpa} > 3.5}(\text{Student})\big)
$$

## 2. Joins

A **theta join** is a Cartesian product followed by a selection:

$$
R \bowtie_{\theta} S = \sigma_{\theta}(R \times S)
$$

An **equijoin** is a theta join using only equality. A **natural join** $R \bowtie S$ is an equijoin on **all attributes with the same name**, keeping one copy of each.

**Example.** Names of students enrolled in course CSE-2213:

$$
\pi_{\text{name}}\big(\text{Student} \bowtie \sigma_{\text{cid} = \text{'CSE-2213'}}(\text{Enrolled})\big)
$$

The natural join matches on `sid`, the only common attribute.

**Outer joins** keep rows that have no match, padding the missing side with NULL:

| Join | Keeps unmatched rows from |
|---|---|
| Left outer $R ⟕ S$ | $R$ |
| Right outer $R ⟖ S$ | $S$ |
| Full outer $R ⟗ S$ | both |

$\text{Student} ⟕ \text{Enrolled}$ lists every student, including those enrolled in nothing (with NULL course and grade).

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,717px)" class="dg" viewBox="0 0 640 345" role="img" aria-labelledby="db-join-t"><title id="db-join-t">Natural join of Student and Enrolled on sid, then the left outer join that also keeps Mitu.</title><defs><marker id="ah-db-join" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-db-join-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-db-join-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line-a" x1="150" y1="77" x2="248" y2="77"/><line class="dg-line-a" x1="150" y1="77" x2="248" y2="105"/><line class="dg-line-a" x1="150" y1="105" x2="248" y2="133"/><text class="dg-t-strong" x="20" y="22" style="font-size:14px">Student</text><rect class="dg-cell-head" x="20" y="35" width="55" height="28" rx="0"/><text class="dg-t-strong" x="47.5" y="49" text-anchor="middle" style="font-size:13px"><tspan text-decoration="underline">sid</tspan></text><rect class="dg-cell-head" x="75" y="35" width="75" height="28" rx="0"/><text class="dg-t-strong" x="112.5" y="49" text-anchor="middle" style="font-size:13px">name</text><rect class="dg-cell" x="20" y="63" width="55" height="28" rx="0"/><text x="47.5" y="77" text-anchor="middle" style="font-size:13px">101</text><rect class="dg-cell" x="75" y="63" width="75" height="28" rx="0"/><text x="112.5" y="77" text-anchor="middle" style="font-size:13px">Rina</text><rect class="dg-cell" x="20" y="91" width="55" height="28" rx="0"/><text x="47.5" y="105" text-anchor="middle" style="font-size:13px">102</text><rect class="dg-cell" x="75" y="91" width="75" height="28" rx="0"/><text x="112.5" y="105" text-anchor="middle" style="font-size:13px">Tanvir</text><rect class="dg-cell-b" x="20" y="119" width="55" height="28" rx="0"/><text class="dg-t-b" x="47.5" y="133" text-anchor="middle" style="font-size:13px">103</text><rect class="dg-cell-b" x="75" y="119" width="75" height="28" rx="0"/><text class="dg-t-b" x="112.5" y="133" text-anchor="middle" style="font-size:13px">Mitu</text><text class="dg-t-strong" x="250" y="22" style="font-size:14px">Enrolled</text><rect class="dg-cell-head" x="250" y="35" width="55" height="28" rx="0"/><text class="dg-t-strong" x="277.5" y="49" text-anchor="middle" style="font-size:13px"><tspan text-decoration="underline">sid</tspan></text><rect class="dg-cell-head" x="305" y="35" width="55" height="28" rx="0"/><text class="dg-t-strong" x="332.5" y="49" text-anchor="middle" style="font-size:13px"><tspan text-decoration="underline">cid</tspan></text><rect class="dg-cell" x="250" y="63" width="55" height="28" rx="0"/><text x="277.5" y="77" text-anchor="middle" style="font-size:13px">101</text><rect class="dg-cell" x="305" y="63" width="55" height="28" rx="0"/><text x="332.5" y="77" text-anchor="middle" style="font-size:13px">C1</text><rect class="dg-cell" x="250" y="91" width="55" height="28" rx="0"/><text x="277.5" y="105" text-anchor="middle" style="font-size:13px">101</text><rect class="dg-cell" x="305" y="91" width="55" height="28" rx="0"/><text x="332.5" y="105" text-anchor="middle" style="font-size:13px">C2</text><rect class="dg-cell" x="250" y="119" width="55" height="28" rx="0"/><text x="277.5" y="133" text-anchor="middle" style="font-size:13px">102</text><rect class="dg-cell" x="305" y="119" width="55" height="28" rx="0"/><text x="332.5" y="133" text-anchor="middle" style="font-size:13px">C1</text><text class="dg-t-b" x="400" y="78" style="font-size:13px">Mitu has no matching row,</text><text class="dg-t-b" x="400" y="98" style="font-size:13px">so only an outer join</text><text class="dg-t-b" x="400" y="118" style="font-size:13px">keeps this student.</text><text class="dg-t-strong" x="20" y="177" style="font-size:14px">Student ⋈ Enrolled</text><rect class="dg-cell-head" x="20" y="190" width="55" height="28" rx="0"/><text class="dg-t-strong" x="47.5" y="204" text-anchor="middle" style="font-size:13px">sid</text><rect class="dg-cell-head" x="75" y="190" width="75" height="28" rx="0"/><text class="dg-t-strong" x="112.5" y="204" text-anchor="middle" style="font-size:13px">name</text><rect class="dg-cell-head" x="150" y="190" width="70" height="28" rx="0"/><text class="dg-t-strong" x="185" y="204" text-anchor="middle" style="font-size:13px">cid</text><rect class="dg-cell" x="20" y="218" width="55" height="28" rx="0"/><text x="47.5" y="232" text-anchor="middle" style="font-size:13px">101</text><rect class="dg-cell" x="75" y="218" width="75" height="28" rx="0"/><text x="112.5" y="232" text-anchor="middle" style="font-size:13px">Rina</text><rect class="dg-cell" x="150" y="218" width="70" height="28" rx="0"/><text x="185" y="232" text-anchor="middle" style="font-size:13px">C1</text><rect class="dg-cell" x="20" y="246" width="55" height="28" rx="0"/><text x="47.5" y="260" text-anchor="middle" style="font-size:13px">101</text><rect class="dg-cell" x="75" y="246" width="75" height="28" rx="0"/><text x="112.5" y="260" text-anchor="middle" style="font-size:13px">Rina</text><rect class="dg-cell" x="150" y="246" width="70" height="28" rx="0"/><text x="185" y="260" text-anchor="middle" style="font-size:13px">C2</text><rect class="dg-cell" x="20" y="274" width="55" height="28" rx="0"/><text x="47.5" y="288" text-anchor="middle" style="font-size:13px">102</text><rect class="dg-cell" x="75" y="274" width="75" height="28" rx="0"/><text x="112.5" y="288" text-anchor="middle" style="font-size:13px">Tanvir</text><rect class="dg-cell" x="150" y="274" width="70" height="28" rx="0"/><text x="185" y="288" text-anchor="middle" style="font-size:13px">C1</text><text class="dg-t-strong" x="340" y="177" style="font-size:14px">Student ⟕ Enrolled</text><rect class="dg-cell-head" x="340" y="190" width="55" height="28" rx="0"/><text class="dg-t-strong" x="367.5" y="204" text-anchor="middle" style="font-size:13px">sid</text><rect class="dg-cell-head" x="395" y="190" width="75" height="28" rx="0"/><text class="dg-t-strong" x="432.5" y="204" text-anchor="middle" style="font-size:13px">name</text><rect class="dg-cell-head" x="470" y="190" width="70" height="28" rx="0"/><text class="dg-t-strong" x="505" y="204" text-anchor="middle" style="font-size:13px">cid</text><rect class="dg-cell" x="340" y="218" width="55" height="28" rx="0"/><text x="367.5" y="232" text-anchor="middle" style="font-size:13px">101</text><rect class="dg-cell" x="395" y="218" width="75" height="28" rx="0"/><text x="432.5" y="232" text-anchor="middle" style="font-size:13px">Rina</text><rect class="dg-cell" x="470" y="218" width="70" height="28" rx="0"/><text x="505" y="232" text-anchor="middle" style="font-size:13px">C1</text><rect class="dg-cell" x="340" y="246" width="55" height="28" rx="0"/><text x="367.5" y="260" text-anchor="middle" style="font-size:13px">101</text><rect class="dg-cell" x="395" y="246" width="75" height="28" rx="0"/><text x="432.5" y="260" text-anchor="middle" style="font-size:13px">Rina</text><rect class="dg-cell" x="470" y="246" width="70" height="28" rx="0"/><text x="505" y="260" text-anchor="middle" style="font-size:13px">C2</text><rect class="dg-cell" x="340" y="274" width="55" height="28" rx="0"/><text x="367.5" y="288" text-anchor="middle" style="font-size:13px">102</text><rect class="dg-cell" x="395" y="274" width="75" height="28" rx="0"/><text x="432.5" y="288" text-anchor="middle" style="font-size:13px">Tanvir</text><rect class="dg-cell" x="470" y="274" width="70" height="28" rx="0"/><text x="505" y="288" text-anchor="middle" style="font-size:13px">C1</text><rect class="dg-cell-b" x="340" y="302" width="55" height="28" rx="0"/><text class="dg-t-b" x="367.5" y="316" text-anchor="middle" style="font-size:13px">103</text><rect class="dg-cell-b" x="395" y="302" width="75" height="28" rx="0"/><text class="dg-t-b" x="432.5" y="316" text-anchor="middle" style="font-size:13px">Mitu</text><rect class="dg-cell-b" x="470" y="302" width="70" height="28" rx="0"/><text class="dg-t-b" x="505" y="316" text-anchor="middle" style="font-size:13px">NULL</text></svg><figcaption>Each line joins two rows with the same sid. The natural join keeps only matched pairs; the left outer join adds the unmatched student with NULL.</figcaption></figure>

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,717px)" class="dg" viewBox="0 0 640 145" role="img" aria-labelledby="db-outer-t"><title id="db-outer-t">Which rows each join keeps: inner, left, right and full.</title><defs><marker id="ah-db-outer" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-db-outer-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-db-outer-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><circle class="dg-cell" cx="56" cy="55" r="40"/><circle class="dg-cell" cx="104" cy="55" r="40"/><path class="dg-region" fill-rule="evenodd" d="M80.0,23.0 A40,40 0 0 1 80.0,87.0 A40,40 0 0 1 80.0,23.0 Z"/><circle class="dg-outline" cx="56" cy="55" r="40"/><circle class="dg-outline" cx="104" cy="55" r="40"/><text class="dg-t-strong" x="37" y="55" text-anchor="middle">R</text><text class="dg-t-strong" x="123" y="55" text-anchor="middle">S</text><text class="dg-t-strong" x="80" y="122" text-anchor="middle">inner</text><circle class="dg-cell" cx="216" cy="55" r="40"/><circle class="dg-cell" cx="264" cy="55" r="40"/><path class="dg-region" fill-rule="evenodd" d="M240.0,87.0 A40,40 0 1 1 240.0,23.0 A40,40 0 0 0 240.0,87.0 Z"/><path class="dg-region" fill-rule="evenodd" d="M240.0,23.0 A40,40 0 0 1 240.0,87.0 A40,40 0 0 1 240.0,23.0 Z"/><circle class="dg-outline" cx="216" cy="55" r="40"/><circle class="dg-outline" cx="264" cy="55" r="40"/><text class="dg-t-strong" x="197" y="55" text-anchor="middle">R</text><text class="dg-t-strong" x="283" y="55" text-anchor="middle">S</text><text class="dg-t-strong" x="240" y="122" text-anchor="middle">left outer</text><circle class="dg-cell" cx="376" cy="55" r="40"/><circle class="dg-cell" cx="424" cy="55" r="40"/><path class="dg-region" fill-rule="evenodd" d="M400.0,23.0 A40,40 0 0 1 400.0,87.0 A40,40 0 1 0 400.0,23.0 Z"/><path class="dg-region" fill-rule="evenodd" d="M400.0,23.0 A40,40 0 0 1 400.0,87.0 A40,40 0 0 1 400.0,23.0 Z"/><circle class="dg-outline" cx="376" cy="55" r="40"/><circle class="dg-outline" cx="424" cy="55" r="40"/><text class="dg-t-strong" x="357" y="55" text-anchor="middle">R</text><text class="dg-t-strong" x="443" y="55" text-anchor="middle">S</text><text class="dg-t-strong" x="400" y="122" text-anchor="middle">right outer</text><circle class="dg-cell" cx="536" cy="55" r="40"/><circle class="dg-cell" cx="584" cy="55" r="40"/><path class="dg-region" fill-rule="evenodd" d="M560.0,87.0 A40,40 0 1 1 560.0,23.0 A40,40 0 0 0 560.0,87.0 Z"/><path class="dg-region" fill-rule="evenodd" d="M560.0,23.0 A40,40 0 0 1 560.0,87.0 A40,40 0 1 0 560.0,23.0 Z"/><path class="dg-region" fill-rule="evenodd" d="M560.0,23.0 A40,40 0 0 1 560.0,87.0 A40,40 0 0 1 560.0,23.0 Z"/><circle class="dg-outline" cx="536" cy="55" r="40"/><circle class="dg-outline" cx="584" cy="55" r="40"/><text class="dg-t-strong" x="517" y="55" text-anchor="middle">R</text><text class="dg-t-strong" x="603" y="55" text-anchor="middle">S</text><text class="dg-t-strong" x="560" y="122" text-anchor="middle">full outer</text></svg><figcaption>The overlap stands for rows that find a match. The outer joins also keep the shaded unmatched rows and fill the missing columns with NULL.</figcaption></figure>

## 3. Division

**Division** answers "for all" queries. If $R(A, B)$ and $S(B)$, then $R \div S$ gives the values of $A$ that appear in $R$ **paired with every** $B$ in $S$.

**Example.** Students who have taken **every** CSE course:

$$
\pi_{\text{sid}, \text{cid}}(\text{Enrolled}) \div \pi_{\text{cid}}\big(\sigma_{\text{dept} = \text{'CSE'}}(\text{Course})\big)
$$

**Small worked example.**

| Enrolled (sid, cid) |
|---|
| (1, C1), (1, C2), (2, C1), (3, C1), (3, C2), (3, C3) |

With $S = \{C1, C2\}$: student 1 has both, student 2 is missing C2, student 3 has both. Result: **{1, 3}**.

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,582px)" class="dg" viewBox="0 0 520 205" role="img" aria-labelledby="db-div-t"><title id="db-div-t">Division: students 1 and 3 have a tick under every required course C1 and C2.</title><defs><marker id="ah-db-div" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-db-div-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-db-div-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><text class="dg-t-b" x="165" y="40" text-anchor="middle">C1</text><text class="dg-t-b" x="227" y="40" text-anchor="middle">C2</text><text class="dg-t-muted" x="289" y="40" text-anchor="middle">C3</text><text class="dg-t-b" x="196" y="17" text-anchor="middle" style="font-size:13px">required: S = {C1, C2}</text><text class="dg-t-c" x="85" y="73" text-anchor="middle">student 1</text><rect class="dg-cell-c" x="136" y="55" width="58" height="36" rx="5"/><text class="dg-t-c" x="165" y="73" text-anchor="middle">✓</text><rect class="dg-cell-c" x="198" y="55" width="58" height="36" rx="5"/><text class="dg-t-c" x="227" y="73" text-anchor="middle">✓</text><rect class="dg-cell-dim" x="260" y="55" width="58" height="36" rx="5"/><text x="289" y="73" text-anchor="middle">–</text><text class="dg-t-c" x="340" y="73">in R ÷ S</text><text x="85" y="115" text-anchor="middle">student 2</text><rect class="dg-cell-c" x="136" y="97" width="58" height="36" rx="5"/><text class="dg-t-c" x="165" y="115" text-anchor="middle">✓</text><rect class="dg-cell-b" x="198" y="97" width="58" height="36" rx="5"/><text class="dg-t-b" x="227" y="115" text-anchor="middle">✗</text><rect class="dg-cell-dim" x="260" y="97" width="58" height="36" rx="5"/><text x="289" y="115" text-anchor="middle">–</text><text class="dg-t-muted" x="340" y="115">not in R ÷ S: C2 is missing</text><text class="dg-t-c" x="85" y="157" text-anchor="middle">student 3</text><rect class="dg-cell-c" x="136" y="139" width="58" height="36" rx="5"/><text class="dg-t-c" x="165" y="157" text-anchor="middle">✓</text><rect class="dg-cell-c" x="198" y="139" width="58" height="36" rx="5"/><text class="dg-t-c" x="227" y="157" text-anchor="middle">✓</text><rect class="dg-cell-dim" x="260" y="139" width="58" height="36" rx="5"/><text x="289" y="157" text-anchor="middle">✓</text><text class="dg-t-c" x="340" y="157">in R ÷ S</text></svg><figcaption>A student is in the result only if every required column has a tick. Extra courses such as C3 make no difference.</figcaption></figure>

Division can be written with the basic operators:

$$
R \div S = \pi_A(R) - \pi_A\big((\pi_A(R) \times S) - R\big)
$$

That is: all candidates, minus those for which some required pairing is missing.

## 4. More worked queries

**Students not enrolled in any course:**

$$
\pi_{\text{sid}}(\text{Student}) - \pi_{\text{sid}}(\text{Enrolled})
$$

**Students enrolled in both C1 and C2:**

$$
\pi_{\text{sid}}\big(\sigma_{\text{cid} = \text{'C1'}}(\text{Enrolled})\big) \cap \pi_{\text{sid}}\big(\sigma_{\text{cid} = \text{'C2'}}(\text{Enrolled})\big)
$$

**Pairs of students in the same department** (a self-join, using rename):

$$
\pi_{S_1.\text{sid}, S_2.\text{sid}}\big(\rho_{S_1}(\text{Student}) \bowtie_{S_1.\text{dept} = S_2.\text{dept} \,\land\, S_1.\text{sid} < S_2.\text{sid}} \rho_{S_2}(\text{Student})\big)
$$

The condition $S_1.\text{sid} < S_2.\text{sid}$ stops each pair from appearing twice, and a student being paired with themselves.

<details class="go-deeper">
<summary>Go deeper: extended operators and relational calculus</summary>

- **Aggregation** $\gamma$: $_{\text{dept}}\gamma_{\text{avg(cgpa)}}(\text{Student})$ gives the average CGPA per department, matching SQL's `GROUP BY`.
- **Generalised projection** allows expressions: $\pi_{\text{name},\, \text{credits} \times 2}$.
- **Relational calculus** is the declarative counterpart: tuple calculus writes $\{t \mid t \in \text{Student} \land t.\text{cgpa} > 3.5\}$. Codd's theorem says relational algebra and safe relational calculus are equally expressive. A language with this power is called **relationally complete**.
</details>

## Summary

- $\sigma$ filters rows, $\pi$ picks columns, $\times$ pairs every row, $\rho$ renames.
- Union, intersection and difference need union-compatible relations.
- A theta join is $\sigma_\theta(R \times S)$; a natural join matches on all same-named attributes; outer joins keep unmatched rows.
- Division $R \div S$ answers "for all" questions.

## Check yourself

<details>
<summary>If R has 5 rows and S has 4 rows, how many rows does R × S have?</summary>

$5 \times 4 = 20$.
</details>

<details>
<summary>What is the difference between σ and π?</summary>

$\sigma$ (selection) keeps some **rows** and all columns. $\pi$ (projection) keeps some **columns** and, in relational algebra, removes duplicate rows.
</details>

<details>
<summary>Which operator would you use to find suppliers who supply all parts?</summary>

Division: $\pi_{\text{supplier}, \text{part}}(\text{Supplies}) \div \pi_{\text{part}}(\text{Parts})$.
</details>
