---
title: Trees
description: Equivalent definitions of a tree, rooted and m-ary trees with their counting formulas, spanning trees, Cayley's formula, and where trees appear in computing.
sidebar:
  label: "11. Trees"
  order: 11
lesson:
  module: Graphs and trees
  prerequisites:
    - label: Graph theory
      link: /discrete-mathematics/graph-theory/
  outcomes:
    - State and use the equivalent characterisations of a tree
    - Apply the formulas relating internal vertices, leaves and total vertices in full m-ary trees
    - Explain what a spanning tree is and count them for small graphs
  keyIdea: >-
    A **tree** is a connected graph with no cycles. That single idea forces everything else: exactly $n - 1$ edges, a unique path between any two vertices, and simple formulas linking leaves and internal nodes in $m$-ary trees.
---

Binary trees, BSTs and traversals as data structures are covered in [Data Structures: Trees](/data-structures/trees-and-bst/). This lesson covers the mathematical facts.

## 1. What makes a tree

For a graph $T$ with $n$ vertices, these statements are **equivalent**: any one implies all the others.

1. $T$ is connected and has no cycles.
2. There is exactly one simple path between any two vertices.
3. $T$ is connected and has exactly $n - 1$ edges.
4. $T$ has no cycles and has exactly $n - 1$ edges.
5. $T$ is connected, but removing any edge disconnects it (every edge is a bridge).
6. $T$ has no cycles, but adding any edge creates exactly one cycle.

A graph with no cycles that may be disconnected is a **forest**; each component is a tree. A forest with $n$ vertices and $c$ components has $n - c$ edges.

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,694px)" class="dg" viewBox="0 0 620 200" role="img" aria-labelledby="dm-istree-t"><title id="dm-istree-t">A tree, a graph with a cycle, and a forest.</title><defs><marker id="ah-dm-istree" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-dm-istree-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-dm-istree-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line" x1="92.6" y1="38.1" x2="57.4" y2="76.9"/><line class="dg-line" x1="107.4" y1="38.1" x2="142.6" y2="76.9"/><line class="dg-line" x1="45.1" y1="94.8" x2="24.9" y2="135.2"/><line class="dg-line" x1="54.9" y1="94.8" x2="75.1" y2="135.2"/><line class="dg-line" x1="150" y1="96" x2="150" y2="134"/><line class="dg-line-b" x1="302.6" y1="38.1" x2="267.4" y2="76.9"/><line class="dg-line-b" x1="317.4" y1="38.1" x2="352.6" y2="76.9"/><line class="dg-line-b" x1="271" y1="85" x2="349" y2="85"/><line class="dg-line" x1="255.1" y1="94.8" x2="234.9" y2="135.2"/><line class="dg-line" x1="264.9" y1="94.8" x2="285.1" y2="135.2"/><line class="dg-line" x1="360" y1="96" x2="360" y2="134"/><line class="dg-line" x1="532.4" y1="38.1" x2="567.6" y2="76.9"/><line class="dg-line" x1="470.1" y1="94.8" x2="449.9" y2="135.2"/><line class="dg-line" x1="479.9" y1="94.8" x2="500.1" y2="135.2"/><line class="dg-line" x1="575" y1="96" x2="575" y2="134"/><circle class="dg-cell" cx="100" cy="30" r="11"/><circle class="dg-cell" cx="50" cy="85" r="11"/><circle class="dg-cell" cx="150" cy="85" r="11"/><circle class="dg-cell" cx="20" cy="145" r="11"/><circle class="dg-cell" cx="80" cy="145" r="11"/><circle class="dg-cell" cx="150" cy="145" r="11"/><circle class="dg-cell-b" cx="310" cy="30" r="11"/><circle class="dg-cell-b" cx="260" cy="85" r="11"/><circle class="dg-cell-b" cx="360" cy="85" r="11"/><circle class="dg-cell" cx="230" cy="145" r="11"/><circle class="dg-cell" cx="290" cy="145" r="11"/><circle class="dg-cell" cx="360" cy="145" r="11"/><circle class="dg-cell" cx="525" cy="30" r="11"/><circle class="dg-cell" cx="475" cy="85" r="11"/><circle class="dg-cell" cx="575" cy="85" r="11"/><circle class="dg-cell" cx="445" cy="145" r="11"/><circle class="dg-cell" cx="505" cy="145" r="11"/><circle class="dg-cell" cx="575" cy="145" r="11"/><text class="dg-t-strong" x="92" y="172" text-anchor="middle">tree</text><text class="dg-t-muted" x="92" y="191" text-anchor="middle">6 vertices, 5 edges</text><text class="dg-t-strong" x="302" y="172" text-anchor="middle">not a tree</text><text class="dg-t-muted" x="302" y="191" text-anchor="middle">6 edges, one cycle</text><text class="dg-t-strong" x="517" y="172" text-anchor="middle">forest</text><text class="dg-t-muted" x="517" y="191" text-anchor="middle">6 − 2 = 4 edges, 2 trees</text></svg><figcaption>Adding any edge to the tree creates a cycle (middle), and removing any edge disconnects it (right).</figcaption></figure>

