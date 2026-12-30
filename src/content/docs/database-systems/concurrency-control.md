---
title: Concurrency Control
description: Shared and exclusive locks, two-phase locking and strict 2PL, deadlock handling with wait-die and wound-wait, timestamp ordering and the Thomas write rule, multiversion concurrency control, and lock granularity.
sidebar:
  label: "10. Concurrency control"
  order: 10
lesson:
  module: Transactions
  prerequisites:
    - label: Transactions
      link: /database-systems/transactions/
  outcomes:
    - Explain why two-phase locking guarantees conflict serializability
    - Compare basic, strict and rigorous 2PL
    - Apply the wait-die and wound-wait rules
    - Decide whether timestamp ordering allows a read or write
  keyIdea: >-
    Concurrency control enforces isolation. **Two-phase locking** (acquire all locks before releasing any) guarantees conflict serializability; holding exclusive locks until commit (**strict 2PL**) also prevents cascading rollbacks. **Timestamp** protocols order transactions by start time instead of locking, and **MVCC** lets readers see an old snapshot without blocking writers.
---

## 1. Locks

| Lock | Allows | Compatible with |
|---|---|---|
| **Shared (S)** | Reading | Other S locks |
| **Exclusive (X)** | Reading and writing | Nothing |

| Held \ Requested | S | X |
|---|---|---|
| **S** | grant | wait |
| **X** | wait | wait |

Locking alone does not guarantee serializability: a transaction that unlocks A, then later locks B, can let another transaction slip in between and see an inconsistent state.

## 2. Two-phase locking (2PL)

Each transaction has two phases:

1. **Growing phase:** it may acquire locks but not release any.
2. **Shrinking phase:** it may release locks but not acquire any.

The moment of its last lock acquisition is its **lock point**. **2PL guarantees conflict serializability**: transactions are equivalent to the serial order of their lock points.

| Variant | Rule | Gives |
|---|---|---|
| Basic 2PL | Two phases | Conflict serializability; cascading rollbacks still possible |
| **Strict 2PL** | Also hold all **X** locks until commit or abort | Serializable and **cascadeless** (and strict) schedules |
| Rigorous 2PL | Hold **all** locks until commit or abort | Transactions serialise in commit order |

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,717px)" class="dg" viewBox="0 0 640 245" role="img" aria-labelledby="db-2pl-t"><title id="db-2pl-t">Locks held over time in basic two-phase locking and strict two-phase locking.</title><defs><marker id="ah-db-2pl" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-db-2pl-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-db-2pl-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line" x1="40" y1="185" x2="295" y2="185" marker-end="url(#ah-db-2pl)"/><line class="dg-line" x1="40" y1="185" x2="40" y2="35" marker-end="url(#ah-db-2pl)"/><path class="dg-line-a" d="M40,185 H70 V155 H100 V125 H130 V95 H160 V65 H200 V65 H215 V95 H235 V125 H255 V155 H275 V185"/><line class="dg-line-b" x1="160" y1="50" x2="160" y2="185" stroke-dasharray="5 4"/><line class="dg-line" x1="365" y1="185" x2="620" y2="185" marker-end="url(#ah-db-2pl)"/><line class="dg-line" x1="365" y1="185" x2="365" y2="35" marker-end="url(#ah-db-2pl)"/><path class="dg-line-a" d="M365,185 H395 V155 H425 V125 H455 V95 H485 V65 H590 V65 H590 V185"/><line class="dg-line-b" x1="485" y1="50" x2="485" y2="185" stroke-dasharray="5 4"/><line class="dg-line" x1="275" y1="232" x2="275" y2="190" marker-end="url(#ah-db-2pl)"/><line class="dg-line" x1="590" y1="232" x2="590" y2="190" marker-end="url(#ah-db-2pl)"/><text class="dg-t-b" x="160" y="40" text-anchor="middle" style="font-size:13px">lock point</text><text class="dg-t-c" x="100" y="203" text-anchor="middle" style="font-size:13px">growing</text><text class="dg-t-strong" x="168" y="14" text-anchor="middle">basic 2PL</text><text class="dg-t-muted" x="308" y="172" text-anchor="end">time</text><text class="dg-t-b" x="485" y="40" text-anchor="middle" style="font-size:13px">lock point</text><text class="dg-t-c" x="425" y="203" text-anchor="middle" style="font-size:13px">growing</text><text class="dg-t-strong" x="493" y="14" text-anchor="middle">strict 2PL</text><text class="dg-t-muted" x="633" y="172" text-anchor="end">time</text><text class="dg-t-a" x="228" y="203" text-anchor="middle" style="font-size:13px">shrinking</text><text class="dg-t-a" x="545" y="203" text-anchor="middle" style="font-size:13px">hold X locks</text><text class="dg-t-muted" x="268" y="232" text-anchor="end">commit</text><text class="dg-t-muted" x="583" y="232" text-anchor="end">commit</text></svg><figcaption>The height of the line is the number of locks held. In basic 2PL, locks are released before commit, so others can read uncommitted data. Strict 2PL keeps the X locks until commit, which closes that gap.</figcaption></figure>

