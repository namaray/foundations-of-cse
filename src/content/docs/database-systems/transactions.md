---
title: Transactions and Serializability
description: Transactions and the ACID properties, transaction states, concurrency anomalies, schedules, conflict serializability with precedence graphs, view serializability, recoverable and cascadeless schedules, and SQL isolation levels.
sidebar:
  label: "9. Transactions"
  order: 9
lesson:
  module: Transactions
  prerequisites:
    - label: SQL
      link: /database-systems/sql/
  outcomes:
    - State the ACID properties and which part of the DBMS guarantees each
    - Test a schedule for conflict serializability with a precedence graph
    - Classify a schedule as recoverable, cascadeless or strict
    - Match SQL isolation levels to the anomalies they allow
  keyIdea: >-
    A **transaction** is a unit of work that must be all-or-nothing and must behave as if it ran alone. Interleaved transactions are correct when their schedule is **serializable**: equivalent to some serial order. A **precedence graph** tests conflict serializability, and a cycle means the schedule is not.
---

## 1. Transactions and ACID

A **transaction** is a sequence of operations that forms one logical unit, such as transferring money:

```text
read(A); A = A − 500; write(A);
read(B); B = B + 500; write(B);
```

| Property | Meaning | Ensured by |
|---|---|---|
| **Atomicity** | All of the transaction happens, or none of it | Recovery manager (undo using the log) |
| **Consistency** | A correct transaction takes the database from one valid state to another | The programmer, plus integrity constraints |
| **Isolation** | Concurrent transactions do not see each other's partial work; the result is as if they ran one at a time | Concurrency control |
| **Durability** | Once committed, changes survive crashes | Recovery manager (redo using the log) |

**Transaction states:** active → partially committed (last statement done) → **committed**; or active → failed → **aborted** (rolled back), after which it may be restarted.

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,694px)" class="dg" viewBox="0 0 620 210" role="img" aria-labelledby="db-states-t"><title id="db-states-t">Transaction state diagram.</title><defs><marker id="ah-db-states" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-db-states-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-db-states-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line" x1="98" y1="90" x2="183" y2="52" marker-end="url(#ah-db-states)"/><line class="dg-line" x1="98" y1="122" x2="213" y2="160" marker-end="url(#ah-db-states)"/><line class="dg-line" x1="365" y1="46" x2="463" y2="46" marker-end="url(#ah-db-states)"/><line class="dg-line" x1="335" y1="166" x2="463" y2="166" marker-end="url(#ah-db-states)"/><line class="dg-line" x1="275" y1="67" x2="275" y2="143" marker-end="url(#ah-db-states)"/><rect class="dg-cell-a" x="15" y="85" width="90" height="42" rx="20"/><text class="dg-t-a" x="60" y="106" text-anchor="middle">active</text><rect class="dg-cell" x="185" y="25" width="180" height="42" rx="20"/><text x="275" y="46" text-anchor="middle">partially committed</text><rect class="dg-cell-c" x="465" y="25" width="120" height="42" rx="20"/><text class="dg-t-c" x="525" y="46" text-anchor="middle">committed</text><rect class="dg-cell-b" x="215" y="145" width="120" height="42" rx="20"/><text class="dg-t-b" x="275" y="166" text-anchor="middle">failed</text><rect class="dg-cell-b" x="465" y="145" width="120" height="42" rx="20"/><text class="dg-t-b" x="525" y="166" text-anchor="middle">aborted</text><text class="dg-t-muted" x="118" y="55" text-anchor="middle" style="font-size:12px">last statement</text><text class="dg-t-muted" x="140" y="158" text-anchor="middle" style="font-size:12px">error</text><text class="dg-t-muted" x="414" y="32" text-anchor="middle" style="font-size:12px">log saved</text><text class="dg-t-muted" x="399" y="152" text-anchor="middle" style="font-size:12px">rolled back</text><text class="dg-t-muted" x="284" y="106" style="font-size:12px">failure before the commit is logged</text></svg><figcaption>Partially committed is not yet safe: the transaction can still fail until its commit record is on disk. An aborted transaction leaves no changes behind and can be restarted.</figcaption></figure>

## 2. Why run transactions concurrently?

Interleaving gives better **throughput** (one transaction uses the CPU while another waits for disk) and shorter **waiting time** for short transactions. Without control, though, it causes anomalies:

