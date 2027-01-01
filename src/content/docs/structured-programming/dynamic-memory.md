---
title: Dynamic Memory Allocation
description: Stack vs heap memory, malloc, calloc, realloc and free, dynamic arrays and 2-D arrays, building linked-list nodes, and common errors - leaks, dangling pointers, double free and buffer overruns.
sidebar:
  label: "7. Dynamic memory"
  order: 7
lesson:
  module: Data and memory
  prerequisites:
    - label: Pointers
      link: /structured-programming/pointers/
  outcomes:
    - Explain the difference between stack and heap allocation
    - Use malloc, calloc, realloc and free correctly
    - Allocate a dynamic array whose size is known only at run time
    - Recognise memory leaks, dangling pointers and double frees
  keyIdea: >-
    Local variables live on the **stack** and disappear when their function returns. Memory from **malloc** and friends lives on the **heap** until you call **free**. Every allocation must be checked for NULL and freed exactly once.
---

## 1. Stack vs heap

| | Stack | Heap |
|---|---|---|
| Holds | Local variables, parameters, return addresses | Memory requested with `malloc`, `calloc`, `realloc` |
| Size decided | At compile time | At **run time** |
| Lifetime | Until the function returns | Until `free` is called |
| Managed by | Automatically | **The programmer** |
| Speed | Very fast | Slower |
| Typical size limit | Small (a few MB) | Large (most of RAM) |