Every tree with at least 2 vertices has at least 2 **leaves** (vertices of degree 1).

## 2. Rooted trees

Choosing a **root** gives every edge a direction away from it, and the usual vocabulary: parent, child, sibling, ancestor, descendant, leaf, internal vertex, level (depth) and height.

An **$m$-ary tree** gives every internal vertex at most $m$ children; a **full** $m$-ary tree gives every internal vertex exactly $m$. Binary trees are the case $m = 2$.

### Counting formulas for full m-ary trees

Let $n$ be the number of vertices, $i$ the number of internal vertices and $l$ the number of leaves. Every vertex except the root is a child of exactly one internal vertex, so $n = mi + 1$. Combining with $n = i + l$:

| Given | Then |
|---|---|
| $i$ internal | $n = mi + 1$, $\quad l = (m - 1)i + 1$ |
| $l$ leaves | $n = \dfrac{ml - 1}{m - 1}$, $\quad i = \dfrac{l - 1}{m - 1}$ |
| $n$ vertices | $i = \dfrac{n - 1}{m}$, $\quad l = \dfrac{(m - 1)n + 1}{m}$ |

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,694px)" class="dg" viewBox="0 0 620 240" role="img" aria-labelledby="dm-mary-t"><title id="dm-mary-t">A full 3-ary tree of height 2 with 3 internal vertices and 7 leaves.</title><defs><marker id="ah-dm-mary" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-dm-mary-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-dm-mary-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line" x1="213.4" y1="43.1" x2="114.6" y2="106.9"/><line class="dg-line" x1="92.8" y1="126.9" x2="49.2" y2="183.1"/><line class="dg-line" x1="102" y1="130" x2="102" y2="180"/><line class="dg-line" x1="111.2" y1="126.9" x2="154.8" y2="183.1"/><line class="dg-line" x1="226" y1="50" x2="226" y2="100"/><line class="dg-line" x1="238.6" y1="43.1" x2="337.4" y2="106.9"/><line class="dg-line" x1="340.8" y1="126.9" x2="297.2" y2="183.1"/><line class="dg-line" x1="350" y1="130" x2="350" y2="180"/><line class="dg-line" x1="359.2" y1="126.9" x2="402.8" y2="183.1"/><circle class="dg-cell-c" cx="40" cy="195" r="15"/><circle class="dg-cell-c" cx="102" cy="195" r="15"/><circle class="dg-cell-c" cx="164" cy="195" r="15"/><circle class="dg-cell-a" cx="102" cy="115" r="15"/><circle class="dg-cell-c" cx="226" cy="115" r="15"/><circle class="dg-cell-c" cx="288" cy="195" r="15"/><circle class="dg-cell-c" cx="350" cy="195" r="15"/><circle class="dg-cell-c" cx="412" cy="195" r="15"/><circle class="dg-cell-a" cx="350" cy="115" r="15"/><circle class="dg-cell-a" cx="226" cy="35" r="15"/><text class="dg-t-muted" x="490" y="35">level 0 (root)</text><text class="dg-t-muted" x="490" y="115">level 1</text><text class="dg-t-muted" x="490" y="195">level 2</text><text class="dg-t-strong" x="230" y="228" text-anchor="middle">n = 3 · 3 + 1 = 10,   l = 2 · 3 + 1 = 7</text></svg><ul class="dg-legend"><li><span class="dg-swatch a"></span>internal vertex</li><li><span class="dg-swatch c"></span>leaf</li></ul><figcaption>A full 3-ary tree (m = 3) with i = 3 internal vertices. Every internal vertex has exactly 3 children, and the height is 2.</figcaption></figure>

**Example: a chain letter.** Each person who receives a letter sends it to 4 others, or to nobody. If 100 people receive it but do not send it on, how many people saw the letter in total? This is a full 4-ary tree with $l = 100$: $n = (4 \cdot 100 - 1)/3 = 133$. Those who sent it on: $i = 99/3 = 33$.

