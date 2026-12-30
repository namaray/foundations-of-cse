---
title: NoSQL and Distributed Databases
description: Why NoSQL emerged, key-value, document, column-family and graph databases, the CAP theorem, BASE vs ACID, replication and sharding, and when to choose SQL or NoSQL.
sidebar:
  label: "12. NoSQL"
  order: 12
lesson:
  module: Transactions
  outcomes:
    - Name the four main families of NoSQL databases with an example of each
    - State the CAP theorem and what it means during a network partition
    - Compare ACID and BASE, and SQL and NoSQL, for a given application
  keyIdea: >-
    NoSQL databases trade some relational features (fixed schemas, joins, strict ACID) for easy horizontal scaling and flexible data models. The **CAP theorem** says that when the network partitions, a distributed system must choose between **consistency** and **availability**.
---

## 1. Why NoSQL?

From the 2000s, web companies needed to store huge, fast-changing data across thousands of cheap machines. Relational databases scale **vertically** (a bigger server) more easily than **horizontally** (more servers), and their fixed schemas made rapidly changing data awkward. **NoSQL** ("not only SQL") systems were built for horizontal scale and flexible schemas.

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,694px)" class="dg" viewBox="0 0 620 205" role="img" aria-labelledby="db-scale-t"><title id="db-scale-t">Vertical scaling makes one server bigger; horizontal scaling adds servers.</title><defs><marker id="ah-db-scale" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-db-scale-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-db-scale-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line" x1="82" y1="132" x2="118" y2="132" marker-end="url(#ah-db-scale)"/><line class="dg-line" x1="372" y1="132" x2="408" y2="132" marker-end="url(#ah-db-scale)"/><rect class="dg-cell-a" x="30" y="110" width="44" height="44" rx="5"/><rect class="dg-cell-a" x="125" y="50" width="104" height="104" rx="5"/><text class="dg-t-a" x="177" y="102" text-anchor="middle">bigger</text><rect class="dg-cell-c" x="320" y="110" width="44" height="44" rx="5"/><rect class="dg-cell-c" x="418" y="56" width="44" height="44" rx="5"/><rect class="dg-cell-c" x="418" y="110" width="44" height="44" rx="5"/><rect class="dg-cell-c" x="472" y="56" width="44" height="44" rx="5"/><rect class="dg-cell-c" x="472" y="110" width="44" height="44" rx="5"/><rect class="dg-cell-c" x="526" y="56" width="44" height="44" rx="5"/><rect class="dg-cell-c" x="526" y="110" width="44" height="44" rx="5"/><text class="dg-t-strong" x="130" y="20" text-anchor="middle" style="font-size:14px">vertical: one bigger server</text><text class="dg-t-strong" x="450" y="20" text-anchor="middle" style="font-size:14px">horizontal: more servers</text><text class="dg-t-muted" x="130" y="184" text-anchor="middle">simple, but there is a limit</text><text class="dg-t-muted" x="450" y="184" text-anchor="middle">no fixed limit, but data is spread out</text></svg><figcaption>Spreading data over many machines is what makes joins and strict transactions hard, and it is the reason NoSQL systems give some of them up.</figcaption></figure>

## 2. The four families

