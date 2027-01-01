---
title: Arrays and Strings
description: One- and two-dimensional arrays, initialisation, bounds, passing arrays to functions, strings as null-terminated character arrays, string.h functions, and classic array and string programs.
sidebar:
  label: "4. Arrays and strings"
  order: 4
lesson:
  module: Data and memory
  prerequisites:
    - label: Functions and recursion
      link: /structured-programming/functions/
  outcomes:
    - Declare, initialise and traverse 1-D and 2-D arrays
    - Pass arrays to functions and explain why the function can modify them
    - Explain how strings are stored and why the null terminator matters
    - Use the common string.h functions and write their equivalents
  keyIdea: >-
    An array is a fixed-size block of same-type elements in **contiguous** memory, indexed from **0**. C does **no bounds checking**. A string is just a `char` array ending with the **null character** `'\0'`, which is how every string function knows where the string stops.
---

## 1. One-dimensional arrays

```c
int marks[5];                       // 5 ints, indexes 0..4, contents garbage
int a[5] = {10, 20, 30};            // a[3] and a[4] become 0
int b[] = {1, 2, 3, 4};             // size inferred: 4
int zeros[100] = {0};               // all zero

for (int i = 0; i < 5; i++)
    printf("%d ", a[i]);            // 10 20 30 0 0
```

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,672px)" class="dg" viewBox="0 0 600 155" role="img" aria-labelledby="spl-array-t"><title id="spl-array-t">int a[5] in memory with indexes and addresses; a[5] is outside.</title><defs><marker id="ah-spl-array" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-spl-array-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-spl-array-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><rect class="dg-cell-a" x="70" y="45" width="82" height="44" rx="0"/><text class="dg-t-a" x="111" y="67" text-anchor="middle">10</text><text class="dg-t-strong" x="111" y="28" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">a[0]</text><text class="dg-t-muted" x="111" y="104" text-anchor="middle" style="font-size:12.5px">1000</text><rect class="dg-cell-a" x="152" y="45" width="82" height="44" rx="0"/><text class="dg-t-a" x="193" y="67" text-anchor="middle">20</text><text class="dg-t-strong" x="193" y="28" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">a[1]</text><text class="dg-t-muted" x="193" y="104" text-anchor="middle" style="font-size:12.5px">1004</text><rect class="dg-cell-a" x="234" y="45" width="82" height="44" rx="0"/><text class="dg-t-a" x="275" y="67" text-anchor="middle">30</text><text class="dg-t-strong" x="275" y="28" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">a[2]</text><text class="dg-t-muted" x="275" y="104" text-anchor="middle" style="font-size:12.5px">1008</text><rect class="dg-cell" x="316" y="45" width="82" height="44" rx="0"/><text x="357" y="67" text-anchor="middle">0</text><text class="dg-t-strong" x="357" y="28" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">a[3]</text><text class="dg-t-muted" x="357" y="104" text-anchor="middle" style="font-size:12.5px">1012</text><rect class="dg-cell" x="398" y="45" width="82" height="44" rx="0"/><text x="439" y="67" text-anchor="middle">0</text><text class="dg-t-strong" x="439" y="28" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">a[4]</text><text class="dg-t-muted" x="439" y="104" text-anchor="middle" style="font-size:12.5px">1016</text><rect class="dg-cell-b" x="480" y="45" width="82" height="44" rx="0"/><text class="dg-t-b" x="521" y="67" text-anchor="middle">?</text><text class="dg-t-b" x="521" y="28" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">a[5]</text><text class="dg-t-muted" x="521" y="104" text-anchor="middle" style="font-size:12.5px">1020</text><text class="dg-t-muted" x="10" y="104" style="font-size:12.5px">address</text><text class="dg-t-b" x="521" y="128" text-anchor="middle" style="font-size:13px">not yours</text><text class="dg-t-strong" x="275" y="138" text-anchor="middle" style="font-size:14px">a[3] is at 1000 + 3 × 4 = 1012</text></svg><figcaption>int a[5] = {10, 20, 30}, assuming it starts at address 1000 and an int takes 4 bytes. a[5] is simply the next 4 bytes in memory, which belong to something else.</figcaption></figure>