**Height.** An $m$-ary tree of height $h$ has at most $m^h$ leaves, so a tree with $l$ leaves has height at least $\lceil \log_m l \rceil$. This is the idea behind the [sorting lower bound](/algorithms/sorting/#5-why-n-log-n-is-the-limit).

## 3. Spanning trees

A **spanning tree** of a connected graph $G$ is a subgraph that is a tree and includes every vertex of $G$. Every connected graph has one: keep deleting an edge from some cycle until no cycles remain. DFS and BFS also produce spanning trees.

- A spanning tree of a graph with $n$ vertices has $n - 1$ edges.
- **Minimum spanning trees** (cheapest total weight) are found with Kruskal's and Prim's algorithms; see [Algorithms: MST](/algorithms/minimum-spanning-trees/).

**Cayley's formula.** The complete graph $K_n$ has $n^{n-2}$ spanning trees, which is also the number of labelled trees on $n$ vertices. For $K_4$: $4^2 = 16$.

**Example.** $C_n$ has $n$ spanning trees: remove any one of its $n$ edges.

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,717px)" class="dg" viewBox="0 0 640 145" role="img" aria-labelledby="dm-span-t"><title id="dm-span-t">The cycle C4 and its four spanning trees.</title><defs><marker id="ah-dm-span" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-dm-span-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-dm-span-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line" x1="35" y1="25" x2="80" y2="25"/><line class="dg-line" x1="90" y1="35" x2="90" y2="80"/><line class="dg-line" x1="80" y1="90" x2="35" y2="90"/><line class="dg-line" x1="25" y1="80" x2="25" y2="35"/><line class="dg-line" x1="173" y1="25" x2="218" y2="25" stroke-dasharray="5 4"/><line class="dg-line-a" x1="228" y1="35" x2="228" y2="80"/><line class="dg-line-a" x1="218" y1="90" x2="173" y2="90"/><line class="dg-line-a" x1="163" y1="80" x2="163" y2="35"/><line class="dg-line-a" x1="303" y1="25" x2="348" y2="25"/><line class="dg-line" x1="358" y1="35" x2="358" y2="80" stroke-dasharray="5 4"/><line class="dg-line-a" x1="348" y1="90" x2="303" y2="90"/><line class="dg-line-a" x1="293" y1="80" x2="293" y2="35"/><line class="dg-line-a" x1="433" y1="25" x2="478" y2="25"/><line class="dg-line-a" x1="488" y1="35" x2="488" y2="80"/><line class="dg-line" x1="478" y1="90" x2="433" y2="90" stroke-dasharray="5 4"/><line class="dg-line-a" x1="423" y1="80" x2="423" y2="35"/><line class="dg-line-a" x1="563" y1="25" x2="608" y2="25"/><line class="dg-line-a" x1="618" y1="35" x2="618" y2="80"/><line class="dg-line-a" x1="608" y1="90" x2="563" y2="90"/><line class="dg-line" x1="553" y1="80" x2="553" y2="35" stroke-dasharray="5 4"/><circle class="dg-cell" cx="25" cy="25" r="10"/><circle class="dg-cell" cx="90" cy="25" r="10"/><circle class="dg-cell" cx="90" cy="90" r="10"/><circle class="dg-cell" cx="25" cy="90" r="10"/><text class="dg-t-strong" x="57" y="125" text-anchor="middle">C₄</text><circle class="dg-cell" cx="163" cy="25" r="10"/><circle class="dg-cell" cx="228" cy="25" r="10"/><circle class="dg-cell" cx="228" cy="90" r="10"/><circle class="dg-cell" cx="163" cy="90" r="10"/><text class="dg-t-strong" x="195" y="125" text-anchor="middle">tree 1</text><circle class="dg-cell" cx="293" cy="25" r="10"/><circle class="dg-cell" cx="358" cy="25" r="10"/><circle class="dg-cell" cx="358" cy="90" r="10"/><circle class="dg-cell" cx="293" cy="90" r="10"/><text class="dg-t-strong" x="325" y="125" text-anchor="middle">tree 2</text><circle class="dg-cell" cx="423" cy="25" r="10"/><circle class="dg-cell" cx="488" cy="25" r="10"/><circle class="dg-cell" cx="488" cy="90" r="10"/><circle class="dg-cell" cx="423" cy="90" r="10"/><text class="dg-t-strong" x="455" y="125" text-anchor="middle">tree 3</text><circle class="dg-cell" cx="553" cy="25" r="10"/><circle class="dg-cell" cx="618" cy="25" r="10"/><circle class="dg-cell" cx="618" cy="90" r="10"/><circle class="dg-cell" cx="553" cy="90" r="10"/><text class="dg-t-strong" x="585" y="125" text-anchor="middle">tree 4</text></svg><figcaption>Each spanning tree of C₄ keeps 3 of the 4 edges (blue) and drops one (dashed), so there are 4.</figcaption></figure>