Strict 2PL is what most lock-based databases use.

**Lock conversion:** a transaction may **upgrade** S to X (only in the growing phase) or **downgrade** X to S (only in the shrinking phase).

**2PL does not prevent deadlocks.** $T_1$ locks A and wants B, while $T_2$ locks B and wants A.

## 3. Handling deadlocks

**Detection:** keep a **wait-for graph** ($T_i \to T_j$ when $T_i$ waits for a lock held by $T_j$). A cycle means deadlock: abort a victim, preferably the one that has done the least work.

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,627px)" class="dg" viewBox="0 0 560 205" role="img" aria-labelledby="db-waitfor-t"><title id="db-waitfor-t">T1 holds A and wants B; T2 holds B and wants A; the wait-for graph has a cycle.</title><defs><marker id="ah-db-waitfor" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-db-waitfor-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-db-waitfor-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line" x1="230" y1="50" x2="93" y2="50" marker-end="url(#ah-db-waitfor)"/><line class="dg-line" x1="90" y1="140" x2="227" y2="140" marker-end="url(#ah-db-waitfor)"/><line class="dg-line-b" x1="70" y1="73" x2="70" y2="120" marker-end="url(#ah-db-waitfor-b)" stroke-dasharray="5 4"/><line class="dg-line-b" x1="250" y1="117" x2="250" y2="70" marker-end="url(#ah-db-waitfor-b)" stroke-dasharray="5 4"/><path class="dg-line-b" d="M416.3,81.7 Q449,55 481.9,80.8" marker-end="url(#ah-db-waitfor-b)"/><path class="dg-line-b" d="M483.7,108.3 Q451,135 418.1,109.2" marker-end="url(#ah-db-waitfor-b)"/><circle class="dg-cell-a" cx="70" cy="50" r="21"/><text class="dg-t-a" x="70" y="50" text-anchor="middle">T1</text><circle class="dg-cell-c" cx="250" cy="140" r="21"/><text class="dg-t-c" x="250" y="140" text-anchor="middle">T2</text><rect class="dg-cell-b" x="232" y="32" width="36" height="36" rx="5"/><text class="dg-t-b" x="250" y="50" text-anchor="middle">A</text><rect class="dg-cell-b" x="52" y="122" width="36" height="36" rx="5"/><text class="dg-t-b" x="70" y="140" text-anchor="middle">B</text><text class="dg-t-muted" x="160" y="36" text-anchor="middle">held by</text><text class="dg-t-muted" x="160" y="156" text-anchor="middle">held by</text><text class="dg-t-b" x="62" y="96" text-anchor="end" style="font-size:13px">wants</text><text class="dg-t-b" x="260" y="96" style="font-size:13px">wants</text><circle class="dg-cell-a" cx="400" cy="95" r="21"/><text class="dg-t-a" x="400" y="95" text-anchor="middle">T1</text><circle class="dg-cell-c" cx="500" cy="95" r="21"/><text class="dg-t-c" x="500" y="95" text-anchor="middle">T2</text><text class="dg-t-strong" x="160" y="190" text-anchor="middle">locks</text><text class="dg-t-strong" x="450" y="190" text-anchor="middle">wait-for graph</text></svg><figcaption>Each transaction waits for a lock that the other will never release. In the wait-for graph this is a cycle, and the only way out is to abort one of them.</figcaption></figure>

**Prevention with timestamps.** Each transaction gets a timestamp when it starts: **older means smaller**. When $T_i$ requests a lock held by $T_j$:

| Scheme | If $T_i$ is older | If $T_i$ is younger |
|---|---|---|
| **Wait-die** (non-preemptive) | $T_i$ **waits** | $T_i$ **dies** (aborts, restarts later with the same timestamp) |
| **Wound-wait** (preemptive) | $T_i$ **wounds** $T_j$ ($T_j$ aborts) | $T_i$ **waits** |