| Anomaly | What happens |
|---|---|
| **Lost update** | T1 and T2 both read A, both update it; one write overwrites the other |
| **Dirty read** | T2 reads a value written by T1, which then aborts; T2 used data that never existed |
| **Unrepeatable read** | T1 reads A twice and gets different values, because T2 updated it in between |
| **Phantom** | T1 runs the same query twice and new rows appear, because T2 inserted them |

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,717px)" class="dg" viewBox="0 0 640 265" role="img" aria-labelledby="db-anom-t"><title id="db-anom-t">Lost update and dirty read shown as timelines.</title><defs><marker id="ah-db-anom" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-db-anom-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-db-anom-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line" x1="18" y1="54" x2="18" y2="238" marker-end="url(#ah-db-anom)"/><line class="dg-line" x1="348" y1="54" x2="348" y2="238" marker-end="url(#ah-db-anom)"/><text class="dg-t-strong" x="93" y="40" text-anchor="middle">T1</text><text class="dg-t-strong" x="227" y="40" text-anchor="middle">T2</text><rect class="dg-cell" x="30" y="56" width="126" height="25" rx="4"/><text x="93" y="68.5" text-anchor="middle" style="font-size:13px">read A = 1000</text><rect class="dg-cell" x="164" y="86" width="126" height="25" rx="4"/><text x="227" y="98.5" text-anchor="middle" style="font-size:13px">read A = 1000</text><rect class="dg-cell" x="30" y="116" width="126" height="25" rx="4"/><text x="93" y="128.5" text-anchor="middle" style="font-size:13px">write A = 500</text><rect class="dg-cell-b" x="164" y="146" width="126" height="25" rx="4"/><text class="dg-t-b" x="227" y="158.5" text-anchor="middle" style="font-size:13px">write A = 1200</text><rect class="dg-cell" x="30" y="176" width="126" height="25" rx="4"/><text x="93" y="188.5" text-anchor="middle" style="font-size:13px">commit</text><rect class="dg-cell" x="164" y="206" width="126" height="25" rx="4"/><text x="227" y="218.5" text-anchor="middle" style="font-size:13px">commit</text><text class="dg-t-strong" x="423" y="40" text-anchor="middle">T1</text><text class="dg-t-strong" x="557" y="40" text-anchor="middle">T2</text><rect class="dg-cell" x="360" y="56" width="126" height="25" rx="4"/><text x="423" y="68.5" text-anchor="middle" style="font-size:13px">read A = 1000</text><rect class="dg-cell" x="360" y="86" width="126" height="25" rx="4"/><text x="423" y="98.5" text-anchor="middle" style="font-size:13px">write A = 500</text><rect class="dg-cell-b" x="494" y="116" width="126" height="25" rx="4"/><text class="dg-t-b" x="557" y="128.5" text-anchor="middle" style="font-size:13px">read A = 500</text><rect class="dg-cell" x="494" y="146" width="126" height="25" rx="4"/><text x="557" y="158.5" text-anchor="middle" style="font-size:13px">commit</text><rect class="dg-cell-b" x="360" y="176" width="126" height="25" rx="4"/><text class="dg-t-b" x="423" y="188.5" text-anchor="middle" style="font-size:13px">abort</text><rect class="dg-cell" x="360" y="206" width="126" height="25" rx="4"/><text x="423" y="218.5" text-anchor="middle" style="font-size:13px">A back to 1000</text><text class="dg-t-strong" x="160" y="15" text-anchor="middle">Lost update</text><text class="dg-t-strong" x="490" y="15" text-anchor="middle">Dirty read</text><text class="dg-t-b" x="160" y="253" text-anchor="middle" style="font-size:13px">T1&#x27;s −500 has vanished</text><text class="dg-t-b" x="490" y="253" text-anchor="middle" style="font-size:13px">T2 used a value that never existed</text></svg><figcaption>Time runs downwards. Left: T1 withdraws 500 and T2 deposits 200, so A should end at 700, but T2 overwrites T1 and leaves 1200. Right: T2 reads a change that is then undone.</figcaption></figure>

## 3. Schedules

A **schedule** is the order in which the operations of concurrent transactions are executed. A **serial** schedule runs transactions one after another. A schedule is **serializable** if its effect equals that of **some** serial schedule.