## 4. Trees in computing

- **Search trees** (BST, AVL, B-trees) organise data for fast lookup.
- **Decision trees** model algorithms and give lower bounds.
- **Prefix codes** such as Huffman codes are binary trees with characters at the leaves; see [Greedy algorithms: Huffman coding](/algorithms/greedy/#4-huffman-coding).
- **Expression trees**: internal vertices are operators, leaves are operands. Preorder gives prefix notation and postorder gives postfix.
<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,582px)" class="dg" viewBox="0 0 520 215" role="img" aria-labelledby="dm-expr-t"><title id="dm-expr-t">Expression tree for (a + b) times (c - d).</title><defs><marker id="ah-dm-expr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-dm-expr-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-dm-expr-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line" x1="124.3" y1="47.7" x2="81.7" y2="90.3"/><line class="dg-line" x1="61" y1="119.1" x2="43" y2="154.9"/><line class="dg-line" x1="77" y1="119.1" x2="95" y2="154.9"/><line class="dg-line" x1="149.7" y1="47.7" x2="192.3" y2="90.3"/><line class="dg-line" x1="197" y1="119.1" x2="179" y2="154.9"/><line class="dg-line" x1="213" y1="119.1" x2="231" y2="154.9"/><circle class="dg-cell" cx="35" cy="171" r="18"/><text x="35" y="171" text-anchor="middle">a</text><circle class="dg-cell" cx="103" cy="171" r="18"/><text x="103" y="171" text-anchor="middle">b</text><circle class="dg-cell-a" cx="69" cy="103" r="18"/><text class="dg-t-a" x="69" y="103" text-anchor="middle">+</text><circle class="dg-cell" cx="171" cy="171" r="18"/><text x="171" y="171" text-anchor="middle">c</text><circle class="dg-cell" cx="239" cy="171" r="18"/><text x="239" y="171" text-anchor="middle">d</text><circle class="dg-cell-a" cx="205" cy="103" r="18"/><text class="dg-t-a" x="205" y="103" text-anchor="middle">−</text><circle class="dg-cell-a" cx="137" cy="35" r="18"/><text class="dg-t-a" x="137" y="35" text-anchor="middle">×</text><text class="dg-t-muted" x="330" y="45">Infix</text><text class="dg-t-strong" x="330" y="66">(a + b) × (c − d)</text><text class="dg-t-muted" x="330" y="97">Prefix</text><text class="dg-t-strong" x="330" y="118">× + a b − c d</text><text class="dg-t-muted" x="330" y="149">Postfix</text><text class="dg-t-strong" x="330" y="170">a b + c d − ×</text></svg><figcaption>Operators are internal vertices and operands are leaves. No brackets are needed in prefix or postfix, because the order alone fixes the tree.</figcaption></figure>

- **Game trees** for minimax search; see the [minimax simulation](/artificial-intelligence/minimax-simulation/).

## Summary

- A tree is connected and acyclic; equivalently, it is connected with $n - 1$ edges, or has a unique path between any two vertices.
- In a full $m$-ary tree, $n = mi + 1$ and $l = (m - 1)i + 1$.
- A tree of height $h$ has at most $m^h$ leaves, so height is at least $\lceil \log_m l \rceil$.
- Every connected graph has a spanning tree; $K_n$ has $n^{n-2}$ of them.

## Check yourself

<details>
<summary>A full binary tree has 50 internal vertices. How many leaves and total vertices does it have?</summary>

$l = (2 - 1) \cdot 50 + 1 = 51$ leaves, and $n = 2 \cdot 50 + 1 = 101$ vertices.
</details>

<details>
<summary>A forest has 20 vertices and 16 edges. How many trees are in it?</summary>

A forest with $c$ components has $n - c$ edges, so $c = 20 - 16 = 4$.
</details>

<details>
<summary>Can a full 3-ary tree have exactly 100 vertices? What about 101?</summary>

A full 3-ary tree has $n = 3i + 1$, so $n - 1$ must be divisible by 3. For 100 vertices, $99 = 3 \cdot 33$, so yes: $i = 33$ internal vertices and $l = 67$ leaves. For 101 vertices, 100 is not divisible by 3, so no.
</details>