Use the heap when the amount of data isn't known in advance, when data must outlive the function that creates it, or when it is too big for the stack.

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,672px)" class="dg" viewBox="0 0 600 275" role="img" aria-labelledby="spl-layout-t"><title id="spl-layout-t">Memory of a running program: code, globals, heap growing up, stack growing down.</title><defs><marker id="ah-spl-layout" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-spl-layout-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-spl-layout-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><rect class="dg-cell-a" x="170" y="12" width="190" height="50" rx="0"/><rect class="dg-cell-dim" x="170" y="62" width="190" height="88" rx="0"/><rect class="dg-cell-b" x="170" y="150" width="190" height="50" rx="0"/><rect class="dg-cell-c" x="170" y="200" width="190" height="32" rx="0"/><rect class="dg-cell" x="170" y="232" width="190" height="32" rx="0"/><line class="dg-line-a" x1="235" y1="62" x2="235" y2="94" marker-end="url(#ah-spl-layout-a)"/><line class="dg-line-b" x1="295" y1="150" x2="295" y2="118" marker-end="url(#ah-spl-layout-b)"/><text class="dg-t-a" x="265" y="37" text-anchor="middle">stack</text><text class="dg-t-muted" x="376" y="37" style="font-size:13px">local variables, parameters</text><text class="dg-t-b" x="265" y="175" text-anchor="middle">heap</text><text class="dg-t-muted" x="376" y="175" style="font-size:13px">malloc, calloc, realloc</text><text class="dg-t-c" x="265" y="216" text-anchor="middle">globals and statics</text><text class="dg-t-muted" x="376" y="216" style="font-size:13px">exist for the whole run</text><text class="dg-t-strong" x="265" y="248" text-anchor="middle">program code</text><text class="dg-t-muted" x="376" y="248" style="font-size:13px">your compiled functions</text><text class="dg-t-muted" x="376" y="106" style="font-size:13px">free space between them</text><text class="dg-t-muted" x="156" y="20" text-anchor="end" style="font-size:12.5px">high addresses</text><text class="dg-t-muted" x="156" y="256" text-anchor="end" style="font-size:12.5px">low addresses</text></svg><figcaption>The usual layout of a running program. The stack grows with each function call and shrinks on each return. The heap grows only when you ask for memory.</figcaption></figure>

**An everyday picture:** the stack is a pile of plates, where the last one added is the first one removed. The heap is a storage room: you ask for a space, get its number, and must hand it back yourself.

## 2. The four functions

All are declared in `<stdlib.h>`.

| Function | Does | Initial contents |
|---|---|---|
| `malloc(bytes)` | Allocates a block of `bytes` bytes | **Garbage** |
| `calloc(n, size)` | Allocates `n` elements of `size` bytes | **All zero** |
| `realloc(ptr, new_bytes)` | Resizes a block, possibly moving it; keeps the old contents | New part is garbage |
| `free(ptr)` | Releases the block | — |

They return `void *` (which converts to any pointer type in C) or **NULL** if there is not enough memory.

```c
int n;
scanf("%d", &n);

int *arr = malloc(n * sizeof(int));     // room for n ints
if (arr == NULL) {
    printf("Out of memory\n");
    return 1;
}

for (int i = 0; i < n; i++)
    arr[i] = i * i;                     // use it like an ordinary array

free(arr);                              // give it back
arr = NULL;                             // avoid a dangling pointer
```

Always write `n * sizeof(int)`, never a hard-coded `4`, so the code works on any machine.

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,694px)" class="dg" viewBox="0 0 620 245" role="img" aria-labelledby="spl-malloc-t"><title id="spl-malloc-t">arr on the stack points to a block on the heap; after free the block is gone but arr still holds the address.</title><defs><marker id="ah-spl-malloc" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-spl-malloc-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-spl-malloc-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line-a" x1="140" y1="53" x2="278" y2="53" marker-end="url(#ah-spl-malloc-a)"/><line class="dg-line-a" x1="140" y1="123" x2="278" y2="123" marker-end="url(#ah-spl-malloc-a)"/><line class="dg-line-b" x1="140" y1="193" x2="278" y2="193" marker-end="url(#ah-spl-malloc-b)" stroke-dasharray="5 4"/><text class="dg-t-a" x="100" y="14" text-anchor="middle" style="font-size:14px">stack</text><text class="dg-t-b" x="400" y="14" text-anchor="middle" style="font-size:14px">heap</text><rect class="dg-cell-a" x="60" y="34" width="80" height="38" rx="3"/><text class="dg-t-a" x="100" y="53" text-anchor="middle">5000</text><text class="dg-t-strong" x="48" y="53" text-anchor="end" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">arr</text><rect class="dg-cell" x="280" y="34" width="58" height="38" rx="0"/><text x="309" y="53" text-anchor="middle">?</text><rect class="dg-cell" x="338" y="34" width="58" height="38" rx="0"/><text x="367" y="53" text-anchor="middle">?</text><rect class="dg-cell" x="396" y="34" width="58" height="38" rx="0"/><text x="425" y="53" text-anchor="middle">?</text><rect class="dg-cell" x="454" y="34" width="58" height="38" rx="0"/><text x="483" y="53" text-anchor="middle">?</text><text class="dg-t-muted" x="524" y="53" style="font-size:13px">after malloc</text><rect class="dg-cell-a" x="60" y="104" width="80" height="38" rx="3"/><text class="dg-t-a" x="100" y="123" text-anchor="middle">5000</text><text class="dg-t-strong" x="48" y="123" text-anchor="end" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">arr</text><rect class="dg-cell-c" x="280" y="104" width="58" height="38" rx="0"/><text class="dg-t-c" x="309" y="123" text-anchor="middle">0</text><rect class="dg-cell-c" x="338" y="104" width="58" height="38" rx="0"/><text class="dg-t-c" x="367" y="123" text-anchor="middle">1</text><rect class="dg-cell-c" x="396" y="104" width="58" height="38" rx="0"/><text class="dg-t-c" x="425" y="123" text-anchor="middle">4</text><rect class="dg-cell-c" x="454" y="104" width="58" height="38" rx="0"/><text class="dg-t-c" x="483" y="123" text-anchor="middle">9</text><text class="dg-t-muted" x="524" y="123" style="font-size:13px">after the loop</text><rect class="dg-cell-b" x="60" y="174" width="80" height="38" rx="3"/><text class="dg-t-b" x="100" y="193" text-anchor="middle">5000</text><text class="dg-t-strong" x="48" y="193" text-anchor="end" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">arr</text><rect class="dg-cell-dim" x="280" y="174" width="58" height="38" rx="0"/><rect class="dg-cell-dim" x="338" y="174" width="58" height="38" rx="0"/><rect class="dg-cell-dim" x="396" y="174" width="58" height="38" rx="0"/><rect class="dg-cell-dim" x="454" y="174" width="58" height="38" rx="0"/><text class="dg-t-muted" x="524" y="193" style="font-size:13px">after free</text><text class="dg-t-b" x="209" y="182" text-anchor="middle" style="font-size:12.5px">dangling</text></svg><figcaption>The program above with n = 4. malloc gives a block full of garbage, the loop fills it, and free returns it. Notice that arr itself is the same in all three rows.</figcaption></figure>

