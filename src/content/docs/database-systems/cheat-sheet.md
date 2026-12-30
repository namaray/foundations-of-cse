---
title: Database Systems Cheat Sheet
description: One-page revision of ER mapping, keys, relational algebra, SQL, functional dependencies, normal forms, indexing, join costs, transactions, concurrency control and recovery.
sidebar:
  label: "13. Cheat sheet"
  order: 20
  badge:
    text: Revision
    variant: note
lesson:
  module: Revision
---

Use this page for last-minute revision. Each heading links back to the full lesson.

## [ER model](/database-systems/er-model/) and [relational model](/database-systems/relational-model/)

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,694px)" class="dg" viewBox="0 0 620 285" role="img" aria-labelledby="db-notation-t"><title id="db-notation-t">ER notation at a glance.</title><defs><marker id="ah-db-notation" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-db-notation-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-db-notation-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line" x1="483" y1="185.5" x2="593" y2="185.5"/><line class="dg-line" x1="483" y1="190.5" x2="593" y2="190.5"/><rect class="dg-cell-a" x="39" y="27" width="86" height="42" rx="2"/><text class="dg-t-a" x="82" y="48" text-anchor="middle">Entity</text><text class="dg-t-muted" x="82" y="103" text-anchor="middle">entity set</text><rect class="dg-cell-a" x="192" y="27" width="84" height="42" rx="2"/><rect class="dg-cell-a" x="197" y="32" width="74" height="32" rx="1"/><text class="dg-t-a" x="234" y="48" text-anchor="middle">Weak</text><text class="dg-t-muted" x="234" y="103" text-anchor="middle">weak entity set</text><path class="dg-cell-b" d="M324.9,48 L386,17.0 L447.1,48 L386,79.0 Z"/><text class="dg-t-b" x="386" y="48" text-anchor="middle" style="font-size:14px">relates</text><text class="dg-t-muted" x="386" y="103" text-anchor="middle">relationship</text><path class="dg-cell-b" d="M476.0,48 L538,12.0 L600.0,48 L538,84.0 Z"/><path class="dg-cell-b" d="M486.2,48 L538,18.0 L589.8,48 L538,78.0 Z"/><text class="dg-t-b" x="538" y="48" text-anchor="middle" style="font-size:14px">owner</text><text class="dg-t-muted" x="538" y="103" text-anchor="middle">identifying relation</text><ellipse class="dg-cell" cx="82" cy="188" rx="36.0" ry="18"/><text x="82" y="188" text-anchor="middle" style="font-size:13px"><tspan text-decoration="underline">key</tspan></text><text class="dg-t-muted" x="82" y="243" text-anchor="middle">key attribute</text><ellipse class="dg-cell" cx="234" cy="188" rx="40.0" ry="18"/><ellipse class="dg-cell" cx="234" cy="188" rx="35.0" ry="13.5"/><text x="234" y="188" text-anchor="middle" style="font-size:13px">multi</text><text class="dg-t-muted" x="234" y="243" text-anchor="middle">multivalued</text><ellipse class="dg-cell" cx="386" cy="188" rx="47.1" ry="18" stroke-dasharray="5 4"/><text x="386" y="188" text-anchor="middle" style="font-size:13px">derived</text><text class="dg-t-muted" x="386" y="243" text-anchor="middle">derived</text><text class="dg-t-muted" x="538" y="243" text-anchor="middle">total participation</text></svg><figcaption>ER notation at a glance. Doubled shapes mean &quot;weak&quot; for entities and relationships, &quot;many values&quot; for ovals and &quot;must take part&quot; for lines.</figcaption></figure>

- Double oval = multivalued, dashed oval = derived, double rectangle = weak entity, double line = total participation.
- M:N relationship → new table with both keys; 1:N → foreign key on the "many" side; multivalued attribute → its own table.
- Superkey ⊇ candidate key (minimal) ⊇ primary key. Entity integrity: primary key not NULL. Referential integrity: foreign keys point to existing rows.

## [Relational algebra](/database-systems/relational-algebra/) and [SQL](/database-systems/sql/)

- $\sigma$ rows, $\pi$ columns, $\times$ all pairs, $\bowtie$ join, $\div$ "for all".
- $R \div S = \pi_A(R) - \pi_A((\pi_A(R) \times S) - R)$.
- SQL order: FROM → WHERE → GROUP BY → HAVING → SELECT → DISTINCT → ORDER BY.
- WHERE filters rows, HAVING filters groups. NULL comparisons are UNKNOWN; aggregates skip NULL except `COUNT(*)`.
- "For all" in SQL: double `NOT EXISTS`.

## [Functional dependencies](/database-systems/functional-dependencies/) and [normalization](/database-systems/normalization/)

- Armstrong: reflexivity, augmentation, transitivity. $X$ is a superkey iff $X^+$ = all attributes.
- Attributes on no right-hand side are in every candidate key.
- 1NF atomic; 2NF no partial dependency; 3NF $X \to A$ has $X$ superkey or $A$ prime; BCNF $X$ superkey.
- Lossless iff $R_1 \cap R_2 \to R_1$ or $R_1 \cap R_2 \to R_2$.
- 3NF synthesis: lossless and dependency-preserving. BCNF: lossless, may lose dependencies.

## [Indexing](/database-systems/indexing/) and [query processing](/database-systems/query-processing/)

- Blocking factor $= \lfloor B / R \rfloor$. B+ tree fan-out $\approx B / (\text{key} + \text{pointer})$; height $\approx \lceil \log_n N \rceil$.
- Dense: entry per key. Sparse: entry per block (file sorted). One clustering index per table.
- Hash index: equality only. B+ tree: equality and ranges.
- Block nested loop: $b_r b_s + b_r$ (smaller outer). Hash join: $\approx 3(b_r + b_s)$. Sort-merge: $b_r + b_s$ plus sorting.
- Push selections and projections down.

## [Transactions](/database-systems/transactions/), [concurrency](/database-systems/concurrency-control/) and [recovery](/database-systems/recovery/)

- ACID: atomicity and durability (recovery), isolation (concurrency control), consistency (application and constraints).
- Conflict: different transactions, same item, at least one write. Conflict serializable iff the precedence graph is acyclic.
- Recoverable ⊃ cascadeless ⊃ strict.
- 2PL: grow, then shrink → conflict serializable. Strict 2PL: hold X locks until commit → cascadeless.
- Wait-die: old waits, young dies. Wound-wait: old wounds, young waits.
- Timestamp ordering: reject a read if $TS < \text{W-TS}$; reject a write if $TS < \text{R-TS}$ or $TS < \text{W-TS}$.
- WAL: log before data, commit record before success. After a crash: redo committed, undo uncommitted.
- [CAP](/database-systems/nosql/): during a partition, choose consistency or availability.

## Top viva questions

1. What are the advantages of a DBMS over a file system?
2. Physical vs logical data independence.
3. Map an ER diagram with an M:N relationship and a weak entity to tables.
4. Superkey vs candidate key vs primary key.
5. Write relational algebra and SQL for a "for all" query.
6. WHERE vs HAVING.
7. Find the candidate keys from a set of FDs.
8. 3NF vs BCNF, with an example that is 3NF but not BCNF.
9. When is a decomposition lossless?
10. Why are B+ trees preferred for database indexes?
11. Explain ACID and test a schedule for conflict serializability.
12. How does 2PL work, and how do wait-die and wound-wait prevent deadlock?
13. What is write-ahead logging, and how does recovery use the log?
