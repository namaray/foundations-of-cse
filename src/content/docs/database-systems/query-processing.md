---
title: Query Processing and Optimization
description: The steps of query processing, cost of selection, join algorithms (nested loop, block nested loop, indexed, sort-merge, hash) with cost formulas, heuristic optimization rules, and cost-based plan choice.
sidebar:
  label: "8. Query processing"
  order: 8
lesson:
  module: Storage and queries
  prerequisites:
    - label: Indexing
      link: /database-systems/indexing/
  outcomes:
    - Describe how a SQL query becomes an execution plan
    - Compute block-transfer costs for nested-loop, block nested-loop and hash joins
    - Apply heuristic rules such as pushing selections down
  keyIdea: >-
    The same SQL query can be executed in many ways with costs differing by orders of magnitude. The optimizer rewrites the relational algebra (for example, **filtering early**) and estimates the cost of each plan, choosing join algorithms and join orders that minimise block transfers.
---

## 1. From SQL to a plan

1. **Parsing and translation:** check the syntax and names, and convert the query to relational algebra.
2. **Optimization:** generate equivalent plans and estimate their costs, using statistics such as table sizes and the number of distinct values.
3. **Evaluation:** run the chosen plan. Operators often **pipeline** results to the next operator without writing them to disk.

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,717px)" class="dg" viewBox="0 0 640 200" role="img" aria-labelledby="db-steps-t"><title id="db-steps-t">A query passes through the parser, optimizer and evaluation engine.</title><defs><marker id="ah-db-steps" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-db-steps-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-db-steps-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line" x1="36" y1="63" x2="83" y2="63" marker-end="url(#ah-db-steps)"/><line class="dg-line" x1="195" y1="63" x2="263" y2="63" marker-end="url(#ah-db-steps)"/><line class="dg-line" x1="375" y1="63" x2="443" y2="63" marker-end="url(#ah-db-steps)"/><line class="dg-line" x1="555" y1="63" x2="588" y2="63" marker-end="url(#ah-db-steps)"/><line class="dg-line-b" x1="320" y1="123" x2="320" y2="88" marker-end="url(#ah-db-steps-b)"/><line class="dg-line" x1="500" y1="123" x2="500" y2="88" marker-end="url(#ah-db-steps)"/><rect class="dg-cell-a" x="85" y="40" width="110" height="46" rx="5"/><text class="dg-t-a" x="140" y="63" text-anchor="middle">Parser</text><rect class="dg-cell-a" x="265" y="40" width="110" height="46" rx="5"/><text class="dg-t-a" x="320" y="63" text-anchor="middle">Optimizer</text><rect class="dg-cell-a" x="445" y="40" width="110" height="46" rx="5"/><text class="dg-t-a" x="500" y="63" text-anchor="middle">Evaluation</text><text class="dg-t-strong" x="4" y="63">SQL</text><text class="dg-t-strong" x="592" y="63" style="font-size:14px">result</text><text class="dg-t-muted" x="229" y="30" text-anchor="middle" style="font-size:12px">relational</text><text class="dg-t-muted" x="229" y="45" text-anchor="middle" style="font-size:12px">algebra</text><text class="dg-t-muted" x="409" y="45" text-anchor="middle" style="font-size:12px">plan</text><path class="dg-cell-b" d="M255,134 v40 a65.0,9 0 0 0 130,0 v-40 a65.0,9 0 0 0 -130,0 a65.0,9 0 0 0 130,0"/><text class="dg-t-b" x="320" y="160" text-anchor="middle" style="font-size:14px">statistics</text><path class="dg-cell-c" d="M435,134 v40 a65.0,9 0 0 0 130,0 v-40 a65.0,9 0 0 0 -130,0 a65.0,9 0 0 0 130,0"/><text class="dg-t-c" x="500" y="160" text-anchor="middle" style="font-size:13px">tables, indexes</text></svg><figcaption>You write what you want in SQL. The optimizer uses table statistics to decide how to get it, and only the last step touches the data.</figcaption></figure>