### Conflicts

Two operations **conflict** if they belong to **different transactions**, access the **same item**, and **at least one is a write**:

| | Read(X) | Write(X) |
|---|---|---|
| **Read(X)** | no conflict | conflict |
| **Write(X)** | conflict | conflict |

Swapping adjacent **non-conflicting** operations does not change the result. A schedule is **conflict serializable** if such swaps can turn it into a serial schedule.

### The precedence-graph test

1. Draw a node for each transaction.
2. For each pair of conflicting operations where $T_i$'s comes **first**, draw an edge $T_i \to T_j$.
3. The schedule is conflict serializable **if and only if the graph has no cycle**. A topological order of the graph gives an equivalent serial order.

**Example 1.** $R_1(A)\; W_1(A)\; R_2(A)\; W_2(A)\; \allowbreak R_1(B)\; W_1(B)\; R_2(B)\; W_2(B)$

Every conflict on A and on B has $T_1$'s operation first: edges $T_1 \to T_2$ only. No cycle, so it is **serializable**, equivalent to $T_1, T_2$.

**Example 2.** $R_1(A)\; R_2(A)\; W_1(A)\; W_2(A)$

- $R_1(A)$ before $W_2(A)$: edge $T_1 \to T_2$.
- $R_2(A)$ before $W_1(A)$: edge $T_2 \to T_1$.

There is a cycle, so it is **not** conflict serializable. This is the lost-update pattern.

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,694px)" class="dg" viewBox="0 0 620 215" role="img" aria-labelledby="db-prec-t"><title id="db-prec-t">Precedence graphs: Example 1 has one edge, Example 2 has a cycle.</title><defs><marker id="ah-db-prec" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-db-prec-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-db-prec-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line-a" x1="136" y1="115" x2="214" y2="115" marker-end="url(#ah-db-prec-a)"/><path class="dg-line-b" d="M437.3,105 Q479,81 520.8,104.3" marker-end="url(#ah-db-prec-b)"/><path class="dg-line-b" d="M522.7,125 Q481,149 439.2,125.7" marker-end="url(#ah-db-prec-b)"/><rect class="dg-cell-a" x="20" y="20" width="36" height="30" rx="3"/><text class="dg-t-a" x="38" y="35" text-anchor="middle" style="font-size:12.5px">R₁A</text><rect class="dg-cell-a" x="59" y="20" width="36" height="30" rx="3"/><text class="dg-t-a" x="77" y="35" text-anchor="middle" style="font-size:12.5px">W₁A</text><rect class="dg-cell-c" x="98" y="20" width="36" height="30" rx="3"/><text class="dg-t-c" x="116" y="35" text-anchor="middle" style="font-size:12.5px">R₂A</text><rect class="dg-cell-c" x="137" y="20" width="36" height="30" rx="3"/><text class="dg-t-c" x="155" y="35" text-anchor="middle" style="font-size:12.5px">W₂A</text><rect class="dg-cell-a" x="176" y="20" width="36" height="30" rx="3"/><text class="dg-t-a" x="194" y="35" text-anchor="middle" style="font-size:12.5px">R₁B</text><rect class="dg-cell-a" x="215" y="20" width="36" height="30" rx="3"/><text class="dg-t-a" x="233" y="35" text-anchor="middle" style="font-size:12.5px">W₁B</text><rect class="dg-cell-c" x="254" y="20" width="36" height="30" rx="3"/><text class="dg-t-c" x="272" y="35" text-anchor="middle" style="font-size:12.5px">R₂B</text><rect class="dg-cell-c" x="293" y="20" width="36" height="30" rx="3"/><text class="dg-t-c" x="311" y="35" text-anchor="middle" style="font-size:12.5px">W₂B</text><circle class="dg-cell-a" cx="116" cy="115" r="20"/><text class="dg-t-a" x="116" y="115" text-anchor="middle">T1</text><circle class="dg-cell-c" cx="236" cy="115" r="20"/><text class="dg-t-c" x="236" y="115" text-anchor="middle">T2</text><text class="dg-t-strong" x="176" y="175" text-anchor="middle">Example 1: no cycle</text><text class="dg-t-muted" x="176" y="197" text-anchor="middle">serializable as T1, T2</text><rect class="dg-cell-a" x="380" y="20" width="47" height="30" rx="3"/><text class="dg-t-a" x="403.5" y="35" text-anchor="middle" style="font-size:12.5px">R₁A</text><rect class="dg-cell-c" x="430" y="20" width="47" height="30" rx="3"/><text class="dg-t-c" x="453.5" y="35" text-anchor="middle" style="font-size:12.5px">R₂A</text><rect class="dg-cell-a" x="480" y="20" width="47" height="30" rx="3"/><text class="dg-t-a" x="503.5" y="35" text-anchor="middle" style="font-size:12.5px">W₁A</text><rect class="dg-cell-c" x="530" y="20" width="47" height="30" rx="3"/><text class="dg-t-c" x="553.5" y="35" text-anchor="middle" style="font-size:12.5px">W₂A</text><circle class="dg-cell-a" cx="420" cy="115" r="20"/><text class="dg-t-a" x="420" y="115" text-anchor="middle">T1</text><circle class="dg-cell-c" cx="540" cy="115" r="20"/><text class="dg-t-c" x="540" y="115" text-anchor="middle">T2</text><text class="dg-t-strong" x="480" y="175" text-anchor="middle">Example 2: cycle</text><text class="dg-t-muted" x="480" y="197" text-anchor="middle">not conflict serializable</text></svg><figcaption>An arrow Ti → Tj means Ti did a conflicting operation first, so Ti must come first in any equivalent serial order. A cycle asks each transaction to come before the other, which is impossible.</figcaption></figure>