- Indexes run from **0 to size − 1**. An index is a distance from the start, and the first element is 0 steps away.
- **No bounds checking:** `a[5]` or `a[-1]` compiles but reads or writes memory outside the array: **undefined behaviour**, a common source of crashes and security holes (buffer overflows).
- Number of elements: `sizeof(a) / sizeof(a[0])`, which works only where the array itself (not a pointer to it) is in scope.
- The address of `a[i]` is `base + i * sizeof(element)`, which is why access takes $O(1)$ (see [Arrays in Data Structures](/data-structures/arrays/)).

## 2. Two-dimensional arrays

```c
int m[2][3] = { {1, 2, 3},
                {4, 5, 6} };        // 2 rows, 3 columns

for (int i = 0; i < 2; i++) {
    for (int j = 0; j < 3; j++)
        printf("%d ", m[i][j]);
    printf("\n");
}
```

C stores 2-D arrays in **row-major order**: the whole first row, then the second. `m[1][0]` is the 4th element in memory.

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,672px)" class="dg" viewBox="0 0 600 210" role="img" aria-labelledby="spl-rowmajor-t"><title id="spl-rowmajor-t">A 2 by 3 array as a grid and as it is stored in memory.</title><defs><marker id="ah-spl-rowmajor" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-spl-rowmajor-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-spl-rowmajor-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line" x1="300" y1="104" x2="300" y2="139" marker-end="url(#ah-spl-rowmajor)"/><text class="dg-t-a" x="195" y="45" text-anchor="end" style="font-size:13px">row 0</text><rect class="dg-cell-a" x="210" y="26" width="60" height="38" rx="0"/><text class="dg-t-a" x="240" y="45" text-anchor="middle">1</text><rect class="dg-cell-a" x="270" y="26" width="60" height="38" rx="0"/><text class="dg-t-a" x="300" y="45" text-anchor="middle">2</text><rect class="dg-cell-a" x="330" y="26" width="60" height="38" rx="0"/><text class="dg-t-a" x="360" y="45" text-anchor="middle">3</text><text class="dg-t-b" x="195" y="83" text-anchor="end" style="font-size:13px">row 1</text><rect class="dg-cell-b" x="210" y="64" width="60" height="38" rx="0"/><text class="dg-t-b" x="240" y="83" text-anchor="middle">4</text><rect class="dg-cell-b" x="270" y="64" width="60" height="38" rx="0"/><text class="dg-t-b" x="300" y="83" text-anchor="middle">5</text><rect class="dg-cell-b" x="330" y="64" width="60" height="38" rx="0"/><text class="dg-t-b" x="360" y="83" text-anchor="middle">6</text><text class="dg-t-muted" x="240" y="13" text-anchor="middle" style="font-size:12.5px">col 0</text><text class="dg-t-muted" x="300" y="13" text-anchor="middle" style="font-size:12.5px">col 1</text><text class="dg-t-muted" x="360" y="13" text-anchor="middle" style="font-size:12.5px">col 2</text><rect class="dg-cell-a" x="66" y="142" width="78" height="38" rx="0"/><text class="dg-t-a" x="105" y="161" text-anchor="middle">1</text><text class="dg-t-muted" x="105" y="195" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:12px">m[0][0]</text><rect class="dg-cell-a" x="144" y="142" width="78" height="38" rx="0"/><text class="dg-t-a" x="183" y="161" text-anchor="middle">2</text><text class="dg-t-muted" x="183" y="195" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:12px">m[0][1]</text><rect class="dg-cell-a" x="222" y="142" width="78" height="38" rx="0"/><text class="dg-t-a" x="261" y="161" text-anchor="middle">3</text><text class="dg-t-muted" x="261" y="195" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:12px">m[0][2]</text><rect class="dg-cell-b" x="300" y="142" width="78" height="38" rx="0"/><text class="dg-t-b" x="339" y="161" text-anchor="middle">4</text><text class="dg-t-muted" x="339" y="195" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:12px">m[1][0]</text><rect class="dg-cell-b" x="378" y="142" width="78" height="38" rx="0"/><text class="dg-t-b" x="417" y="161" text-anchor="middle">5</text><text class="dg-t-muted" x="417" y="195" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:12px">m[1][1]</text><rect class="dg-cell-b" x="456" y="142" width="78" height="38" rx="0"/><text class="dg-t-b" x="495" y="161" text-anchor="middle">6</text><text class="dg-t-muted" x="495" y="195" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:12px">m[1][2]</text><text class="dg-t-muted" x="312" y="122">stored in one line</text></svg><figcaption>The grid is how we picture m[2][3]. Memory is a single line, so the rows are placed one after another.</figcaption></figure>