| Family | Data model | Good for | Examples |
|---|---|---|---|
| **Key-value** | A giant hash map: key → opaque value | Caches, sessions, shopping carts | Redis, Amazon DynamoDB |
| **Document** | Key → semi-structured document (JSON), queryable by field | Content, catalogues, user profiles | MongoDB, CouchDB |
| **Column-family** (wide-column) | Rows with flexible column groups, stored by column family | Huge write-heavy data, time series | Apache Cassandra, HBase |
| **Graph** | Nodes and edges with properties | Social networks, recommendations, fraud detection | Neo4j |

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,717px)" class="dg" viewBox="0 0 640 305" role="img" aria-labelledby="db-nosql4-t"><title id="db-nosql4-t">Key-value, document, column-family and graph data models.</title><defs><marker id="ah-db-nosql4" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-db-nosql4-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-db-nosql4-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><rect class="dg-cell-dim" x="10" y="10" width="305" height="138" rx="8"/><rect class="dg-cell-dim" x="325" y="10" width="305" height="138" rx="8"/><rect class="dg-cell-dim" x="10" y="158" width="305" height="138" rx="8"/><rect class="dg-cell-dim" x="325" y="158" width="305" height="138" rx="8"/><line class="dg-line" x1="125" y1="64" x2="163" y2="64" marker-end="url(#ah-db-nosql4)"/><line class="dg-line" x1="125" y1="106" x2="163" y2="106" marker-end="url(#ah-db-nosql4)"/><line class="dg-line" x1="395" y1="76" x2="420" y2="76" marker-end="url(#ah-db-nosql4)"/><line class="dg-line" x1="408.5" y1="238.9" x2="453.8" y2="217.4" marker-end="url(#ah-db-nosql4)"/><line class="dg-line" x1="504.6" y1="216.1" x2="554.5" y2="238.5" marker-end="url(#ah-db-nosql4)"/><text class="dg-t-strong" x="22" y="28" style="font-size:14px">key-value</text><text class="dg-t-strong" x="337" y="28" style="font-size:14px">document</text><text class="dg-t-strong" x="22" y="176" style="font-size:14px">column-family</text><text class="dg-t-strong" x="337" y="176" style="font-size:14px">graph</text><rect class="dg-cell-a" x="30" y="48" width="95" height="32" rx="5"/><text class="dg-t-a" x="77.5" y="64" text-anchor="middle" style="font-size:13px">cart:101</text><rect class="dg-cell" x="165" y="48" width="130" height="32" rx="5"/><text x="230" y="64" text-anchor="middle" style="font-size:13px">…bytes…</text><rect class="dg-cell-a" x="30" y="90" width="95" height="32" rx="5"/><text class="dg-t-a" x="77.5" y="106" text-anchor="middle" style="font-size:13px">session:7</text><rect class="dg-cell" x="165" y="90" width="130" height="32" rx="5"/><text x="230" y="106" text-anchor="middle" style="font-size:13px">…bytes…</text><rect class="dg-cell-a" x="345" y="60" width="50" height="32" rx="5"/><text class="dg-t-a" x="370" y="76" text-anchor="middle" style="font-size:13px">101</text><rect class="dg-cell" x="422" y="32" width="196" height="106" rx="5"/><text x="436" y="56" style="font-size:13px">name: Rina</text><text x="436" y="84" style="font-size:13px">dept: CSE</text><text x="436" y="112" style="font-size:13px">courses: [ C1, C2 ]</text><rect class="dg-cell-a" x="25" y="208" width="46" height="32" rx="5"/><text class="dg-t-a" x="48" y="224" text-anchor="middle" style="font-size:13px">101</text><rect class="dg-cell-c" x="80" y="208" width="68" height="32" rx="5"/><text class="dg-t-c" x="114" y="224" text-anchor="middle" style="font-size:13px">name</text><rect class="dg-cell-c" x="152" y="208" width="68" height="32" rx="5"/><text class="dg-t-c" x="186" y="224" text-anchor="middle" style="font-size:13px">dept</text><rect class="dg-cell-b" x="224" y="208" width="68" height="32" rx="5"/><text class="dg-t-b" x="258" y="224" text-anchor="middle" style="font-size:13px">email</text><rect class="dg-cell-a" x="25" y="250" width="46" height="32" rx="5"/><text class="dg-t-a" x="48" y="266" text-anchor="middle" style="font-size:13px">102</text><rect class="dg-cell-c" x="80" y="250" width="68" height="32" rx="5"/><text class="dg-t-c" x="114" y="266" text-anchor="middle" style="font-size:13px">name</text><rect class="dg-cell-b" x="152" y="250" width="68" height="32" rx="5"/><text class="dg-t-b" x="186" y="266" text-anchor="middle" style="font-size:13px">phone</text><circle class="dg-cell-a" cx="385" cy="250" r="26"/><text class="dg-t-a" x="385" y="250" text-anchor="middle" style="font-size:12.5px">Rina</text><circle class="dg-cell-a" cx="480" cy="205" r="26"/><text class="dg-t-a" x="480" y="205" text-anchor="middle" style="font-size:12.5px">Tanvir</text><circle class="dg-cell-a" cx="580" cy="250" r="26"/><text class="dg-t-a" x="580" y="250" text-anchor="middle" style="font-size:12.5px">Mitu</text><text class="dg-t-muted" x="480" y="272" text-anchor="middle" style="font-size:12.5px">friend of a friend</text></svg><figcaption>Key-value stores cannot look inside the value; document stores can. In a column-family store each row may have different columns. A graph stores the connections themselves.</figcaption></figure>

A document example:

```json
{
  "_id": 101,
  "name": "Rina",
  "dept": "CSE",
  "courses": [
    { "cid": "C1", "grade": "A" },
    { "cid": "C2", "grade": "B+" }
  ]
}
```

The enrolments are **embedded** in the student document, so reading a student needs no join, at the cost of duplicating data if courses are embedded in many places.

## 3. Replication and sharding

- **Replication:** keep copies of data on several machines, for availability and read throughput. Leader–follower (one node takes writes) or leaderless (any node takes writes).
- **Sharding (partitioning):** split the data across machines by key (for example, by hash of the user ID), so each machine stores and serves a fraction. This is what gives horizontal scaling.

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,694px)" class="dg" viewBox="0 0 620 215" role="img" aria-labelledby="db-shard-t"><title id="db-shard-t">Replication keeps the same data on every machine; sharding splits it.</title><defs><marker id="ah-db-shard" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-db-shard-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-db-shard-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><path class="dg-cell-a" d="M25,59 v82 a37.0,9 0 0 0 74,0 v-82 a37.0,9 0 0 0 -74,0 a37.0,9 0 0 0 74,0"/><path class="dg-cell-a" d="M345,59 v82 a37.0,9 0 0 0 74,0 v-82 a37.0,9 0 0 0 -74,0 a37.0,9 0 0 0 74,0"/><text class="dg-t-a" x="62" y="84" text-anchor="middle" style="font-size:12px">1–100</text><text class="dg-t-a" x="62" y="106" text-anchor="middle" style="font-size:12px">101–200</text><text class="dg-t-a" x="62" y="128" text-anchor="middle" style="font-size:12px">201–300</text><text class="dg-t-a" x="382" y="106" text-anchor="middle" style="font-size:12.5px">1–100</text><path class="dg-cell-a" d="M115,59 v82 a37.0,9 0 0 0 74,0 v-82 a37.0,9 0 0 0 -74,0 a37.0,9 0 0 0 74,0"/><path class="dg-cell-b" d="M435,59 v82 a37.0,9 0 0 0 74,0 v-82 a37.0,9 0 0 0 -74,0 a37.0,9 0 0 0 74,0"/><text class="dg-t-a" x="152" y="84" text-anchor="middle" style="font-size:12px">1–100</text><text class="dg-t-a" x="152" y="106" text-anchor="middle" style="font-size:12px">101–200</text><text class="dg-t-a" x="152" y="128" text-anchor="middle" style="font-size:12px">201–300</text><text class="dg-t-b" x="472" y="106" text-anchor="middle" style="font-size:12.5px">101–200</text><path class="dg-cell-a" d="M205,59 v82 a37.0,9 0 0 0 74,0 v-82 a37.0,9 0 0 0 -74,0 a37.0,9 0 0 0 74,0"/><path class="dg-cell-c" d="M525,59 v82 a37.0,9 0 0 0 74,0 v-82 a37.0,9 0 0 0 -74,0 a37.0,9 0 0 0 74,0"/><text class="dg-t-a" x="242" y="84" text-anchor="middle" style="font-size:12px">1–100</text><text class="dg-t-a" x="242" y="106" text-anchor="middle" style="font-size:12px">101–200</text><text class="dg-t-a" x="242" y="128" text-anchor="middle" style="font-size:12px">201–300</text><text class="dg-t-c" x="562" y="106" text-anchor="middle" style="font-size:12.5px">201–300</text><text class="dg-t-strong" x="152" y="24" text-anchor="middle" style="font-size:14px">replication: 3 full copies</text><text class="dg-t-strong" x="472" y="24" text-anchor="middle" style="font-size:14px">sharding: 3 different parts</text><text class="dg-t-muted" x="152" y="176" text-anchor="middle">survives failures, faster reads</text><text class="dg-t-muted" x="472" y="176" text-anchor="middle">more storage, faster writes</text><text class="dg-t-muted" x="310" y="203" text-anchor="middle" style="font-size:12px">numbers are user IDs</text></svg><figcaption>Real systems combine the two: the data is split into shards, and each shard is then replicated on several machines.</figcaption></figure>