**Read the `malloc` line in three parts:** `n * sizeof(int)` is how many bytes you want; `malloc` finds a free block that size and returns its address; `arr`, an ordinary local variable, stores that address. The heap block itself has no name, so that address is the only way to reach it.

**`free(arr)` does not change `arr`.** The variable still holds the old address, which is now invalid. Setting it to `NULL` makes later mistakes easy to catch, and `free(NULL)` is harmless.

### Growing an array with realloc

```c
int *tmp = realloc(arr, 2 * n * sizeof(int));
if (tmp != NULL) {
    arr = tmp;                          // use the (possibly moved) block
    n = 2 * n;
}                                       // on failure, arr is still valid
```

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,672px)" class="dg" viewBox="0 0 600 205" role="img" aria-labelledby="spl-realloc-t"><title id="spl-realloc-t">realloc finds no room after the block, so it copies the data to a larger block elsewhere.</title><defs><marker id="ah-spl-realloc" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-spl-realloc-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-spl-realloc-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line-a" x1="160" y1="70" x2="372" y2="121" marker-end="url(#ah-spl-realloc-a)"/><text class="dg-t-strong" x="12" y="50" style="font-size:14px">before</text><text class="dg-t-strong" x="12" y="142" style="font-size:14px">after</text><rect class="dg-cell-a" x="85" y="32" width="36" height="36" rx="0"/><text class="dg-t-a" x="103" y="50" text-anchor="middle">0</text><rect class="dg-cell-a" x="121" y="32" width="36" height="36" rx="0"/><text class="dg-t-a" x="139" y="50" text-anchor="middle">1</text><rect class="dg-cell-a" x="157" y="32" width="36" height="36" rx="0"/><text class="dg-t-a" x="175" y="50" text-anchor="middle">4</text><rect class="dg-cell-a" x="193" y="32" width="36" height="36" rx="0"/><text class="dg-t-a" x="211" y="50" text-anchor="middle">9</text><rect class="dg-cell" x="229" y="32" width="76" height="36" rx="0"/><text x="267" y="50" text-anchor="middle" style="font-size:13px">in use</text><rect class="dg-cell-dim" x="305" y="32" width="288" height="36" rx="0"/><text class="dg-t-muted" x="449" y="50" text-anchor="middle">free</text><rect class="dg-cell-dim" x="85" y="124" width="144" height="36" rx="0"/><text class="dg-t-muted" x="157" y="142" text-anchor="middle">freed</text><rect class="dg-cell" x="229" y="124" width="76" height="36" rx="0"/><text x="267" y="142" text-anchor="middle" style="font-size:13px">in use</text><rect class="dg-cell-c" x="305" y="124" width="36" height="36" rx="0"/><text class="dg-t-c" x="323" y="142" text-anchor="middle">0</text><rect class="dg-cell-c" x="341" y="124" width="36" height="36" rx="0"/><text class="dg-t-c" x="359" y="142" text-anchor="middle">1</text><rect class="dg-cell-c" x="377" y="124" width="36" height="36" rx="0"/><text class="dg-t-c" x="395" y="142" text-anchor="middle">4</text><rect class="dg-cell-c" x="413" y="124" width="36" height="36" rx="0"/><text class="dg-t-c" x="431" y="142" text-anchor="middle">9</text><rect class="dg-cell-b" x="449" y="124" width="36" height="36" rx="0"/><text class="dg-t-b" x="467" y="142" text-anchor="middle">?</text><rect class="dg-cell-b" x="485" y="124" width="36" height="36" rx="0"/><text class="dg-t-b" x="503" y="142" text-anchor="middle">?</text><rect class="dg-cell-b" x="521" y="124" width="36" height="36" rx="0"/><text class="dg-t-b" x="539" y="142" text-anchor="middle">?</text><rect class="dg-cell-b" x="557" y="124" width="36" height="36" rx="0"/><text class="dg-t-b" x="575" y="142" text-anchor="middle">?</text><text class="dg-t-a" x="215" y="104" text-anchor="end" style="font-size:13px">copied</text><text class="dg-t-muted" x="449" y="180" text-anchor="middle">new address, twice the size</text></svg><figcaption>The block cannot grow where it is, because the memory after it is in use. realloc copies the old values and returns the new address. The added half holds garbage.</figcaption></figure>