To reach `m[i][j]`, skip `i` full rows and then `j` elements: the position is `i * columns + j`. For `m[1][0]` that is 1 × 3 + 0 = 3. Positions start at 0, so position 3 is the 4th element.

**Matrix multiplication** ($A$ is $p \times q$, $B$ is $q \times r$):

```c
for (int i = 0; i < p; i++)
    for (int j = 0; j < r; j++) {
        C[i][j] = 0;
        for (int k = 0; k < q; k++)
            C[i][j] += A[i][k] * B[k][j];
    }
```

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,672px)" class="dg" viewBox="0 0 600 190" role="img" aria-labelledby="spl-matmul-t"><title id="spl-matmul-t">Row 0 of A times column 0 of B gives C[0][0] = 19.</title><defs><marker id="ah-spl-matmul" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-spl-matmul-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-spl-matmul-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><text class="dg-t-strong" x="90" y="16" text-anchor="middle">A</text><rect class="dg-cell-a" x="40" y="32" width="50" height="44" rx="0"/><text class="dg-t-a" x="65" y="54" text-anchor="middle">1</text><rect class="dg-cell-a" x="90" y="32" width="50" height="44" rx="0"/><text class="dg-t-a" x="115" y="54" text-anchor="middle">2</text><rect class="dg-cell" x="40" y="76" width="50" height="44" rx="0"/><text x="65" y="98" text-anchor="middle">3</text><rect class="dg-cell" x="90" y="76" width="50" height="44" rx="0"/><text x="115" y="98" text-anchor="middle">4</text><text class="dg-t-strong" x="280" y="16" text-anchor="middle">B</text><rect class="dg-cell-b" x="230" y="32" width="50" height="44" rx="0"/><text class="dg-t-b" x="255" y="54" text-anchor="middle">5</text><rect class="dg-cell" x="280" y="32" width="50" height="44" rx="0"/><text x="305" y="54" text-anchor="middle">6</text><rect class="dg-cell-b" x="230" y="76" width="50" height="44" rx="0"/><text class="dg-t-b" x="255" y="98" text-anchor="middle">7</text><rect class="dg-cell" x="280" y="76" width="50" height="44" rx="0"/><text x="305" y="98" text-anchor="middle">8</text><text class="dg-t-strong" x="500" y="16" text-anchor="middle">C</text><rect class="dg-cell-c" x="450" y="32" width="50" height="44" rx="0"/><text class="dg-t-c" x="475" y="54" text-anchor="middle">19</text><rect class="dg-cell" x="500" y="32" width="50" height="44" rx="0"/><text x="525" y="54" text-anchor="middle">22</text><rect class="dg-cell" x="450" y="76" width="50" height="44" rx="0"/><text x="475" y="98" text-anchor="middle">43</text><rect class="dg-cell" x="500" y="76" width="50" height="44" rx="0"/><text x="525" y="98" text-anchor="middle">50</text><text class="dg-t-strong" x="185" y="76" text-anchor="middle" style="font-size:20px">×</text><text class="dg-t-strong" x="390" y="76" text-anchor="middle" style="font-size:20px">=</text><text class="dg-t-c" x="300" y="152" text-anchor="middle">1 × 5 + 2 × 7 = 5 + 14 = 19</text><text class="dg-t-muted" x="300" y="175" text-anchor="middle">k = 0 gives 1 × 5, k = 1 gives 2 × 7</text></svg><figcaption>One cell of the answer needs a whole row of A and a whole column of B. The inner loop over k does exactly this sum.</figcaption></figure>

`i` picks a row of $A$, `j` picks a column of $B$, and `k` walks along both, multiplying pairs and adding them up.

## 3. Arrays and functions

An array argument passes the **address of its first element**, not a copy. The function can therefore change the caller's array, and it doesn't know the size, so pass the size separately.

