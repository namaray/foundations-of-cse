---
title: Recovery
description: Failure types, log-based recovery, the write-ahead logging rule, deferred and immediate modification, undo and redo after a crash with a worked example, checkpoints, and an overview of ARIES and shadow paging.
sidebar:
  label: "11. Recovery"
  order: 11
lesson:
  module: Transactions
  prerequisites:
    - label: Transactions
      link: /database-systems/transactions/
  outcomes:
    - State the write-ahead logging rule and explain why it is needed
    - Decide which transactions to undo and which to redo after a crash
    - Explain how checkpoints shorten recovery
  keyIdea: >-
    The DBMS records every change in a **log** before applying it (**write-ahead logging**). After a crash, it **redoes** the changes of committed transactions and **undoes** those of uncommitted ones, giving atomicity and durability. **Checkpoints** limit how much of the log must be scanned.
---

## 1. Kinds of failure

| Failure | Example | What is lost |
|---|---|---|
| Transaction failure | Constraint violation, deadlock victim | That transaction's work; roll it back |
| **System crash** | Power cut, OS crash | Main memory (the buffer); disk survives |
| Disk failure | Head crash | Disk contents; restore from backup plus archived log |

Storage that survives crashes is **stable storage**, approximated by keeping copies on several disks.

The difficulty comes from **buffering**: changes are made in memory and written to disk later, so after a crash the disk may contain some uncommitted changes and miss some committed ones.

## 2. The log

The **log** is a sequential file on stable storage recording every action:

```text
<T1 start>
<T1, A, 1000, 500>       transaction, item, old value, new value
<T1, B, 2000, 2500>
<T1 commit>
```

**Write-ahead logging (WAL)** rules:

1. A log record describing a change must reach stable storage **before** the changed data page is written to disk. (So any change on disk can be undone.)
2. All of a transaction's log records, including `<T commit>`, must reach stable storage **before** the transaction is reported as committed. (So any committed change can be redone.)

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,694px)" class="dg" viewBox="0 0 620 260" role="img" aria-labelledby="db-wal-t"><title id="db-wal-t">Memory holds buffered pages and log; the log must reach disk before the page.</title><defs><marker id="ah-db-wal" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-db-wal-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-db-wal-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><rect class="dg-cell-a" x="15" y="35" width="590" height="85" rx="10"/><rect class="dg-cell" x="15" y="160" width="590" height="85" rx="10"/><line class="dg-line-b" x1="215" y1="101" x2="215" y2="178" marker-end="url(#ah-db-wal-b)"/><line class="dg-line" x1="465" y1="101" x2="465" y2="178" marker-end="url(#ah-db-wal)" stroke-dasharray="5 4"/><text class="dg-t-a" x="30" y="20" style="font-size:14px">memory (lost in a crash)</text><text class="dg-t-strong" x="30" y="145" style="font-size:14px">disk (survives)</text><rect class="dg-cell-b" x="130" y="55" width="170" height="46" rx="5"/><text class="dg-t-b" x="215" y="78" text-anchor="middle" style="font-size:13px">log: A, 1000 → 500</text><rect class="dg-cell-c" x="380" y="55" width="170" height="46" rx="5"/><text class="dg-t-c" x="465" y="78" text-anchor="middle" style="font-size:14px">page: A = 500</text><rect class="dg-cell-b" x="130" y="180" width="170" height="46" rx="5"/><text class="dg-t-b" x="215" y="203" text-anchor="middle" style="font-size:14px">log file</text><rect class="dg-cell-c" x="380" y="180" width="170" height="46" rx="5"/><text class="dg-t-c" x="465" y="203" text-anchor="middle" style="font-size:14px">data: A = 1000</text><text class="dg-t-b" x="226" y="145" style="font-size:14px">1. first</text><text class="dg-t-strong" x="476" y="145" style="font-size:14px">2. later</text></svg><figcaption>The page may be written at any convenient time, as long as its log record has gone first. Then the old value 1000 is always available if the change has to be undone.</figcaption></figure>

A transaction **is committed** at the moment its commit record is safely in the log.

## 3. Undo and redo

- **undo(T):** restore the **old values** of T's writes, scanning the log **backwards**.
- **redo(T):** reapply the **new values** of T's writes, scanning **forwards**.

Both are **idempotent**: doing them twice has the same effect as once, which matters if the system crashes again during recovery.

**After a crash**, scan the log:

| Log contains for T | Action |
|---|---|
| `<T start>` and `<T commit>` (or `<T abort>`) | **Redo** T |
| `<T start>` but no commit or abort | **Undo** T |

## 4. Two update strategies

- **Deferred modification:** a transaction's writes are held back until it commits, so the disk never contains uncommitted data. Recovery needs only **redo**; old values need not be logged.
- **Immediate modification:** changes may reach disk before commit. Recovery needs both **undo** and **redo**. This is what real systems do, because it lets the buffer manager write pages whenever it likes.

## 5. Worked example

The log on disk at the moment of a crash:

```text
<T1 start>
<T1, A, 100, 150>
<T2 start>
<T2, B, 200, 250>
<T1 commit>
<T3 start>
<T3, C, 300, 350>
<T2, D, 400, 450>
                    ← crash
```

- **T1** has start and commit → **redo**: A = 150.
- **T2** has start but no commit → **undo**, backwards: D = 400, then B = 200.
- **T3** has start but no commit → **undo**: C = 300.

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,694px)" class="dg" viewBox="0 0 620 215" role="img" aria-labelledby="db-crash-t"><title id="db-crash-t">Timelines of T1, T2 and T3 with a crash at the end.</title><defs><marker id="ah-db-crash" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-db-crash-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-db-crash-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line-b" x1="490" y1="20" x2="490" y2="172" stroke-dasharray="5 4"/><line class="dg-line" x1="60" y1="172" x2="600" y2="172" marker-end="url(#ah-db-crash)"/><text class="dg-t-b" x="490" y="188" text-anchor="middle">crash</text><text class="dg-t-strong" x="35" y="42" text-anchor="middle">T1</text><rect class="dg-cell-c" x="70" y="25" width="200" height="34" rx="3"/><text class="dg-t-c" x="170" y="42" text-anchor="middle" style="font-size:13px">A = 150</text><text class="dg-t-c" x="515" y="42">redo</text><text class="dg-t-c" x="280" y="42" style="font-size:13px">commit</text><text class="dg-t-strong" x="35" y="92" text-anchor="middle">T2</text><rect class="dg-cell-b" x="140" y="75" width="350" height="34" rx="3"/><text class="dg-t-b" x="315" y="92" text-anchor="middle" style="font-size:13px">B = 250, D = 450</text><text class="dg-t-b" x="515" y="92">undo</text><text class="dg-t-strong" x="35" y="142" text-anchor="middle">T3</text><rect class="dg-cell-b" x="330" y="125" width="160" height="34" rx="3"/><text class="dg-t-b" x="410" y="142" text-anchor="middle" style="font-size:13px">C = 350</text><text class="dg-t-b" x="515" y="142">undo</text><text class="dg-t-muted" x="585" y="188" text-anchor="middle">time</text></svg><figcaption>Draw a bar from start to commit. If the bar ends before the crash, redo it; if the crash cuts it off, undo it.</figcaption></figure>

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,627px)" class="dg" viewBox="0 0 560 325" role="img" aria-labelledby="db-scan-t"><title id="db-scan-t">The log with undo scanning upwards and redo scanning downwards.</title><defs><marker id="ah-db-scan" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-db-scan-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-db-scan-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line-b" x1="90" y1="280" x2="90" y2="22" marker-end="url(#ah-db-scan-b)"/><line class="dg-line" x1="470" y1="20" x2="470" y2="280" marker-end="url(#ah-db-scan)"/><rect class="dg-cell" x="190" y="15" width="180" height="30" rx="2"/><text x="280" y="30" text-anchor="middle" style="font-size:13px">T1 start</text><rect class="dg-cell-c" x="190" y="49" width="180" height="30" rx="2"/><text class="dg-t-c" x="280" y="64" text-anchor="middle" style="font-size:13px">T1, A, 100, 150</text><text class="dg-t-c" x="382" y="64" style="font-size:13px">A = 150</text><rect class="dg-cell" x="190" y="83" width="180" height="30" rx="2"/><text x="280" y="98" text-anchor="middle" style="font-size:13px">T2 start</text><rect class="dg-cell-b" x="190" y="117" width="180" height="30" rx="2"/><text class="dg-t-b" x="280" y="132" text-anchor="middle" style="font-size:13px">T2, B, 200, 250</text><text class="dg-t-b" x="178" y="132" text-anchor="end" style="font-size:13px">B = 200</text><rect class="dg-cell" x="190" y="151" width="180" height="30" rx="2"/><text x="280" y="166" text-anchor="middle" style="font-size:13px">T1 commit</text><rect class="dg-cell" x="190" y="185" width="180" height="30" rx="2"/><text x="280" y="200" text-anchor="middle" style="font-size:13px">T3 start</text><rect class="dg-cell-b" x="190" y="219" width="180" height="30" rx="2"/><text class="dg-t-b" x="280" y="234" text-anchor="middle" style="font-size:13px">T3, C, 300, 350</text><text class="dg-t-b" x="178" y="234" text-anchor="end" style="font-size:13px">C = 300</text><rect class="dg-cell-b" x="190" y="253" width="180" height="30" rx="2"/><text class="dg-t-b" x="280" y="268" text-anchor="middle" style="font-size:13px">T2, D, 400, 450</text><text class="dg-t-b" x="178" y="268" text-anchor="end" style="font-size:13px">D = 400</text><text class="dg-t-b" x="80" y="150" text-anchor="end">undo</text><text class="dg-t-c" x="480" y="150">redo</text><text class="dg-t-b" x="280" y="304" text-anchor="middle">crash</text></svg><figcaption>Undo reads upwards and restores old values of unfinished transactions: D, then C, then B. Redo reads downwards and reapplies new values of committed ones.</figcaption></figure>