In both, older transactions get priority, so no transaction starves: a restarted transaction keeps its original timestamp and eventually becomes the oldest.

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,717px)" class="dg" viewBox="0 0 640 270" role="img" aria-labelledby="db-waitdie-t"><title id="db-waitdie-t">Four cases of wait-die and wound-wait.</title><defs><marker id="ah-db-waitdie" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-db-waitdie-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-db-waitdie-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><text class="dg-t-strong" x="250" y="22" text-anchor="middle" style="font-size:13.5px">older T1 asks younger T2</text><text class="dg-t-strong" x="465" y="22" text-anchor="middle" style="font-size:13.5px">younger T2 asks older T1</text><text class="dg-t-strong" x="15" y="90">Wait-die</text><rect class="dg-cell-c" x="150" y="45" width="200" height="90" rx="5"/><text class="dg-t-c" x="250" y="77" text-anchor="middle">T1 waits</text><text class="dg-t-muted" x="250" y="105" text-anchor="middle" style="font-size:12px">the old one is patient</text><rect class="dg-cell-b" x="365" y="45" width="200" height="90" rx="5"/><text class="dg-t-b" x="465" y="77" text-anchor="middle">T2 dies</text><text class="dg-t-muted" x="465" y="105" text-anchor="middle" style="font-size:12px">aborts and retries later</text><text class="dg-t-strong" x="15" y="202">Wound-wait</text><rect class="dg-cell-b" x="150" y="157" width="200" height="90" rx="5"/><text class="dg-t-b" x="250" y="189" text-anchor="middle">T1 wounds T2</text><text class="dg-t-muted" x="250" y="217" text-anchor="middle" style="font-size:12px">T2 aborts, T1 gets the lock</text><rect class="dg-cell-c" x="365" y="157" width="200" height="90" rx="5"/><text class="dg-t-c" x="465" y="189" text-anchor="middle">T2 waits</text><text class="dg-t-muted" x="465" y="217" text-anchor="middle" style="font-size:12px">the young one is patient</text></svg><ul class="dg-legend"><li><span class="dg-swatch c"></span>waits</li><li><span class="dg-swatch b"></span>someone aborts</li></ul><figcaption>T1 started first, so it is older. In every aborting case the younger transaction is the one that restarts, and waiting always goes in one direction, so a cycle can never form.</figcaption></figure>

Memory aid: in **wait-die**, the old *wait* and the young *die*. In **wound-wait**, the old *wound* and the young *wait*.

**Timeouts:** a simpler approach is to abort any transaction that waits longer than some limit.

## 4. Timestamp ordering

Instead of locks, each transaction $T$ gets a timestamp $TS(T)$, and the protocol makes conflicting operations happen in timestamp order. Each data item $Q$ records:

- $\text{R-TS}(Q)$: the largest timestamp of any transaction that read $Q$
- $\text{W-TS}(Q)$: the largest timestamp of any transaction that wrote $Q$

**Rules:**

| $T$ wants to | Condition | Action |
|---|---|---|
| Read $Q$ | $TS(T) < \text{W-TS}(Q)$ (a younger transaction already wrote it) | **Reject**: roll back $T$ |
| Read $Q$ | otherwise | Allow; set $\text{R-TS}(Q) = \max(\text{R-TS}(Q), TS(T))$ |
| Write $Q$ | $TS(T) < \text{R-TS}(Q)$ (a younger transaction already read it) | **Reject**: roll back $T$ |
| Write $Q$ | $TS(T) < \text{W-TS}(Q)$ (a younger transaction already wrote it) | **Reject** (or **ignore** the write under the Thomas write rule) |
| Write $Q$ | otherwise | Allow; set $\text{W-TS}(Q) = TS(T)$ |

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,694px)" class="dg" viewBox="0 0 620 190" role="img" aria-labelledby="db-tso-t"><title id="db-tso-t">Timestamp ordering: T5 writes Q too late because T8 has already read it.</title><defs><marker id="ah-db-tso" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-db-tso-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-db-tso-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line" x1="30" y1="95" x2="595" y2="95" marker-end="url(#ah-db-tso)"/><line class="dg-line" x1="110" y1="70" x2="110" y2="95"/><line class="dg-line" x1="235" y1="70" x2="235" y2="95"/><line class="dg-line" x1="360" y1="70" x2="360" y2="95"/><line class="dg-line" x1="500" y1="70" x2="500" y2="95"/><path class="dg-line-b" d="M500,130 C480,165 380,165 362,130" marker-end="url(#ah-db-tso-b)"/><text class="dg-t-muted" x="590" y="114" text-anchor="middle">time</text><rect class="dg-cell" x="55" y="36" width="110" height="34" rx="5"/><text x="110" y="53" text-anchor="middle" style="font-size:13px">T5 starts</text><text class="dg-t-muted" x="110" y="114" text-anchor="middle" style="font-size:13px">TS = 5</text><rect class="dg-cell" x="180" y="36" width="110" height="34" rx="5"/><text x="235" y="53" text-anchor="middle" style="font-size:13px">T8 starts</text><text class="dg-t-muted" x="235" y="114" text-anchor="middle" style="font-size:13px">TS = 8</text><rect class="dg-cell-c" x="305" y="36" width="110" height="34" rx="5"/><text class="dg-t-c" x="360" y="53" text-anchor="middle" style="font-size:13px">T8 reads Q</text><text class="dg-t-c" x="360" y="114" text-anchor="middle" style="font-size:13px">R-TS(Q) = 8</text><rect class="dg-cell-b" x="445" y="36" width="110" height="34" rx="5"/><text class="dg-t-b" x="500" y="53" text-anchor="middle" style="font-size:13px">T5 writes Q</text><text class="dg-t-b" x="500" y="114" text-anchor="middle" style="font-size:13px">rejected</text><text class="dg-t-b" x="431" y="172" text-anchor="middle" style="font-size:13px">5 &lt; 8: this write should have come first</text></svg><figcaption>In timestamp order T5 comes before T8, so T8 should have seen the value written by T5. It has already read the old one, so the write is refused and T5 rolls back.</figcaption></figure>