A **query plan** is a tree of relational algebra operators, each annotated with an algorithm (for example, "hash join" or "index scan").

## 2. Notation

- $b_r$, $b_s$: number of **blocks** in relations $r$ and $s$.
- $n_r$, $n_s$: number of **tuples** (rows).
- $M$: number of memory buffer blocks available.

Costs below count **block transfers**.

## 3. Selection

| Method | When | Cost (approximately) |
|---|---|---|
| Linear scan | Always works | $b_r$ (half on average for a unique key) |
| Binary search | File sorted on the attribute | $\lceil \log_2 b_r \rceil$ + matching blocks |
| Primary B+ tree index | Index on the sorted key | tree height + matching blocks |
| Secondary index | Index on an unsorted attribute | height + **one block per matching record** (can be worse than a scan if many match) |

## 4. Join algorithms

**Example sizes:** $r$ = Student, with $n_r = 5{,}000$ tuples in $b_r = 100$ blocks; $s$ = Enrolled, with $n_s = 20{,}000$ tuples in $b_s = 400$ blocks.

### Nested loop join

```text
for each tuple t_r in r:
    for each tuple t_s in s:
        if they match, output (t_r, t_s)
```

Worst case (one buffer block each): $n_r \cdot b_s + b_r$ transfers.

With Student outer: $5000 \times 400 + 100 = 2{,}000{,}100$.

### Block nested loop join

Loop over **blocks**, not tuples: for each block of $r$, scan $s$ once.

$$
\text{cost} = b_r \cdot b_s + b_r
$$

$100 \times 400 + 100 = 40{,}100$. With $M$ buffers, read $M - 2$ blocks of $r$ at a time: $\lceil b_r / (M-2) \rceil \cdot b_s + b_r$. If the smaller relation fits in memory entirely, the cost drops to $b_r + b_s = 500$.

**Rule:** put the **smaller** relation in the outer loop.

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,694px)" class="dg" viewBox="0 0 620 215" role="img" aria-labelledby="db-bnl-t"><title id="db-bnl-t">Block nested loop: every block of Student triggers a full scan of Enrolled.</title><defs><marker id="ah-db-bnl" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-db-bnl-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-db-bnl-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line-b" x1="125" y1="55" x2="288" y2="98" marker-end="url(#ah-db-bnl-b)"/><line class="dg-line" x1="125" y1="93" x2="288" y2="110" marker-end="url(#ah-db-bnl)"/><line class="dg-line" x1="125" y1="169" x2="288" y2="122" marker-end="url(#ah-db-bnl)"/><path class="dg-line-a" d="M292,142 H584" marker-end="url(#ah-db-bnl-a)"/><rect class="dg-cell-b" x="25" y="40" width="100" height="30" rx="2"/><text class="dg-t-b" x="75" y="55" text-anchor="middle" style="font-size:13px">block 1</text><rect class="dg-cell" x="25" y="78" width="100" height="30" rx="2"/><text x="75" y="93" text-anchor="middle" style="font-size:13px">block 2</text><rect class="dg-cell" x="25" y="116" width="100" height="30" rx="2"/><text x="75" y="131" text-anchor="middle" style="font-size:13px">…</text><rect class="dg-cell" x="25" y="154" width="100" height="30" rx="2"/><text x="75" y="169" text-anchor="middle" style="font-size:13px">block 100</text><rect class="dg-cell-a" x="290" y="90" width="56" height="40" rx="2"/><text class="dg-t-a" x="318" y="110" text-anchor="middle" style="font-size:14px">1</text><rect class="dg-cell-a" x="350" y="90" width="56" height="40" rx="2"/><text class="dg-t-a" x="378" y="110" text-anchor="middle" style="font-size:14px">2</text><rect class="dg-cell-a" x="410" y="90" width="56" height="40" rx="2"/><text class="dg-t-a" x="438" y="110" text-anchor="middle" style="font-size:14px">3</text><rect class="dg-cell-a" x="470" y="90" width="56" height="40" rx="2"/><text class="dg-t-a" x="498" y="110" text-anchor="middle" style="font-size:14px">…</text><rect class="dg-cell-a" x="530" y="90" width="56" height="40" rx="2"/><text class="dg-t-a" x="558" y="110" text-anchor="middle" style="font-size:14px">400</text><text class="dg-t-a" x="438" y="160" text-anchor="middle" style="font-size:13px">scan all 400 blocks, 100 times</text><text class="dg-t-strong" x="75" y="18" text-anchor="middle" style="font-size:14px">outer: Student</text><text class="dg-t-strong" x="438" y="70" text-anchor="middle" style="font-size:14px">inner: Enrolled</text><text class="dg-t-strong" x="438" y="196" text-anchor="middle" style="font-size:14px">100 × 400 + 100 = 40,100 transfers</text></svg><figcaption>Each outer block costs one full scan of the inner relation. Fewer outer blocks means fewer scans, which is why the smaller relation goes outside.</figcaption></figure>