### View serializability

**View serializability** is a weaker condition: each transaction reads the same values and the final writes are the same as in some serial schedule. Every conflict-serializable schedule is view serializable, but not the reverse; the extra schedules involve **blind writes** (writing without reading first). Testing view serializability is NP-complete, so DBMSs use conflict serializability.

## 4. Recoverability

Serializability is not enough if transactions can abort.

| Schedule type | Rule | Why |
|---|---|---|
| **Recoverable** | If $T_j$ reads data written by $T_i$, then $T_i$ commits **before** $T_j$ commits | Otherwise $T_j$ might commit based on data from a transaction that later aborts |
| **Cascadeless** | Transactions read only **committed** data | Prevents **cascading rollbacks**, where one abort forces others to abort |
| **Strict** | No transaction reads **or writes** an item until the last transaction that wrote it has committed or aborted | Makes undo simple: just restore the old value |

Strict ⊂ cascadeless ⊂ recoverable.

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,694px)" class="dg" viewBox="0 0 620 225" role="img" aria-labelledby="db-classes-sch-t"><title id="db-classes-sch-t">Nested classes of schedules for serializability and for recoverability.</title><defs><marker id="ah-db-classes-sch" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-db-classes-sch-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-db-classes-sch-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><rect class="dg-cell" x="10" y="10" width="290" height="192" rx="10"/><text class="dg-t-strong" x="155" y="32" text-anchor="middle" style="font-size:14px">all schedules</text><rect class="dg-cell-a" x="26" y="52" width="258" height="142" rx="10"/><text class="dg-t-a" x="155" y="74" text-anchor="middle" style="font-size:14px">view serializable</text><rect class="dg-cell-b" x="42" y="94" width="226" height="92" rx="10"/><text class="dg-t-b" x="155" y="116" text-anchor="middle" style="font-size:14px">conflict serializable</text><rect class="dg-cell-c" x="58" y="136" width="194" height="40" rx="10"/><text class="dg-t-c" x="155" y="156" text-anchor="middle" style="font-size:14px">serial</text><rect class="dg-cell" x="320" y="10" width="290" height="192" rx="10"/><text class="dg-t-strong" x="465" y="32" text-anchor="middle" style="font-size:14px">all schedules</text><rect class="dg-cell-a" x="336" y="52" width="258" height="142" rx="10"/><text class="dg-t-a" x="465" y="74" text-anchor="middle" style="font-size:14px">recoverable</text><rect class="dg-cell-b" x="352" y="94" width="226" height="92" rx="10"/><text class="dg-t-b" x="465" y="116" text-anchor="middle" style="font-size:14px">cascadeless</text><rect class="dg-cell-c" x="368" y="136" width="194" height="40" rx="10"/><text class="dg-t-c" x="465" y="156" text-anchor="middle" style="font-size:14px">strict</text><text class="dg-t-muted" x="155" y="216" text-anchor="middle">is the result correct?</text><text class="dg-t-muted" x="465" y="216" text-anchor="middle">can it survive an abort?</text></svg><figcaption>Two separate questions. A schedule can be conflict serializable and still not recoverable, so a DBMS has to guarantee both.</figcaption></figure>