Timestamp ordering is **deadlock-free** (nobody waits) but can cause many restarts. The **Thomas write rule** skips an outdated write instead of aborting, since a newer value would overwrite it anyway; it allows some view-serializable schedules that are not conflict serializable.

## 5. Multiversion concurrency control (MVCC)

Keep **several versions** of each item. A reader sees the latest version committed before it started (a **snapshot**), so **readers never block writers and writers never block readers**. Writers still conflict with each other.

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,694px)" class="dg" viewBox="0 0 620 205" role="img" aria-labelledby="db-mvcc-t"><title id="db-mvcc-t">Three versions of A; each reader sees the latest version committed before it started.</title><defs><marker id="ah-db-mvcc" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-db-mvcc-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-db-mvcc-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line" x1="20" y1="60" x2="600" y2="60" marker-end="url(#ah-db-mvcc)"/><line class="dg-line" x1="217" y1="58" x2="217" y2="80"/><line class="dg-line" x1="419" y1="58" x2="419" y2="80"/><line class="dg-line" x1="138" y1="115" x2="138" y2="62" marker-end="url(#ah-db-mvcc)"/><line class="dg-line" x1="328" y1="160" x2="328" y2="62" marker-end="url(#ah-db-mvcc)"/><text class="dg-t-muted" x="592" y="78" text-anchor="middle">time</text><rect class="dg-cell" x="40" y="26" width="175" height="32" rx="2"/><text x="127.5" y="42" text-anchor="middle" style="font-size:14px">A = 100</text><rect class="dg-cell-a" x="217" y="26" width="200" height="32" rx="2"/><text class="dg-t-a" x="317" y="42" text-anchor="middle" style="font-size:14px">A = 150</text><rect class="dg-cell" x="419" y="26" width="160" height="32" rx="2"/><text x="499" y="42" text-anchor="middle" style="font-size:14px">A = 90</text><text class="dg-t-muted" x="217" y="91" text-anchor="middle" style="font-size:12px">writer commits</text><text class="dg-t-muted" x="419" y="91" text-anchor="middle" style="font-size:12px">writer commits</text><rect class="dg-cell-c" x="130" y="115" width="330" height="32" rx="5"/><text class="dg-t-c" x="295" y="131" text-anchor="middle" style="font-size:13px">R1 runs: always reads 100</text><text class="dg-t-muted" x="122" y="131" text-anchor="end" style="font-size:12px">R1 starts</text><rect class="dg-cell-c" x="320" y="160" width="240" height="32" rx="5"/><text class="dg-t-c" x="440" y="176" text-anchor="middle" style="font-size:13px">R2 runs: always reads 150</text><text class="dg-t-muted" x="312" y="176" text-anchor="end" style="font-size:12px">R2 starts</text></svg><figcaption>Old versions are kept for readers that still need them. R1 goes on reading 100 even after a writer commits 150, so neither of them ever waits.</figcaption></figure>

PostgreSQL, Oracle and MySQL's InnoDB use MVCC. **Snapshot isolation** is fast but not quite serializable: it allows the *write skew* anomaly, where two transactions each read overlapping data and update different items based on it.