### Indexed nested loop join

If $s$ has an index on the join attribute, look up the matches for each tuple of $r$: cost $\approx b_r + n_r \cdot c$, where $c$ is the cost of one index lookup. Good when $r$ is small.

### Sort-merge join

Sort both relations on the join attribute, then merge them in one pass, like the merge step of [merge sort](/algorithms/sorting/#2-merge-sort-always-n-log-n).

- If already sorted: $b_r + b_s$.
- Otherwise add the cost of external sorting, roughly $2b \log_{M-1}(b/M)$ transfers per relation.

Works for equijoins and natural joins; it also produces sorted output.

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,627px)" class="dg" viewBox="0 0 560 235" role="img" aria-labelledby="db-merge-t"><title id="db-merge-t">Sort-merge join: two pointers move down two sorted lists.</title><defs><marker id="ah-db-merge" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-db-merge-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-db-merge-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line" x1="220" y1="55" x2="340" y2="55"/><line class="dg-line" x1="220" y1="55" x2="340" y2="91"/><line class="dg-line-b" x1="220" y1="127" x2="340" y2="127"/><line class="dg-line-b" x1="95" y1="127" x2="137" y2="127" marker-end="url(#ah-db-merge-b)"/><line class="dg-line-b" x1="465" y1="127" x2="423" y2="127" marker-end="url(#ah-db-merge-b)"/><rect class="dg-cell-c" x="140" y="40" width="80" height="30" rx="2"/><text class="dg-t-c" x="180" y="55" text-anchor="middle">101</text><rect class="dg-cell-dim" x="140" y="76" width="80" height="30" rx="2"/><text x="180" y="91" text-anchor="middle">102</text><rect class="dg-cell-b" x="140" y="112" width="80" height="30" rx="2"/><text class="dg-t-b" x="180" y="127" text-anchor="middle">104</text><rect class="dg-cell" x="140" y="148" width="80" height="30" rx="2"/><text x="180" y="163" text-anchor="middle">106</text><rect class="dg-cell-c" x="340" y="40" width="80" height="30" rx="2"/><text class="dg-t-c" x="380" y="55" text-anchor="middle">101</text><rect class="dg-cell-c" x="340" y="76" width="80" height="30" rx="2"/><text class="dg-t-c" x="380" y="91" text-anchor="middle">101</text><rect class="dg-cell-b" x="340" y="112" width="80" height="30" rx="2"/><text class="dg-t-b" x="380" y="127" text-anchor="middle">104</text><rect class="dg-cell" x="340" y="148" width="80" height="30" rx="2"/><text x="380" y="163" text-anchor="middle">105</text><rect class="dg-cell" x="340" y="184" width="80" height="30" rx="2"/><text x="380" y="199" text-anchor="middle">106</text><text class="dg-t-b" x="90" y="127" text-anchor="end" style="font-size:14px">pointer</text><text class="dg-t-b" x="470" y="127" style="font-size:14px">pointer</text><text class="dg-t-strong" x="180" y="18" text-anchor="middle" style="font-size:14px">Student (sorted)</text><text class="dg-t-strong" x="380" y="18" text-anchor="middle" style="font-size:14px">Enrolled (sorted)</text></svg><ul class="dg-legend"><li><span class="dg-swatch c"></span>already joined</li><li><span class="dg-swatch dim"></span>no match, skipped</li><li><span class="dg-swatch b"></span>being compared now</li></ul><figcaption>Compare the two current values, output on a match, and otherwise advance the smaller one. The pointers only move down, so one pass over each relation is enough.</figcaption></figure>