```c
void double_all(int arr[], int n) {   // int arr[] means int *arr here
    for (int i = 0; i < n; i++)
        arr[i] *= 2;
}

int a[3] = {1, 2, 3};
double_all(a, 3);                     // a is now {2, 4, 6}
```

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,627px)" class="dg" viewBox="0 0 560 205" role="img" aria-labelledby="spl-arrarg-t"><title id="spl-arrarg-t">arr in the function holds the address of a in main.</title><defs><marker id="ah-spl-arrarg" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-spl-arrarg-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-spl-arrarg-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><rect class="dg-cell" x="10" y="15" width="540" height="80" rx="10"/><rect class="dg-cell-dim" x="10" y="118" width="540" height="74" rx="10"/><line class="dg-line-a" x1="242" y1="139" x2="242" y2="83" marker-end="url(#ah-spl-arrarg-a)"/><text class="dg-t-muted" x="24" y="32" style="font-size:13px">main</text><text class="dg-t-muted" x="24" y="135" style="font-size:13px">double_all</text><rect class="dg-cell-c" x="200" y="40" width="84" height="40" rx="0"/><text class="dg-t-c" x="242" y="60" text-anchor="middle">1 → 2</text><rect class="dg-cell-c" x="284" y="40" width="84" height="40" rx="0"/><text class="dg-t-c" x="326" y="60" text-anchor="middle">2 → 4</text><rect class="dg-cell-c" x="368" y="40" width="84" height="40" rx="0"/><text class="dg-t-c" x="410" y="60" text-anchor="middle">3 → 6</text><text class="dg-t-strong" x="180" y="60" text-anchor="end" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:15px">a</text><text class="dg-t-strong" x="180" y="158" text-anchor="end" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:15px">arr</text><rect class="dg-cell-a" x="200" y="139" width="84" height="38" rx="3"/><text class="dg-t-a" x="242" y="158" text-anchor="middle">1000</text><text class="dg-t-a" x="254" y="107" style="font-size:13px">points to a[0]</text><text class="dg-t-strong" x="330" y="158" text-anchor="end" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:15px">n</text><rect class="dg-cell" x="342" y="139" width="60" height="38" rx="3"/><text x="372" y="158" text-anchor="middle">3</text><text class="dg-t-muted" x="416" y="158" style="font-size:12.5px">size must be sent</text></svg><figcaption>No elements are copied. arr holds only the address of a[0], so arr[i] *= 2 changes the numbers in main directly.</figcaption></figure>

For 2-D arrays, every dimension except the first must be given: `void print(int m[][3], int rows)`.

The column count is needed because the position formula `i * columns + j` uses it. The row count never appears in the formula, so it can be left out.

Inside the function, `sizeof(arr)` gives the size of a **pointer**, not the array.

## 4. Strings

A string is a `char` array terminated by `'\0'` (the byte 0).

```c
char s1[] = "Hello";        // 6 bytes: H e l l o \0
char s2[10] = "Hi";         // H i \0, and the rest are zeros
char s3[] = {'O', 'K', '\0'};
```

| Expression | Value | Why |
|---|---|---|
| `sizeof(s1)` | 6 | includes the `'\0'` |
| `strlen(s1)` | 5 | counts characters before `'\0'` |

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,694px)" class="dg" viewBox="0 0 620 215" role="img" aria-labelledby="spl-string-t"><title id="spl-string-t">Hello stored with its null terminator, and Hi in a 10-byte array.</title><defs><marker id="ah-spl-string" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-spl-string-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-spl-string-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><path class="dg-line" d="M82,36 v-8 h256 v8"/><path class="dg-line" d="M82,84 v8 h308 v-8"/><text class="dg-t-strong" x="10" y="60" text-anchor="start" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">s1[]</text><rect class="dg-cell-a" x="80" y="42" width="52" height="36" rx="0"/><text class="dg-t-a" x="106" y="60" text-anchor="middle">H</text><rect class="dg-cell-a" x="132" y="42" width="52" height="36" rx="0"/><text class="dg-t-a" x="158" y="60" text-anchor="middle">e</text><rect class="dg-cell-a" x="184" y="42" width="52" height="36" rx="0"/><text class="dg-t-a" x="210" y="60" text-anchor="middle">l</text><rect class="dg-cell-a" x="236" y="42" width="52" height="36" rx="0"/><text class="dg-t-a" x="262" y="60" text-anchor="middle">l</text><rect class="dg-cell-a" x="288" y="42" width="52" height="36" rx="0"/><text class="dg-t-a" x="314" y="60" text-anchor="middle">o</text><rect class="dg-cell-b" x="340" y="42" width="52" height="36" rx="0"/><text class="dg-t-b" x="366" y="60" text-anchor="middle">\0</text><text class="dg-t-strong" x="10" y="158" text-anchor="start" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">s2[10]</text><rect class="dg-cell-a" x="80" y="140" width="52" height="36" rx="0"/><text class="dg-t-a" x="106" y="158" text-anchor="middle">H</text><rect class="dg-cell-a" x="132" y="140" width="52" height="36" rx="0"/><text class="dg-t-a" x="158" y="158" text-anchor="middle">i</text><rect class="dg-cell-b" x="184" y="140" width="52" height="36" rx="0"/><text class="dg-t-b" x="210" y="158" text-anchor="middle">\0</text><rect class="dg-cell-dim" x="236" y="140" width="52" height="36" rx="0"/><text x="262" y="158" text-anchor="middle">\0</text><rect class="dg-cell-dim" x="288" y="140" width="52" height="36" rx="0"/><text x="314" y="158" text-anchor="middle">\0</text><rect class="dg-cell-dim" x="340" y="140" width="52" height="36" rx="0"/><text x="366" y="158" text-anchor="middle">\0</text><rect class="dg-cell-dim" x="392" y="140" width="52" height="36" rx="0"/><text x="418" y="158" text-anchor="middle">\0</text><rect class="dg-cell-dim" x="444" y="140" width="52" height="36" rx="0"/><text x="470" y="158" text-anchor="middle">\0</text><rect class="dg-cell-dim" x="496" y="140" width="52" height="36" rx="0"/><text x="522" y="158" text-anchor="middle">\0</text><rect class="dg-cell-dim" x="548" y="140" width="52" height="36" rx="0"/><text x="574" y="158" text-anchor="middle">\0</text><text class="dg-t-a" x="210" y="17" text-anchor="middle" style="font-size:13px">strlen = 5</text><text class="dg-t-b" x="236" y="104" text-anchor="middle" style="font-size:13px">sizeof = 6</text><text class="dg-t-muted" x="340" y="196" text-anchor="middle" style="font-size:12.5px">strlen = 2, sizeof = 10: the unused bytes still belong to the array</text></svg><figcaption>String functions read until the first \0 (amber) and ignore everything after it. sizeof looks at the whole array instead.</figcaption></figure>