Assigning `arr = realloc(arr, …)` directly loses the original block if `realloc` fails and returns NULL: a leak.

The block moves when there is no free space right after it. `realloc` then finds a bigger place, copies the data and frees the old block. Any other pointer into the old block becomes dangling.

## 3. Dynamic 2-D arrays

An array of row pointers, each pointing to its own row:

```c
int **m = malloc(rows * sizeof(int *));
for (int i = 0; i < rows; i++)
    m[i] = malloc(cols * sizeof(int));

m[1][2] = 7;                            // ordinary indexing works

for (int i = 0; i < rows; i++)          // free in reverse order of allocation
    free(m[i]);
free(m);
```

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,627px)" class="dg" viewBox="0 0 560 215" role="img" aria-labelledby="spl-dyn2d-t"><title id="spl-dyn2d-t">m points to an array of row pointers, each pointing to a row of ints.</title><defs><marker id="ah-spl-dyn2d" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-spl-dyn2d-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-spl-dyn2d-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><path class="dg-line-b" d="M50,117 H110 V37 H148" marker-end="url(#ah-spl-dyn2d-b)"/><line class="dg-line-a" x1="182" y1="37" x2="308" y2="37" marker-end="url(#ah-spl-dyn2d-a)"/><line class="dg-line-a" x1="182" y1="99" x2="308" y2="99" marker-end="url(#ah-spl-dyn2d-a)"/><line class="dg-line-a" x1="182" y1="161" x2="308" y2="161" marker-end="url(#ah-spl-dyn2d-a)"/><text class="dg-t-strong" x="50" y="84" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:15px">m</text><rect class="dg-cell-b" x="20" y="98" width="60" height="38" rx="3"/><circle class="dg-head-b" cx="50" cy="117" r="4.5"/><rect class="dg-cell-a" x="150" y="18" width="64" height="38" rx="0"/><circle class="dg-head-a" cx="182" cy="37" r="4.5"/><text class="dg-t-muted" x="182" y="68" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:12px">m[0]</text><rect class="dg-cell" x="310" y="18" width="54" height="38" rx="0"/><rect class="dg-cell" x="364" y="18" width="54" height="38" rx="0"/><rect class="dg-cell" x="418" y="18" width="54" height="38" rx="0"/><rect class="dg-cell" x="472" y="18" width="54" height="38" rx="0"/><rect class="dg-cell-a" x="150" y="80" width="64" height="38" rx="0"/><circle class="dg-head-a" cx="182" cy="99" r="4.5"/><text class="dg-t-muted" x="182" y="130" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:12px">m[1]</text><rect class="dg-cell" x="310" y="80" width="54" height="38" rx="0"/><rect class="dg-cell" x="364" y="80" width="54" height="38" rx="0"/><rect class="dg-cell-c" x="418" y="80" width="54" height="38" rx="0"/><text class="dg-t-c" x="445" y="99" text-anchor="middle">7</text><rect class="dg-cell" x="472" y="80" width="54" height="38" rx="0"/><rect class="dg-cell-a" x="150" y="142" width="64" height="38" rx="0"/><circle class="dg-head-a" cx="182" cy="161" r="4.5"/><text class="dg-t-muted" x="182" y="192" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:12px">m[2]</text><rect class="dg-cell" x="310" y="142" width="54" height="38" rx="0"/><rect class="dg-cell" x="364" y="142" width="54" height="38" rx="0"/><rect class="dg-cell" x="418" y="142" width="54" height="38" rx="0"/><rect class="dg-cell" x="472" y="142" width="54" height="38" rx="0"/><text class="dg-t-c" x="418" y="205" text-anchor="middle" style="font-size:14px">m[1][2] is 7</text></svg><figcaption>For 3 rows and 4 columns there are 4 blocks: one for the row pointers and one per row. Each malloc needs its own free.</figcaption></figure>

The rows must be freed first. Their addresses are stored inside `m`, so freeing `m` first would lose them.

## 4. Linked-list nodes

Dynamic memory is how linked structures grow one node at a time:

```c
typedef struct Node {
    int data;
    struct Node *next;
} Node;

Node *create(int value) {
    Node *n = malloc(sizeof(Node));
    if (n == NULL) return NULL;
    n->data = value;
    n->next = NULL;
    return n;                           // valid after return: it's on the heap
}
```

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,672px)" class="dg" viewBox="0 0 600 130" role="img" aria-labelledby="spl-nodes-t"><title id="spl-nodes-t">Three heap nodes linked by next pointers, ending in NULL.</title><defs><marker id="ah-spl-nodes" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-spl-nodes-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-spl-nodes-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line-b" x1="40" y1="62" x2="103" y2="62" marker-end="url(#ah-spl-nodes-b)"/><line class="dg-line" x1="186" y1="62" x2="258" y2="62" marker-end="url(#ah-spl-nodes)"/><line class="dg-line" x1="341" y1="62" x2="413" y2="62" marker-end="url(#ah-spl-nodes)"/><line class="dg-line" x1="496" y1="62" x2="546" y2="62" marker-end="url(#ah-spl-nodes)"/><text class="dg-t-strong" x="40" y="28" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">head</text><rect class="dg-cell-b" x="15" y="42" width="50" height="40" rx="3"/><circle class="dg-head-b" cx="40" cy="62" r="4.5"/><rect class="dg-cell-a" x="105" y="42" width="56" height="40" rx="0"/><text class="dg-t-a" x="133" y="62" text-anchor="middle">10</text><rect class="dg-cell" x="161" y="42" width="50" height="40" rx="0"/><circle class="dg-head" cx="186" cy="62" r="4.5"/><text class="dg-t-muted" x="133" y="97" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:12px">data</text><text class="dg-t-muted" x="186" y="97" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:12px">next</text><rect class="dg-cell-a" x="260" y="42" width="56" height="40" rx="0"/><text class="dg-t-a" x="288" y="62" text-anchor="middle">20</text><rect class="dg-cell" x="316" y="42" width="50" height="40" rx="0"/><circle class="dg-head" cx="341" cy="62" r="4.5"/><text class="dg-t-muted" x="288" y="97" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:12px">data</text><text class="dg-t-muted" x="341" y="97" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:12px">next</text><rect class="dg-cell-a" x="415" y="42" width="56" height="40" rx="0"/><text class="dg-t-a" x="443" y="62" text-anchor="middle">30</text><rect class="dg-cell" x="471" y="42" width="50" height="40" rx="0"/><circle class="dg-head" cx="496" cy="62" r="4.5"/><text class="dg-t-muted" x="443" y="97" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:12px">data</text><text class="dg-t-muted" x="496" y="97" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:12px">next</text><text class="dg-t-strong" x="552" y="62" style="font-size:13px">NULL</text><text class="dg-t-muted" x="310" y="120" text-anchor="middle" style="font-size:13px">each node came from its own malloc</text></svg><figcaption>The nodes can be anywhere on the heap. Only the next pointers keep them in order, so losing one arrow loses every node after it.</figcaption></figure>