**Not recoverable:** $W_1(A)\; R_2(A)\; C_2\; \dots\; A_1$. $T_2$ committed after reading $T_1$'s write, and then $T_1$ aborted. $T_2$'s result cannot be undone.

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,627px)" class="dg" viewBox="0 0 560 215" role="img" aria-labelledby="db-norec-t"><title id="db-norec-t">T2 reads the uncommitted write of T1 and commits; then T1 aborts.</title><defs><marker id="ah-db-norec" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-db-norec-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-db-norec-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line" x1="78" y1="36" x2="78" y2="184" marker-end="url(#ah-db-norec)"/><text class="dg-t-strong" x="155" y="22" text-anchor="middle">T1</text><text class="dg-t-strong" x="293" y="22" text-anchor="middle">T2</text><rect class="dg-cell-b" x="90" y="38" width="130" height="31" rx="4"/><text class="dg-t-b" x="155" y="53.5" text-anchor="middle" style="font-size:13px">write A</text><rect class="dg-cell" x="228" y="74" width="130" height="31" rx="4"/><text x="293" y="89.5" text-anchor="middle" style="font-size:13px">read A</text><rect class="dg-cell" x="228" y="110" width="130" height="31" rx="4"/><text x="293" y="125.5" text-anchor="middle" style="font-size:13px">commit</text><rect class="dg-cell-b" x="90" y="146" width="130" height="31" rx="4"/><text class="dg-t-b" x="155" y="161.5" text-anchor="middle" style="font-size:13px">abort</text><text class="dg-t-muted" x="385" y="90" style="font-size:12.5px">reads uncommitted data</text><text class="dg-t-b" x="385" y="126" style="font-size:13px">too early to commit</text><text class="dg-t-b" x="385" y="162" style="font-size:13px">T2 cannot be undone</text><text class="dg-t-strong" x="280" y="200" text-anchor="middle" style="font-size:14px">fix: T2 must wait to commit until T1 has committed</text></svg><figcaption>Once T2 has committed, durability forbids undoing it, even though the value it read never officially existed.</figcaption></figure>

## 5. Isolation levels in SQL

Full serializability can be expensive, so SQL lets applications choose weaker levels:

| Isolation level | Dirty read | Unrepeatable read | Phantom |
|---|---|---|---|
| Read uncommitted | possible | possible | possible |
| Read committed | prevented | possible | possible |
| Repeatable read | prevented | prevented | possible |
| **Serializable** | prevented | prevented | prevented |

```sql
SET TRANSACTION ISOLATION LEVEL SERIALIZABLE;
BEGIN;
  UPDATE Account SET balance = balance - 500 WHERE id = 1;
  UPDATE Account SET balance = balance + 500 WHERE id = 2;
COMMIT;      -- or ROLLBACK;
```

Many databases default to **read committed**.

## Summary

- ACID: atomicity and durability come from recovery, isolation from concurrency control, consistency from correct transactions and constraints.
- Uncontrolled concurrency causes lost updates, dirty reads, unrepeatable reads and phantoms.
- Operations conflict if they are from different transactions, on the same item, and at least one writes.
- A schedule is conflict serializable iff its precedence graph is acyclic.
- Recoverable: commit after the transactions you read from. Cascadeless: read only committed data. Strict: also write only committed data.

## Check yourself

<details>
<summary>Is the schedule R1(A) W2(A) W1(A) conflict serializable?</summary>

$R_1(A)$ before $W_2(A)$ gives $T_1 \to T_2$; $W_2(A)$ before $W_1(A)$ gives $T_2 \to T_1$. There is a cycle, so no.
</details>

<details>
<summary>Which ACID property does the log help guarantee?</summary>

Atomicity (undo the changes of aborted transactions) and durability (redo the changes of committed ones after a crash).
</details>

<details>
<summary>What is a cascading rollback?</summary>

When one transaction aborts, every transaction that read its uncommitted data must also abort, and so on. Cascadeless schedules prevent it.
</details>