**Three zeros that look alike:** `'\0'` is the character with value 0 and ends a string. `'0'` is the digit character, with value 48. `"0"` is a string of two bytes: `'0'` and `'\0'`.

**Leave room for the terminator.** `char w[3] = "CSE";` compiles in C, but the `'\0'` doesn't fit, so `printf("%s", w)` keeps reading past the end. Use `char w[4]` or `char w[]`.

**Reading strings:**

```c
char name[50];
scanf("%49s", name);        // stops at whitespace; no & (an array is already an address)
fgets(name, 50, stdin);     // reads a whole line, including spaces (and keeps the '\n')
```

Never use `gets`: it cannot limit the input length, so it overflows the buffer, and it was removed from the C standard.

### string.h functions

| Function | Does |
|---|---|
| `strlen(s)` | Length, not counting `'\0'` |
| `strcpy(dest, src)` | Copy `src` into `dest` (`dest` must be big enough) |
| `strcat(dest, src)` | Append `src` to `dest` |
| `strcmp(a, b)` | 0 if equal, negative if `a` sorts first, positive otherwise |
| `strncpy`, `strncat`, `strncmp` | Versions limited to `n` characters |
| `strchr(s, c)`, `strstr(s, t)` | Find a character / substring; return a pointer or NULL |

You **cannot** copy or compare strings with `=` and `==`: `s1 == s2` compares addresses. Use `strcpy` and `strcmp`.

**How `strcmp` decides:** it compares character by character until two differ. For `"apple"` and `"apricot"`, the first difference is `'p'` against `'r'`. `'p'` is smaller, so the result is negative.

**Writing strlen yourself:**

```c
int my_strlen(const char s[]) {
    int i = 0;
    while (s[i] != '\0') i++;
    return i;
}
```

## 5. Classic programs

**Reverse a string in place:**