The full set of linked-list operations is in [Data Structures: linked lists](/data-structures/linked-lists/).

## 5. Common errors

| Error | Example | Consequence |
|---|---|---|
| **Memory leak** | Allocating in a loop without freeing; losing the only pointer to a block | Memory use grows until the program (or system) runs out |
| **Dangling pointer** | Using `p` after `free(p)` | Undefined behaviour; corrupts data |
| **Double free** | Calling `free(p)` twice | Undefined behaviour; can corrupt the heap |
| **Not checking NULL** | Using the result of `malloc` without a check | Crash when memory runs out |
| **Buffer overrun** | Writing `n + 1` elements into space for `n` | Corrupts neighbouring memory |
| **Freeing non-heap memory** | `free` on a local array or a string literal | Undefined behaviour |

**A leak in two lines:**

```c
int *p = malloc(10 * sizeof(int));
p = malloc(20 * sizeof(int));      // the first block's address is overwritten
```

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,672px)" class="dg" viewBox="0 0 600 215" role="img" aria-labelledby="spl-leak-t"><title id="spl-leak-t">p moves to a second block, so the first block is leaked.</title><defs><marker id="ah-spl-leak" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-spl-leak-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-spl-leak-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line-a" x1="45" y1="107" x2="148" y2="68" marker-end="url(#ah-spl-leak-a)"/><line class="dg-line-a" x1="345" y1="107" x2="448" y2="146" marker-end="url(#ah-spl-leak-a)"/><text class="dg-t-strong" x="150" y="14" text-anchor="middle" style="font-size:14px">after the first malloc</text><rect class="dg-cell-a" x="20" y="88" width="50" height="38" rx="3"/><text class="dg-t-strong" x="45" y="74" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">p</text><text class="dg-t-strong" x="450" y="14" text-anchor="middle" style="font-size:14px">after the second malloc</text><rect class="dg-cell-a" x="320" y="88" width="50" height="38" rx="3"/><text class="dg-t-strong" x="345" y="74" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">p</text><circle class="dg-head-a" cx="45" cy="107" r="4.5"/><circle class="dg-head-a" cx="345" cy="107" r="4.5"/><rect class="dg-cell-c" x="150" y="45" width="130" height="40" rx="5"/><text class="dg-t-c" x="215" y="65" text-anchor="middle" style="font-size:14px">block 1</text><rect class="dg-cell-b" x="450" y="45" width="130" height="40" rx="5"/><text class="dg-t-b" x="515" y="65" text-anchor="middle" style="font-size:14px">block 1</text><rect class="dg-cell-c" x="450" y="128" width="130" height="40" rx="5"/><text class="dg-t-c" x="515" y="148" text-anchor="middle" style="font-size:14px">block 2</text><text class="dg-t-b" x="515" y="101" text-anchor="middle" style="font-size:13px">leaked: no arrow left</text><text class="dg-t-strong" x="300" y="200" text-anchor="middle" style="font-size:14px">fix: call free(p) before giving p a new block</text></svg><figcaption>A heap block with no arrow pointing at it can never be used or freed. Drawing the arrows after each line is the surest way to find a leak in an exam question.</figcaption></figure>