## 6. Lock granularity

Locks can be taken on a whole database, a table, a page or a single row. Coarse locks are cheap to manage but limit concurrency; fine locks allow more concurrency at more overhead.

**Multiple-granularity locking** adds **intention locks** (IS, IX, SIX) on ancestors: to lock a row in X mode, first take IX on the table, so another transaction that wants to lock the whole table can see the conflict immediately without checking every row.

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,672px)" class="dg" viewBox="0 0 600 260" role="img" aria-labelledby="db-gran-t"><title id="db-gran-t">To lock one row in X mode, take IX on the database, table and page first.</title><defs><marker id="ah-db-gran" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-db-gran-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-db-gran-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line-a" x1="270" y1="47" x2="170" y2="78"/><line class="dg-line" x1="270" y1="47" x2="390" y2="78"/><line class="dg-line" x1="170" y1="112" x2="90" y2="143"/><line class="dg-line-a" x1="170" y1="112" x2="250" y2="143"/><line class="dg-line" x1="250" y1="177" x2="180" y2="208"/><line class="dg-line-a" x1="250" y1="177" x2="320" y2="208"/><line class="dg-line" x1="485" y1="25" x2="485" y2="230" marker-end="url(#ah-db-gran)"/><rect class="dg-cell-a" x="222" y="13" width="96" height="34" rx="5"/><text class="dg-t-a" x="270" y="30" text-anchor="middle" style="font-size:14px">database</text><rect class="dg-cell-a" x="122" y="78" width="96" height="34" rx="5"/><text class="dg-t-a" x="170" y="95" text-anchor="middle" style="font-size:14px">Student</text><rect class="dg-cell" x="342" y="78" width="96" height="34" rx="5"/><text x="390" y="95" text-anchor="middle" style="font-size:14px">Course</text><rect class="dg-cell" x="42" y="143" width="96" height="34" rx="5"/><text x="90" y="160" text-anchor="middle" style="font-size:14px">page 1</text><rect class="dg-cell-a" x="202" y="143" width="96" height="34" rx="5"/><text class="dg-t-a" x="250" y="160" text-anchor="middle" style="font-size:14px">page 2</text><rect class="dg-cell" x="132" y="208" width="96" height="34" rx="5"/><text x="180" y="225" text-anchor="middle" style="font-size:14px">row 101</text><rect class="dg-cell-b" x="272" y="208" width="96" height="34" rx="5"/><text class="dg-t-b" x="320" y="225" text-anchor="middle" style="font-size:14px">row 102</text><text class="dg-t-a" x="510" y="30" text-anchor="middle" style="font-size:17px">IX</text><text class="dg-t-a" x="510" y="95" text-anchor="middle" style="font-size:17px">IX</text><text class="dg-t-a" x="510" y="160" text-anchor="middle" style="font-size:17px">IX</text><text class="dg-t-b" x="510" y="225" text-anchor="middle" style="font-size:17px">X</text><text class="dg-t-muted" x="535" y="128">top to</text><text class="dg-t-muted" x="535" y="146">bottom</text></svg><figcaption>Updating row 102 takes IX on each ancestor from the top down, then X on the row. Someone who wants to lock the whole Student table sees the IX there and waits, without checking any rows.</figcaption></figure>

## Summary

- S locks are shared for reading; X locks are exclusive for writing.
- 2PL (grow then shrink) guarantees conflict serializability; strict 2PL also holds X locks until commit, avoiding cascading rollbacks.
- 2PL can deadlock: detect with a wait-for graph, or prevent with wait-die or wound-wait, which favour older transactions.
- Timestamp ordering rejects operations that arrive "too late" in timestamp order; it never deadlocks.
- MVCC gives readers a snapshot, so reads and writes do not block each other.

## Check yourself

<details>
<summary>T1 has timestamp 10 and T2 has 20. T1 requests a lock held by T2. What happens under wait-die and under wound-wait?</summary>

T1 is older. Wait-die: T1 waits. Wound-wait: T1 wounds T2, which aborts.
</details>

<details>
<summary>Why does basic 2PL still allow cascading rollbacks?</summary>

A transaction can release an X lock in its shrinking phase before committing. Another transaction can then read the uncommitted value; if the first aborts, the second must too.
</details>

<details>
<summary>Under timestamp ordering, T with TS = 5 tries to write Q where R-TS(Q) = 8. What happens?</summary>

It is rejected and T rolls back: a younger transaction (timestamp 8) has already read the old value of Q.
</details>