Undo is done first, scanning backwards, then redo scanning forwards (modern systems redo first, then undo).

## 6. Checkpoints

Without help, recovery would scan the whole log from the beginning of time. A **checkpoint**:

1. Writes all log records in memory to stable storage.
2. Writes all modified (dirty) buffer pages to disk.
3. Writes a `<checkpoint L>` record, where L lists the transactions active at that moment.

After a crash, only transactions in L or started after the checkpoint need attention. Anything that committed before the checkpoint is already safely on disk.

**Example.** In the log `… <T1 commit> <checkpoint {T2}> <T3 start> … crash`: T1 needs nothing; T2 and T3 are examined as above.

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,694px)" class="dg" viewBox="0 0 620 215" role="img" aria-labelledby="db-ckpt-t"><title id="db-ckpt-t">Checkpoint: T1 finished before it, T2 spans it, T3 starts after it.</title><defs><marker id="ah-db-ckpt" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-db-ckpt-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-db-ckpt-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line-a" x1="250" y1="20" x2="250" y2="172" stroke-dasharray="5 4"/><line class="dg-line-b" x1="500" y1="20" x2="500" y2="172" stroke-dasharray="5 4"/><line class="dg-line" x1="60" y1="172" x2="610" y2="172" marker-end="url(#ah-db-ckpt)"/><text class="dg-t-a" x="250" y="188" text-anchor="middle">checkpoint {T2}</text><text class="dg-t-b" x="500" y="188" text-anchor="middle">crash</text><text class="dg-t-strong" x="35" y="42" text-anchor="middle">T1</text><rect class="dg-cell-dim" x="70" y="25" width="105" height="34" rx="3"/><text class="dg-t-muted" x="520" y="42">nothing</text><text class="dg-t-muted" x="183" y="42" style="font-size:12.5px">commit</text><text class="dg-t-strong" x="35" y="92" text-anchor="middle">T2</text><rect class="dg-cell-c" x="150" y="75" width="250" height="34" rx="3"/><text class="dg-t-c" x="520" y="92">redo</text><text class="dg-t-c" x="408" y="92" style="font-size:12.5px">commit</text><text class="dg-t-strong" x="35" y="142" text-anchor="middle">T3</text><rect class="dg-cell-b" x="310" y="125" width="190" height="34" rx="3"/><text class="dg-t-b" x="520" y="142">undo</text></svg><figcaption>Suppose T2 commits before the crash and T3 does not. T1 finished before the checkpoint, so its changes are already on disk and recovery ignores it.</figcaption></figure>