### Hash join

1. **Partition** both relations with the same hash function on the join attribute, writing the partitions to disk.
2. For each partition $i$, build an in-memory hash table on $r_i$ and probe it with the tuples of $s_i$.

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,672px)" class="dg" viewBox="0 0 600 235" role="img" aria-labelledby="db-hashjoin-t"><title id="db-hashjoin-t">Hash join: both relations are partitioned with the same function, then matching partitions are joined.</title><defs><marker id="ah-db-hashjoin" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-db-hashjoin-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-db-hashjoin-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line-a" x1="95" y1="110" x2="188" y2="64" marker-end="url(#ah-db-hashjoin-a)"/><line class="dg-line-b" x1="505" y1="110" x2="412" y2="64" marker-end="url(#ah-db-hashjoin-b)"/><line class="dg-line" x1="260" y1="64" x2="340" y2="64"/><line class="dg-line-a" x1="95" y1="110" x2="188" y2="114" marker-end="url(#ah-db-hashjoin-a)"/><line class="dg-line-b" x1="505" y1="110" x2="412" y2="114" marker-end="url(#ah-db-hashjoin-b)"/><line class="dg-line" x1="260" y1="114" x2="340" y2="114"/><line class="dg-line-a" x1="95" y1="110" x2="188" y2="164" marker-end="url(#ah-db-hashjoin-a)"/><line class="dg-line-b" x1="505" y1="110" x2="412" y2="164" marker-end="url(#ah-db-hashjoin-b)"/><line class="dg-line" x1="260" y1="164" x2="340" y2="164"/><rect class="dg-cell-a" x="15" y="85" width="80" height="50" rx="5"/><text class="dg-t-a" x="55" y="110" text-anchor="middle">r</text><rect class="dg-cell-b" x="505" y="85" width="80" height="50" rx="5"/><text class="dg-t-b" x="545" y="110" text-anchor="middle">s</text><rect class="dg-cell-a" x="190" y="45" width="70" height="38" rx="5"/><text class="dg-t-a" x="225" y="64" text-anchor="middle">r₀</text><rect class="dg-cell-b" x="340" y="45" width="70" height="38" rx="5"/><text class="dg-t-b" x="375" y="64" text-anchor="middle">s₀</text><text class="dg-t-strong" x="300" y="52" text-anchor="middle" style="font-size:15px">⋈</text><rect class="dg-cell-a" x="190" y="95" width="70" height="38" rx="5"/><text class="dg-t-a" x="225" y="114" text-anchor="middle">r₁</text><rect class="dg-cell-b" x="340" y="95" width="70" height="38" rx="5"/><text class="dg-t-b" x="375" y="114" text-anchor="middle">s₁</text><text class="dg-t-strong" x="300" y="102" text-anchor="middle" style="font-size:15px">⋈</text><rect class="dg-cell-a" x="190" y="145" width="70" height="38" rx="5"/><text class="dg-t-a" x="225" y="164" text-anchor="middle">r₂</text><rect class="dg-cell-b" x="340" y="145" width="70" height="38" rx="5"/><text class="dg-t-b" x="375" y="164" text-anchor="middle">s₂</text><text class="dg-t-strong" x="300" y="152" text-anchor="middle" style="font-size:15px">⋈</text><text class="dg-t-a" x="125" y="60" text-anchor="middle" style="font-size:13px">h(sid)</text><text class="dg-t-b" x="478" y="60" text-anchor="middle" style="font-size:13px">h(sid)</text><text class="dg-t-muted" x="300" y="20" text-anchor="middle">equal sids get the same number</text><text class="dg-t-muted" x="300" y="214" text-anchor="middle">r₀ never needs to meet s₁ or s₂</text></svg><figcaption>Equal sids always hash to the same number, so each partition of r is joined only with its partner in s. Each small partition fits in memory.</figcaption></figure>