Nothing points to the first block any more, so it can never be freed.

Tools such as **Valgrind** and AddressSanitizer (`gcc -fsanitize=address`) find these errors automatically.

## Summary

- Stack memory is automatic and short-lived; heap memory is requested and released by the programmer.
- `malloc` gives uninitialised memory, `calloc` zeroed memory, `realloc` resizes, `free` releases.
- Check every allocation for NULL; size it with `sizeof`; keep `realloc`'s result in a temporary first.
- Free every block exactly once, then set the pointer to NULL.
- Leaks, dangling pointers, double frees and overruns are the classic heap bugs.

## Check yourself

<details>
<summary>What is the difference between malloc(10 * sizeof(int)) and calloc(10, sizeof(int))?</summary>

Both allocate space for 10 ints. `calloc` also sets every byte to zero; `malloc` leaves the contents uninitialised.
</details>

<details>
<summary>Why is it safe to return a pointer to malloc'd memory from a function, but not a pointer to a local variable?</summary>

Heap memory lasts until it is freed, so it is still valid after the function returns. A local variable lives on the stack and is destroyed when the function returns, leaving a dangling pointer.
</details>

<details>
<summary>What is a memory leak?</summary>

Heap memory that is no longer reachable (no pointer to it remains) but was never freed, so it cannot be used again until the program ends.
</details>