<details class="go-deeper">
<summary>Go deeper: ARIES and shadow paging</summary>

**ARIES**, used by most commercial systems, gives every log record a **log sequence number (LSN)** and stores in each page the LSN of the last change applied to it. Recovery has three passes:

1. **Analysis:** from the last checkpoint, work out which transactions were active and which pages were dirty.
2. **Redo:** **repeat history**, reapplying every logged change not yet on disk, including those of transactions that will be undone.
3. **Undo:** roll back the losers, writing **compensation log records** (CLRs) so that a crash during recovery never undoes the same work twice.

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,694px)" class="dg" viewBox="0 0 620 182" role="img" aria-labelledby="db-aries-t"><title id="db-aries-t">ARIES passes over the log: analysis forward, redo forward, undo backward.</title><defs><marker id="ah-db-aries" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-db-aries-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-db-aries-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line" x1="90" y1="18" x2="90" y2="58"/><line class="dg-line" x1="225" y1="18" x2="225" y2="58"/><line class="dg-line-a" x1="350" y1="18" x2="350" y2="58"/><line class="dg-line-b" x1="580" y1="18" x2="580" y2="58"/><line class="dg-line-a" x1="350" y1="85" x2="578" y2="85" marker-end="url(#ah-db-aries-a)"/><line class="dg-line" x1="225" y1="125" x2="578" y2="125" marker-end="url(#ah-db-aries)"/><line class="dg-line-b" x1="578" y1="165" x2="90" y2="165" marker-end="url(#ah-db-aries-b)"/><rect class="dg-cell" x="40" y="25" width="540" height="28" rx="2"/><text class="dg-t-muted" x="310" y="39" text-anchor="middle">log</text><text class="dg-t-muted" x="90" y="9" text-anchor="middle" style="font-size:12px">oldest unfinished start</text><text class="dg-t-muted" x="225" y="9" text-anchor="middle" style="font-size:12px">oldest unsaved change</text><text class="dg-t-a" x="350" y="9" text-anchor="middle" style="font-size:12.5px">checkpoint</text><text class="dg-t-b" x="572" y="9" text-anchor="middle" style="font-size:12.5px">crash</text><text class="dg-t-a" x="340" y="85" text-anchor="end" style="font-size:13px">1. analysis</text><text class="dg-t-muted" x="464" y="72" text-anchor="middle" style="font-size:12.5px">who was active?</text><text class="dg-t-strong" x="215" y="125" text-anchor="end" style="font-size:13px">2. redo</text><text class="dg-t-muted" x="401.5" y="112" text-anchor="middle" style="font-size:12.5px">repeat everything</text><text class="dg-t-b" x="330" y="152" text-anchor="middle" style="font-size:13px">3. undo: roll back the losers</text></svg><figcaption>Analysis starts at the last checkpoint. Redo starts at the oldest change that may not be on disk, and undo goes back to the first record of the oldest unfinished transaction.</figcaption></figure>

**Shadow paging** avoids a log: a transaction writes changed pages to new locations and, at commit, atomically switches a pointer from the old page table to the new one. It is simple but scatters data and makes concurrency hard, so it is rarely used for general databases (though the copy-on-write idea appears in file systems like ZFS).
</details>

## Summary

- A system crash loses memory but not disk; buffering means disk may hold uncommitted changes and miss committed ones.
- Write-ahead logging: log a change before writing its page, and log the commit before reporting success.
- After a crash, redo transactions with a commit record and undo those without one.
- Deferred modification needs only redo; immediate modification needs undo and redo.
- Checkpoints flush logs and dirty pages so recovery can start from the last checkpoint.

## Check yourself

<details>
<summary>Why must the log record be written before the data page?</summary>

If the page reached disk first and the system crashed before the log record did, there would be no record of the old value, so an uncommitted change could not be undone.
</details>

<details>
<summary>A log shows &lt;T start&gt;, &lt;T, X, 5, 9&gt; and then a crash. What happens to X?</summary>

T has no commit record, so it is undone: X is set back to 5.
</details>

<details>
<summary>Why must undo and redo be idempotent?</summary>

The system might crash again during recovery and restart it. Repeating an operation must not corrupt the data.
</details>