## 4. The CAP theorem

A distributed data store can guarantee at most two of:

- **Consistency (C):** every read sees the most recent write (as if there were one copy).
- **Availability (A):** every request to a working node gets a response.
- **Partition tolerance (P):** the system keeps working even if network messages between nodes are lost.

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,627px)" class="dg" viewBox="0 0 560 260" role="img" aria-labelledby="db-cap-t"><title id="db-cap-t">CAP triangle with CP and AP systems on the sides that include partition tolerance.</title><defs><marker id="ah-db-cap" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-db-cap-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-db-cap-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line" x1="254.3" y1="62.3" x2="115.7" y2="182.7"/><line class="dg-line-a" x1="305.7" y1="62.3" x2="444.3" y2="182.7"/><line class="dg-line-b" x1="124" y1="205" x2="436" y2="205"/><circle class="dg-cell" cx="280" cy="40" r="30"/><text x="280" y="40" text-anchor="middle" style="font-size:19px">C</text><circle class="dg-cell" cx="90" cy="205" r="30"/><text x="90" y="205" text-anchor="middle" style="font-size:19px">A</text><circle class="dg-cell-c" cx="470" cy="205" r="30"/><text class="dg-t-c" x="470" y="205" text-anchor="middle" style="font-size:19px">P</text><text class="dg-t-a" x="395" y="108">CP: HBase</text><text class="dg-t-b" x="280" y="224" text-anchor="middle">AP: Cassandra, DynamoDB</text><text class="dg-t-muted" x="165" y="108" text-anchor="end">CA: one site only</text><text class="dg-t-muted" x="322" y="32">consistency</text><text class="dg-t-muted" x="90" y="248" text-anchor="middle">availability</text><text class="dg-t-muted" x="470" y="248" text-anchor="middle">partition tolerance</text></svg><figcaption>Each side of the triangle is a pair you can have together. A system spread over a network cannot avoid partitions, so the real choice is between the two sides that touch P.</figcaption></figure>