Matching tuples always land in partitions with the same number.

$$
\text{cost} \approx 3(b_r + b_s) = 3 \times 500 = 1{,}500
$$

(read and write both relations while partitioning, then read them again to join). Only for equijoins.

| Algorithm | Example cost | Needs |
|---|---|---|
| Nested loop | 2,000,100 | Nothing (works for any condition) |
| Block nested loop | 40,100 | Nothing |
| Indexed nested loop | depends | Index on the inner relation |
| Sort-merge | 500 + sorting | Equijoin |
| Hash join | 1,500 | Equijoin |

## 5. Heuristic optimization

Equivalence rules let the optimizer rewrite expressions without changing the result. The key heuristics:

1. **Push selections down:** filter as early as possible, so later operations handle fewer rows.
2. **Push projections down:** drop unneeded columns early.
3. **Turn a product plus selection into a join:** $\sigma_\theta(r \times s) = r \bowtie_\theta s$.
4. **Do the most selective joins first**, to keep intermediate results small.

**Example.** Names of CSE students enrolled in C1:

$$
\pi_{\text{name}}\big(\sigma_{\text{dept}='CSE' \,\land\, \text{cid}='C1'}(\text{Student} \bowtie \text{Enrolled})\big)
$$

is rewritten with the selections pushed down:

$$
\pi_{\text{name}}\big(\sigma_{\text{dept}='CSE'}(\text{Student}) \bowtie \sigma_{\text{cid}='C1'}(\text{Enrolled})\big)
$$