```c
int n = strlen(s);
for (int i = 0, j = n - 1; i < j; i++, j--) {
    char t = s[i]; s[i] = s[j]; s[j] = t;
}
```

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,627px)" class="dg" viewBox="0 0 560 205" role="img" aria-labelledby="spl-reverse-t"><title id="spl-reverse-t">Reversing HELLO by swapping the two ends and moving inwards.</title><defs><marker id="ah-spl-reverse" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-spl-reverse-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-spl-reverse-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><rect class="dg-cell-b" x="140" y="12" width="50" height="36" rx="0"/><text class="dg-t-b" x="165" y="30" text-anchor="middle">H</text><rect class="dg-cell" x="190" y="12" width="50" height="36" rx="0"/><text x="215" y="30" text-anchor="middle">E</text><rect class="dg-cell" x="240" y="12" width="50" height="36" rx="0"/><text x="265" y="30" text-anchor="middle">L</text><rect class="dg-cell" x="290" y="12" width="50" height="36" rx="0"/><text x="315" y="30" text-anchor="middle">L</text><rect class="dg-cell-b" x="340" y="12" width="50" height="36" rx="0"/><text class="dg-t-b" x="365" y="30" text-anchor="middle">O</text><text class="dg-t-b" x="165" y="60" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">i</text><text class="dg-t-b" x="365" y="60" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">j</text><text class="dg-t-muted" x="410" y="30" style="font-size:13px">swap H and O</text><rect class="dg-cell-c" x="140" y="76" width="50" height="36" rx="0"/><text class="dg-t-c" x="165" y="94" text-anchor="middle">O</text><rect class="dg-cell-b" x="190" y="76" width="50" height="36" rx="0"/><text class="dg-t-b" x="215" y="94" text-anchor="middle">E</text><rect class="dg-cell" x="240" y="76" width="50" height="36" rx="0"/><text x="265" y="94" text-anchor="middle">L</text><rect class="dg-cell-b" x="290" y="76" width="50" height="36" rx="0"/><text class="dg-t-b" x="315" y="94" text-anchor="middle">L</text><rect class="dg-cell-c" x="340" y="76" width="50" height="36" rx="0"/><text class="dg-t-c" x="365" y="94" text-anchor="middle">H</text><text class="dg-t-b" x="215" y="124" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">i</text><text class="dg-t-b" x="315" y="124" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">j</text><text class="dg-t-muted" x="410" y="94" style="font-size:13px">swap E and L</text><rect class="dg-cell-c" x="140" y="140" width="50" height="36" rx="0"/><text class="dg-t-c" x="165" y="158" text-anchor="middle">O</text><rect class="dg-cell-c" x="190" y="140" width="50" height="36" rx="0"/><text class="dg-t-c" x="215" y="158" text-anchor="middle">L</text><rect class="dg-cell-c" x="240" y="140" width="50" height="36" rx="0"/><text class="dg-t-c" x="265" y="158" text-anchor="middle">L</text><rect class="dg-cell-c" x="290" y="140" width="50" height="36" rx="0"/><text class="dg-t-c" x="315" y="158" text-anchor="middle">E</text><rect class="dg-cell-c" x="340" y="140" width="50" height="36" rx="0"/><text class="dg-t-c" x="365" y="158" text-anchor="middle">H</text><text class="dg-t-c" x="265" y="188" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">i = j</text><text class="dg-t-muted" x="410" y="158" style="font-size:13px">stop: i &lt; j is false</text></svg><ul class="dg-legend"><li><span class="dg-swatch b"></span>being swapped</li><li><span class="dg-swatch c"></span>in its final place</li></ul><figcaption>The two indexes walk towards each other and swap as they go. The middle letter stays where it is.</figcaption></figure>

**Palindrome check:** compare `s[i]` with `s[n - 1 - i]` for `i` up to `n / 2`.

**Count vowels:** loop until `'\0'` and test each character with `strchr("aeiouAEIOU", c)`.

**Character tricks:** `c - '0'` turns a digit character into its value; `c - 'a' + 'A'` turns a lowercase letter into uppercase (or use `toupper` from `ctype.h`).

**Linear search, binary search and sorting** on arrays are covered in [Algorithms](/algorithms/searching/).

## Summary

- Arrays are contiguous, fixed-size, indexed from 0, and never bounds-checked.
- 2-D arrays are stored row by row; function parameters must give every dimension except the first.
- Passing an array passes its address, so functions can modify it; pass the size separately.
- Strings end with `'\0'`; `sizeof` counts it, `strlen` doesn't.
- Use `strcpy`, `strcmp` and friends; `=` and `==` don't work on strings. Avoid `gets`.

## Check yourself

<details>
<summary>char s[] = "CSE"; What are sizeof(s) and strlen(s)?</summary>

`sizeof(s)` is 4 (three letters plus `'\0'`); `strlen(s)` is 3.
</details>

<details>
<summary>int a[5] = {1, 2}; What are a[2] and a[4]?</summary>

Both 0: elements not given in a partial initialiser are set to zero.
</details>

<details>
<summary>Why does if (s1 == s2) not compare two strings?</summary>

The array names decay to pointers to their first characters, so it compares two addresses. Use `strcmp(s1, s2) == 0`.
</details>