Network partitions **will** happen in real distributed systems, so the practical choice is **during a partition**:

- **CP:** refuse some requests to stay consistent (for example, HBase, or MongoDB with its default settings).
- **AP:** keep answering, possibly with stale data, and reconcile later (for example, Cassandra, DynamoDB).

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,694px)" class="dg" viewBox="0 0 620 250" role="img" aria-labelledby="db-partition-t"><title id="db-partition-t">During a partition, a CP system refuses a read and an AP system answers with old data.</title><defs><marker id="ah-db-partition" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-db-partition-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-db-partition-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line" x1="115" y1="72" x2="190" y2="72" stroke-dasharray="5 4"/><line class="dg-line" x1="235" y1="178" x2="235" y2="126" marker-end="url(#ah-db-partition)"/><line class="dg-line" x1="430" y1="72" x2="505" y2="72" stroke-dasharray="5 4"/><line class="dg-line" x1="550" y1="178" x2="550" y2="126" marker-end="url(#ah-db-partition)"/><text class="dg-t-strong" x="152" y="18" text-anchor="middle">CP choice</text><rect class="dg-cell-c" x="25" y="45" width="90" height="54" rx="5"/><text class="dg-t-c" x="70" y="72" text-anchor="middle">x = 2</text><rect class="dg-cell" x="190" y="45" width="90" height="54" rx="5"/><text x="235" y="72" text-anchor="middle">x = 1</text><text class="dg-t-b" x="152" y="72" text-anchor="middle" style="font-size:22px">✗</text><text class="dg-t-muted" x="70" y="114" text-anchor="middle">new value</text><text class="dg-t-muted" x="235" y="114" text-anchor="middle">old copy</text><text class="dg-t-strong" x="224" y="158" text-anchor="end" style="font-size:13px">read x</text><rect class="dg-cell-a" x="170" y="180" width="125" height="32" rx="5"/><text class="dg-t-a" x="232.5" y="196" text-anchor="middle" style="font-size:13px">refuses</text><text class="dg-t-muted" x="152" y="234" text-anchor="middle">consistent, not available</text><text class="dg-t-strong" x="467" y="18" text-anchor="middle">AP choice</text><rect class="dg-cell-c" x="340" y="45" width="90" height="54" rx="5"/><text class="dg-t-c" x="385" y="72" text-anchor="middle">x = 2</text><rect class="dg-cell" x="505" y="45" width="90" height="54" rx="5"/><text x="550" y="72" text-anchor="middle">x = 1</text><text class="dg-t-b" x="467" y="72" text-anchor="middle" style="font-size:22px">✗</text><text class="dg-t-muted" x="385" y="114" text-anchor="middle">new value</text><text class="dg-t-muted" x="550" y="114" text-anchor="middle">old copy</text><text class="dg-t-strong" x="539" y="158" text-anchor="end" style="font-size:13px">read x</text><rect class="dg-cell-b" x="485" y="180" width="125" height="32" rx="5"/><text class="dg-t-b" x="547.5" y="196" text-anchor="middle" style="font-size:13px">answers x = 1</text><text class="dg-t-muted" x="467" y="234" text-anchor="middle">available, but stale</text></svg><figcaption>The link between the nodes is broken, so the right-hand node missed the update x = 2. When a client asks it for x, it must either refuse or give an old answer.</figcaption></figure>