Now only CSE students and C1 enrolments are joined, not the whole tables.

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,717px)" class="dg" viewBox="0 0 640 330" role="img" aria-labelledby="db-push-t"><title id="db-push-t">Query tree before and after pushing the selections below the join.</title><defs><marker id="ah-db-push" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-db-push-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-db-push-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line" x1="145" y1="67" x2="145" y2="98"/><line class="dg-line" x1="145" y1="132" x2="145" y2="163"/><line class="dg-line" x1="145" y1="197" x2="75" y2="263"/><line class="dg-line" x1="145" y1="197" x2="215" y2="263"/><line class="dg-line" x1="480" y1="67" x2="480" y2="98"/><line class="dg-line" x1="480" y1="132" x2="405" y2="183"/><line class="dg-line" x1="480" y1="132" x2="555" y2="183"/><line class="dg-line" x1="405" y1="217" x2="405" y2="263"/><line class="dg-line" x1="555" y1="217" x2="555" y2="263"/><line class="dg-line-a" x1="284" y1="165" x2="330" y2="165" marker-end="url(#ah-db-push-a)"/><rect class="dg-cell" x="105" y="33" width="80" height="34" rx="5"/><text x="145" y="50" text-anchor="middle" style="font-size:13px">π name</text><rect class="dg-cell-b" x="30" y="98" width="230" height="34" rx="5"/><text class="dg-t-b" x="145" y="115" text-anchor="middle" style="font-size:13px">σ dept = &#x27;CSE&#x27; ∧ cid = &#x27;C1&#x27;</text><rect class="dg-cell" x="120" y="163" width="50" height="34" rx="5"/><text x="145" y="180" text-anchor="middle" style="font-size:13px">⋈</text><rect class="dg-cell-a" x="30" y="263" width="90" height="34" rx="5"/><text class="dg-t-a" x="75" y="280" text-anchor="middle" style="font-size:13px">Student</text><rect class="dg-cell-a" x="170" y="263" width="90" height="34" rx="5"/><text class="dg-t-a" x="215" y="280" text-anchor="middle" style="font-size:13px">Enrolled</text><rect class="dg-cell" x="440" y="33" width="80" height="34" rx="5"/><text x="480" y="50" text-anchor="middle" style="font-size:13px">π name</text><rect class="dg-cell" x="455" y="98" width="50" height="34" rx="5"/><text x="480" y="115" text-anchor="middle" style="font-size:13px">⋈</text><rect class="dg-cell-b" x="342" y="183" width="126" height="34" rx="5"/><text class="dg-t-b" x="405" y="200" text-anchor="middle" style="font-size:13px">σ dept = &#x27;CSE&#x27;</text><rect class="dg-cell-b" x="499" y="183" width="112" height="34" rx="5"/><text class="dg-t-b" x="555" y="200" text-anchor="middle" style="font-size:13px">σ cid = &#x27;C1&#x27;</text><rect class="dg-cell-a" x="360" y="263" width="90" height="34" rx="5"/><text class="dg-t-a" x="405" y="280" text-anchor="middle" style="font-size:13px">Student</text><rect class="dg-cell-a" x="510" y="263" width="90" height="34" rx="5"/><text class="dg-t-a" x="555" y="280" text-anchor="middle" style="font-size:13px">Enrolled</text><text class="dg-t-strong" x="145" y="18" text-anchor="middle" style="font-size:14px">as written: join, then filter</text><text class="dg-t-strong" x="480" y="18" text-anchor="middle" style="font-size:14px">optimized: filter, then join</text><text class="dg-t-muted" x="145" y="318" text-anchor="middle">joins 5,000 × 20,000 rows</text><text class="dg-t-muted" x="480" y="318" text-anchor="middle">joins only CSE rows with C1 rows</text></svg><figcaption>Data flows upwards from the tables. Moving the filters (amber) below the join gives the same answer, but the expensive operation in the middle receives far fewer rows.</figcaption></figure>

## 6. Cost-based optimization

For each candidate plan, the optimizer estimates the size of intermediate results using **catalog statistics**: row counts, block counts, numbers of distinct values, and histograms. For example, $\sigma_{A = v}(r)$ is estimated at $n_r / V(A, r)$ rows, where $V(A, r)$ is the number of distinct values of $A$.