When there is no partition, a system can offer both consistency and availability; the trade-off then is between consistency and **latency** (the PACELC refinement).

## 5. ACID vs BASE

| ACID (traditional) | BASE (many NoSQL systems) |
|---|---|
| Atomic, consistent, isolated, durable | **B**asically **A**vailable, **S**oft state, **E**ventually consistent |
| Strong consistency on every transaction | Replicas may disagree briefly, but converge if updates stop (**eventual consistency**) |
| Easier to reason about | Easier to scale and keep available |

The line has blurred: many NoSQL systems now offer transactions, and "NewSQL" or distributed SQL systems (Google Spanner, CockroachDB) provide ACID at scale.

## 6. SQL or NoSQL?

| Choose relational (SQL) when | Choose NoSQL when |
|---|---|
| Data is structured with clear relationships | Data is semi-structured or its shape changes often |
| You need complex queries and joins | Access patterns are simple (by key) and known in advance |
| Strong consistency and transactions matter (banking, inventory) | Scale and availability matter more than immediate consistency |
| Data fits comfortably on one server or a few | You need to scale across many machines |

Many systems use both: a relational database for core records and a NoSQL store for caching, search or analytics (**polyglot persistence**).

## Summary

- NoSQL systems trade fixed schemas, joins and strict ACID for horizontal scaling and flexible models.
- Families: key-value, document, column-family and graph.
- Sharding splits data across machines; replication copies it.
- CAP: during a network partition, choose consistency (CP) or availability (AP).
- BASE systems are eventually consistent; ACID systems are strongly consistent.

## Check yourself

<details>
<summary>Which NoSQL family suits "friends of friends who like the same page"?</summary>

A graph database: the query is a short traversal over relationships, which graph databases store and follow directly.
</details>

<details>
<summary>Why can't a distributed database have all three CAP properties at once?</summary>

If the network splits, a node that cannot reach the others must either answer (staying available but possibly returning stale data) or refuse (staying consistent but unavailable). It cannot do both.
</details>

<details>
<summary>What does eventual consistency promise?</summary>

If no new updates are made, all replicas will eventually return the same, latest value. It does not promise that every read sees the newest write immediately.
</details>