Joining $k$ relations can be done in a huge number of orders, so optimizers use **dynamic programming** over subsets of relations (as in System R), usually considering only **left-deep** join trees.

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,627px)" class="dg" viewBox="0 0 560 230" role="img" aria-labelledby="db-leftdeep-t"><title id="db-leftdeep-t">A left-deep join tree and a bushy join tree over four relations.</title><defs><marker id="ah-db-leftdeep" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-db-leftdeep-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-db-leftdeep-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line" x1="147.8" y1="39.4" x2="121.2" y2="66.6"/><line class="dg-line" x1="99.7" y1="90.3" x2="78.3" y2="115.7"/><line class="dg-line" x1="60.2" y1="142" x2="47.8" y2="164"/><line class="dg-line" x1="75.8" y1="142" x2="88.2" y2="164"/><line class="dg-line" x1="120.3" y1="90.3" x2="141.7" y2="115.7"/><line class="dg-line" x1="170.2" y1="39.4" x2="196.8" y2="66.6"/><line class="dg-line" x1="408.7" y1="39.3" x2="371.3" y2="76.7"/><line class="dg-line" x1="352.8" y1="102.3" x2="337.2" y2="133.7"/><line class="dg-line" x1="367.2" y1="102.3" x2="382.8" y2="133.7"/><line class="dg-line" x1="431.3" y1="39.3" x2="468.7" y2="76.7"/><line class="dg-line" x1="472.8" y1="102.3" x2="457.2" y2="133.7"/><line class="dg-line" x1="487.2" y1="102.3" x2="502.8" y2="133.7"/><circle class="dg-cell-a" cx="40" cy="178" r="16"/><text class="dg-t-a" x="40" y="178" text-anchor="middle">r₁</text><circle class="dg-cell-a" cx="96" cy="178" r="16"/><text class="dg-t-a" x="96" y="178" text-anchor="middle">r₂</text><circle class="dg-cell" cx="68" cy="128" r="16"/><text x="68" y="128" text-anchor="middle">⋈</text><circle class="dg-cell-a" cx="152" cy="128" r="16"/><text class="dg-t-a" x="152" y="128" text-anchor="middle">r₃</text><circle class="dg-cell" cx="110" cy="78" r="16"/><text x="110" y="78" text-anchor="middle">⋈</text><circle class="dg-cell-a" cx="208" cy="78" r="16"/><text class="dg-t-a" x="208" y="78" text-anchor="middle">r₄</text><circle class="dg-cell" cx="159" cy="28" r="16"/><text x="159" y="28" text-anchor="middle">⋈</text><circle class="dg-cell-a" cx="330" cy="148" r="16"/><text class="dg-t-a" x="330" y="148" text-anchor="middle">r₁</text><circle class="dg-cell-a" cx="390" cy="148" r="16"/><text class="dg-t-a" x="390" y="148" text-anchor="middle">r₂</text><circle class="dg-cell" cx="360" cy="88" r="16"/><text x="360" y="88" text-anchor="middle">⋈</text><circle class="dg-cell-a" cx="450" cy="148" r="16"/><text class="dg-t-a" x="450" y="148" text-anchor="middle">r₃</text><circle class="dg-cell-a" cx="510" cy="148" r="16"/><text class="dg-t-a" x="510" y="148" text-anchor="middle">r₄</text><circle class="dg-cell" cx="480" cy="88" r="16"/><text x="480" y="88" text-anchor="middle">⋈</text><circle class="dg-cell" cx="420" cy="28" r="16"/><text x="420" y="28" text-anchor="middle">⋈</text><text class="dg-t-strong" x="125" y="215" text-anchor="middle">left-deep</text><text class="dg-t-strong" x="420" y="215" text-anchor="middle">bushy</text></svg><figcaption>In a left-deep tree the right-hand input of every join is a stored table, so results can be pipelined upwards and its index can be used. It also leaves far fewer orders to consider.</figcaption></figure>

You can see the chosen plan with `EXPLAIN` in most databases.

## Summary

- A query is parsed into relational algebra, optimized into a plan, then evaluated, often with pipelining.
- Block nested loop costs $b_r b_s + b_r$; put the smaller relation outside.
- Hash join costs about $3(b_r + b_s)$ and sort-merge $b_r + b_s$ plus sorting; both need equijoins.
- Heuristics: push selections and projections down, turn products into joins, join selective pairs first.
- Cost-based optimizers use statistics and dynamic programming to choose join orders.

## Check yourself

<details>
<summary>In a block nested loop join with b_r = 50 and b_s = 1000, which relation should be outer?</summary>

The smaller one, $r$: $50 \times 1000 + 50 = 50{,}050$. With $s$ outer: $1000 \times 50 + 1000 = 51{,}000$.
</details>

<details>
<summary>Why is pushing selections down usually a good idea?</summary>

It shrinks the inputs to expensive operations like joins, so fewer blocks are read and smaller intermediate results are produced.
</details>

<details>
<summary>Can a hash join evaluate R ⋈ S on R.a < S.b?</summary>

No. Hashing only groups equal values, so it works only for equality conditions. Use a nested-loop variant instead.
</details>
