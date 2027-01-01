---
title: Functions and Recursion
description: Declaring, defining and calling functions, call by value, scope and lifetime, storage classes (auto, static, extern, register), recursion with worked traces, and recursion vs iteration.
sidebar:
  label: "3. Functions and recursion"
  order: 3
lesson:
  module: Fundamentals
  prerequisites:
    - label: Control flow
      link: /structured-programming/control-flow/
  outcomes:
    - Write function prototypes, definitions and calls
    - Explain why C passes arguments by value
    - Predict the effect of static and global variables
    - Trace recursive functions, including the order of output
  keyIdea: >-
    Functions break a program into named, reusable pieces. C passes every argument **by value** (the function gets a copy), so to change a caller's variable you pass its **address**. A **static** local variable keeps its value between calls. A recursive function calls itself on a smaller problem and must have a **base case**.
---

## 1. Declaring and defining functions

```c
int square(int x);              // prototype (declaration): tells the compiler the signature

int main(void) {
    printf("%d\n", square(5));  // call: prints 25
    return 0;
}

int square(int x) {             // definition
    return x * x;
}
```

- The **prototype** lets you call a function before its definition and lets the compiler check argument types.
- `void` as the return type means nothing is returned; `f(void)` means no parameters.
- **Parameters** (formal arguments) are the names in the definition; **arguments** (actual arguments) are the values passed in a call.

The compiler reads the file from top to bottom. Without the prototype, it would reach `square(5)` in `main` before knowing that `square` exists.

## 2. Call by value

C copies each argument into the parameter, so changes inside the function don't affect the caller.

```c
void swap(int a, int b) {       // swaps the copies only
    int t = a; a = b; b = t;
}

int x = 1, y = 2;
swap(x, y);                     // x is still 1, y still 2
```

To modify the caller's variables, pass **pointers** (often called call by reference, though C is really passing addresses by value):

```c
void swap(int *a, int *b) {
    int t = *a; *a = *b; *b = t;
}
swap(&x, &y);                   // now x = 2, y = 1
```

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,717px)" class="dg" viewBox="0 0 640 290" role="img" aria-labelledby="spl-swap-t"><title id="spl-swap-t">swap by value changes only the copies; swap by pointer changes x and y in main.</title><defs><marker id="ah-spl-swap" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-spl-swap-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-spl-swap-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><rect class="dg-cell" x="10" y="32" width="300" height="100" rx="10"/><rect class="dg-cell-dim" x="10" y="155" width="300" height="100" rx="10"/><rect class="dg-cell" x="330" y="32" width="300" height="100" rx="10"/><rect class="dg-cell-dim" x="330" y="155" width="300" height="100" rx="10"/><line class="dg-line" x1="117" y1="110" x2="117" y2="166" marker-end="url(#ah-spl-swap)"/><line class="dg-line" x1="227" y1="110" x2="227" y2="166" marker-end="url(#ah-spl-swap)"/><path class="dg-line-a" d="M405,211 H380 V91 H403" marker-end="url(#ah-spl-swap-a)"/><path class="dg-line-a" d="M579,211 H604 V91 H581" marker-end="url(#ah-spl-swap-a)"/><text class="dg-t-strong" x="160" y="14" text-anchor="middle">swap(x, y): copies</text><text class="dg-t-muted" x="22" y="48" style="font-size:13px">main</text><text class="dg-t-muted" x="22" y="240" style="font-size:13px">swap</text><text class="dg-t-strong" x="480" y="14" text-anchor="middle">swap(&amp;x, &amp;y): addresses</text><text class="dg-t-muted" x="342" y="48" style="font-size:13px">main</text><text class="dg-t-muted" x="342" y="240" style="font-size:13px">swap</text><rect class="dg-cell" x="85" y="72" width="64" height="38" rx="3"/><text x="117" y="91" text-anchor="middle">1</text><text class="dg-t-strong" x="117.0" y="60" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">x</text><rect class="dg-cell" x="195" y="72" width="64" height="38" rx="3"/><text x="227" y="91" text-anchor="middle">2</text><text class="dg-t-strong" x="227.0" y="60" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">y</text><rect class="dg-cell-b" x="85" y="192" width="64" height="38" rx="3"/><text class="dg-t-b" x="117" y="211" text-anchor="middle">1 → 2</text><text class="dg-t-strong" x="117.0" y="180" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">a</text><rect class="dg-cell-b" x="195" y="192" width="64" height="38" rx="3"/><text class="dg-t-b" x="227" y="211" text-anchor="middle">2 → 1</text><text class="dg-t-strong" x="227.0" y="180" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">b</text><text class="dg-t-muted" x="172" y="143" text-anchor="middle" style="font-size:12.5px">copied</text><rect class="dg-cell-c" x="405" y="72" width="64" height="38" rx="3"/><text class="dg-t-c" x="437" y="91" text-anchor="middle">1 → 2</text><text class="dg-t-strong" x="437.0" y="60" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">x</text><rect class="dg-cell-c" x="515" y="72" width="64" height="38" rx="3"/><text class="dg-t-c" x="547" y="91" text-anchor="middle">2 → 1</text><text class="dg-t-strong" x="547.0" y="60" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">y</text><rect class="dg-cell-a" x="405" y="192" width="64" height="38" rx="3"/><text class="dg-t-a" x="437" y="211" text-anchor="middle">&amp;x</text><text class="dg-t-strong" x="437.0" y="180" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">a</text><rect class="dg-cell-a" x="515" y="192" width="64" height="38" rx="3"/><text class="dg-t-a" x="547" y="211" text-anchor="middle">&amp;y</text><text class="dg-t-strong" x="547.0" y="180" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">b</text><text class="dg-t-b" x="160" y="275" text-anchor="middle" style="font-size:14px">main still has 1 and 2</text><text class="dg-t-c" x="480" y="275" text-anchor="middle" style="font-size:14px">main now has 2 and 1</text></svg><figcaption>On the left, swap works on its own copies, which vanish when it returns. On the right, it receives two addresses, so *a and *b are main&#x27;s own x and y.</figcaption></figure>

Arrays are an exception in practice: passing an array passes the **address of its first element**, so the function can change the elements. See [Arrays](/structured-programming/arrays-strings/).

## 3. Scope, lifetime and storage classes

- **Scope:** where a name can be used. Local variables are visible only inside their block; global variables from their declaration to the end of the file.
- **Lifetime:** how long the storage exists.
- An inner variable with the same name **shadows** an outer one.

```c
int x = 1;
{
    int x = 2;              // a different variable
    printf("%d ", x);       // 2
}
printf("%d", x);            // 1: the outer x never changed
```

| Storage class | Scope | Lifetime | Default value | Notes |
|---|---|---|---|---|
| `auto` (default for locals) | Block | Until the block ends | Garbage | Stored on the stack |
| `register` | Block | Until the block ends | Garbage | A hint to keep it in a register; its address can't be taken |
| `static` (local) | Block | **Whole program** | 0 | Keeps its value between calls |
| `static` (global) | **This file only** | Whole program | 0 | Hides the name from other files |
| `extern` | Declares a global defined elsewhere | Whole program | 0 | Shares a variable between files |

**static in action:**

```c
void counter(void) {
    static int count = 0;       // initialised once only
    count++;
    printf("%d ", count);
}

counter(); counter(); counter();   // prints 1 2 3
```

Without `static`, it would print `1 1 1`.

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,672px)" class="dg" viewBox="0 0 600 190" role="img" aria-labelledby="spl-static-t"><title id="spl-static-t">A static count goes 1, 2, 3; an ordinary count is created again each time.</title><defs><marker id="ah-spl-static" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-spl-static-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-spl-static-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><rect class="dg-cell-c" x="170" y="34" width="420" height="48" rx="8"/><line class="dg-line" x1="280" y1="58" x2="333" y2="58" marker-end="url(#ah-spl-static)"/><line class="dg-line" x1="425" y1="58" x2="478" y2="58" marker-end="url(#ah-spl-static)"/><text class="dg-t-strong" x="235" y="16" text-anchor="middle" style="font-size:14px">call 1</text><text class="dg-t-strong" x="380" y="16" text-anchor="middle" style="font-size:14px">call 2</text><text class="dg-t-strong" x="525" y="16" text-anchor="middle" style="font-size:14px">call 3</text><text class="dg-t-strong" x="10" y="58" text-anchor="start" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">static int count</text><rect class="dg-cell-c" x="190" y="40" width="90" height="36" rx="5"/><text class="dg-t-c" x="235" y="58" text-anchor="middle">0 → 1</text><rect class="dg-cell-c" x="335" y="40" width="90" height="36" rx="5"/><text class="dg-t-c" x="380" y="58" text-anchor="middle">1 → 2</text><rect class="dg-cell-c" x="480" y="40" width="90" height="36" rx="5"/><text class="dg-t-c" x="525" y="58" text-anchor="middle">2 → 3</text><text class="dg-t-strong" x="10" y="134" text-anchor="start" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">int count</text><rect class="dg-cell-b" x="190" y="116" width="90" height="36" rx="5"/><text class="dg-t-b" x="235" y="134" text-anchor="middle">0 → 1</text><text class="dg-t-muted" x="235" y="166" text-anchor="middle" style="font-size:12px">then destroyed</text><rect class="dg-cell-b" x="335" y="116" width="90" height="36" rx="5"/><text class="dg-t-b" x="380" y="134" text-anchor="middle">0 → 1</text><text class="dg-t-muted" x="380" y="166" text-anchor="middle" style="font-size:12px">then destroyed</text><rect class="dg-cell-b" x="480" y="116" width="90" height="36" rx="5"/><text class="dg-t-b" x="525" y="134" text-anchor="middle">0 → 1</text><text class="dg-t-muted" x="525" y="166" text-anchor="middle" style="font-size:12px">then destroyed</text></svg><figcaption>The static variable is one box that lasts for the whole program, so each call carries on from the last. The ordinary variable is a new box every time.</figcaption></figure>

The line `static int count = 0;` is not run again on each call. The variable is set up once, before the program starts, and it stays alive when the function returns.

## 4. Recursion

A **recursive** function calls itself. It needs:

1. A **base case** that returns without recursing.
2. A **recursive case** that moves towards the base case.

Missing the base case causes infinite recursion and a **stack overflow**.

**How to write one:** first answer the smallest case directly. Then assume the function already works for the smaller problem, and ask what is left to do. For factorial: if $(n-1)!$ is known, all that is left is to multiply by $n$.

```c
long long factorial(int n) {
    if (n <= 1) return 1;              // base case
    return n * factorial(n - 1);       // recursive case
}
```

**Trace of factorial(4):** `4 * factorial(3)` → `4 * 3 * factorial(2)` → `4 * 3 * 2 * factorial(1)` → `4 * 3 * 2 * 1` = 24. Each pending call waits on the **call stack** with its own `n`.

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,672px)" class="dg" viewBox="0 0 600 258" role="img" aria-labelledby="spl-stack-t"><title id="spl-stack-t">The call stack of factorial(4) at its deepest, with the values returned.</title><defs><marker id="ah-spl-stack" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-spl-stack-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-spl-stack-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><path class="dg-line-b" d="M410,60 H440 V92 H412" marker-end="url(#ah-spl-stack-b)"/><path class="dg-line-b" d="M410,110 H440 V142 H412" marker-end="url(#ah-spl-stack-b)"/><path class="dg-line-b" d="M410,160 H440 V192 H412" marker-end="url(#ah-spl-stack-b)"/><line class="dg-line" x1="150" y1="222" x2="150" y2="34" marker-end="url(#ah-spl-stack)"/><line class="dg-line-b" x1="300" y1="222" x2="300" y2="246" marker-end="url(#ah-spl-stack-b)"/><rect class="dg-cell-c" x="190" y="30" width="220" height="42" rx="4"/><text class="dg-t-c" x="300" y="51" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">n = 1: base case</text><text class="dg-t-b" x="450" y="76" style="font-size:13px">returns 1</text><rect class="dg-cell-a" x="190" y="80" width="220" height="42" rx="4"/><text class="dg-t-a" x="300" y="101" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">n = 2: 2 * factorial(1)</text><text class="dg-t-b" x="450" y="126" style="font-size:13px">returns 2 = 2 × 1</text><rect class="dg-cell-a" x="190" y="130" width="220" height="42" rx="4"/><text class="dg-t-a" x="300" y="151" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">n = 3: 3 * factorial(2)</text><text class="dg-t-b" x="450" y="176" style="font-size:13px">returns 6 = 3 × 2</text><rect class="dg-cell-a" x="190" y="180" width="220" height="42" rx="4"/><text class="dg-t-a" x="300" y="201" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">n = 4: 4 * factorial(3)</text><text class="dg-t-strong" x="138" y="120" text-anchor="end" style="font-size:14px">calls</text><text class="dg-t-muted" x="138" y="138" text-anchor="end" style="font-size:12.5px">pile up</text><text class="dg-t-b" x="312" y="238" style="font-size:13px">returns 24 = 4 × 6, the answer</text><text class="dg-t-muted" x="300" y="14" text-anchor="middle" style="font-size:12.5px">top of the stack</text></svg><figcaption>First the calls pile up, each waiting for the one above it. When the base case returns 1, the waiting multiplications finish from the top down: 1, 2, 6, 24.</figcaption></figure>

### Output order

Whether you print **before** or **after** the recursive call decides the order:

```c
void down(int n) {
    if (n == 0) return;
    printf("%d ", n);       // print, then recurse
    down(n - 1);
}

void up(int n) {
    if (n == 0) return;
    up(n - 1);              // recurse, then print
    printf("%d ", n);
}

down(3);   // 3 2 1
up(3);     // 1 2 3
```

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,717px)" class="dg" viewBox="0 0 640 250" role="img" aria-labelledby="spl-order-t"><title id="spl-order-t">down prints on the way in; up prints on the way out.</title><defs><marker id="ah-spl-order" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-spl-order-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-spl-order-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line-b" x1="94" y1="42" x2="94" y2="196" marker-end="url(#ah-spl-order-b)"/><line class="dg-line" x1="226" y1="196" x2="226" y2="42" marker-end="url(#ah-spl-order)"/><line class="dg-line" x1="414" y1="42" x2="414" y2="196" marker-end="url(#ah-spl-order)"/><line class="dg-line-b" x1="546" y1="196" x2="546" y2="42" marker-end="url(#ah-spl-order-b)"/><text class="dg-t-strong" x="160" y="14" text-anchor="middle" style="font-size:14px">down(3): print, then call</text><rect class="dg-cell-a" x="110" y="36" width="100" height="34" rx="5"/><text class="dg-t-a" x="160" y="53" text-anchor="middle" style="font-size:14px">n = 3</text><rect class="dg-cell-b" x="24" y="39" width="50" height="28" rx="5"/><text class="dg-t-b" x="49" y="53" text-anchor="middle" style="font-size:14px">3</text><rect class="dg-cell-a" x="110" y="80" width="100" height="34" rx="5"/><text class="dg-t-a" x="160" y="97" text-anchor="middle" style="font-size:14px">n = 2</text><rect class="dg-cell-b" x="24" y="83" width="50" height="28" rx="5"/><text class="dg-t-b" x="49" y="97" text-anchor="middle" style="font-size:14px">2</text><rect class="dg-cell-a" x="110" y="124" width="100" height="34" rx="5"/><text class="dg-t-a" x="160" y="141" text-anchor="middle" style="font-size:14px">n = 1</text><rect class="dg-cell-b" x="24" y="127" width="50" height="28" rx="5"/><text class="dg-t-b" x="49" y="141" text-anchor="middle" style="font-size:14px">1</text><rect class="dg-cell-dim" x="110" y="168" width="100" height="34" rx="5"/><text x="160" y="185" text-anchor="middle" style="font-size:14px">n = 0</text><text class="dg-t-b" x="160" y="230" text-anchor="middle">prints 3 2 1</text><text class="dg-t-strong" x="480" y="14" text-anchor="middle" style="font-size:14px">up(3): call, then print</text><rect class="dg-cell-a" x="430" y="36" width="100" height="34" rx="5"/><text class="dg-t-a" x="480" y="53" text-anchor="middle" style="font-size:14px">n = 3</text><rect class="dg-cell-b" x="566" y="39" width="50" height="28" rx="5"/><text class="dg-t-b" x="591" y="53" text-anchor="middle" style="font-size:14px">3</text><rect class="dg-cell-a" x="430" y="80" width="100" height="34" rx="5"/><text class="dg-t-a" x="480" y="97" text-anchor="middle" style="font-size:14px">n = 2</text><rect class="dg-cell-b" x="566" y="83" width="50" height="28" rx="5"/><text class="dg-t-b" x="591" y="97" text-anchor="middle" style="font-size:14px">2</text><rect class="dg-cell-a" x="430" y="124" width="100" height="34" rx="5"/><text class="dg-t-a" x="480" y="141" text-anchor="middle" style="font-size:14px">n = 1</text><rect class="dg-cell-b" x="566" y="127" width="50" height="28" rx="5"/><text class="dg-t-b" x="591" y="141" text-anchor="middle" style="font-size:14px">1</text><rect class="dg-cell-dim" x="430" y="168" width="100" height="34" rx="5"/><text x="480" y="185" text-anchor="middle" style="font-size:14px">n = 0</text><text class="dg-t-b" x="480" y="230" text-anchor="middle">prints 1 2 3</text></svg><figcaption>The left arrow is the trip down through the calls, the right arrow is the trip back. Code before the recursive call runs on the way down; code after it runs on the way back, in reverse order.</figcaption></figure>

### More examples

```c
int fib(int n) {                       // 0 1 1 2 3 5 8 ...
    if (n < 2) return n;
    return fib(n - 1) + fib(n - 2);    // two calls: exponential time
}

int sum_digits(int n) {
    if (n == 0) return 0;
    return n % 10 + sum_digits(n / 10);
}

void hanoi(int n, char from, char to, char via) {
    if (n == 0) return;
    hanoi(n - 1, from, via, to);
    printf("Move disc %d from %c to %c\n", n, from, to);
    hanoi(n - 1, via, to, from);
}                                      // 2^n - 1 moves
```

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,672px)" class="dg" viewBox="0 0 600 275" role="img" aria-labelledby="spl-fib-t"><title id="spl-fib-t">Call tree of fib(4) with fib(2) computed twice.</title><defs><marker id="ah-spl-fib" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-spl-fib-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-spl-fib-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line" x1="307.2" y1="43.1" x2="246.3" y2="80.9"/><line class="dg-line" x1="206.7" y1="111" x2="174.3" y2="141"/><line class="dg-line" x1="141.4" y1="178.3" x2="124.6" y2="201.7"/><line class="dg-line" x1="170.6" y1="178.3" x2="187.4" y2="201.7"/><line class="dg-line" x1="243.3" y1="111" x2="275.7" y2="141"/><line class="dg-line" x1="349.8" y1="43.1" x2="410.7" y2="80.9"/><line class="dg-line" x1="417.4" y1="114.3" x2="400.6" y2="137.7"/><line class="dg-line" x1="446.6" y1="114.3" x2="463.4" y2="137.7"/><circle class="dg-cell-c" cx="110" cy="222" r="25"/><text class="dg-t-c" x="110" y="222" text-anchor="middle" style="font-size:13px">f(1)</text><circle class="dg-cell-c" cx="202" cy="222" r="25"/><text class="dg-t-c" x="202" y="222" text-anchor="middle" style="font-size:13px">f(0)</text><circle class="dg-cell-b" cx="156" cy="158" r="25"/><text class="dg-t-b" x="156" y="158" text-anchor="middle" style="font-size:13px">f(2)</text><circle class="dg-cell-c" cx="294" cy="158" r="25"/><text class="dg-t-c" x="294" y="158" text-anchor="middle" style="font-size:13px">f(1)</text><circle class="dg-cell-a" cx="225" cy="94" r="25"/><text class="dg-t-a" x="225" y="94" text-anchor="middle" style="font-size:13px">f(3)</text><circle class="dg-cell-c" cx="386" cy="158" r="25"/><text class="dg-t-c" x="386" y="158" text-anchor="middle" style="font-size:13px">f(1)</text><circle class="dg-cell-c" cx="478" cy="158" r="25"/><text class="dg-t-c" x="478" y="158" text-anchor="middle" style="font-size:13px">f(0)</text><circle class="dg-cell-b" cx="432" cy="94" r="25"/><text class="dg-t-b" x="432" y="94" text-anchor="middle" style="font-size:13px">f(2)</text><circle class="dg-cell-a" cx="328.5" cy="30" r="25"/><text class="dg-t-a" x="328.5" y="30" text-anchor="middle" style="font-size:13px">f(4)</text></svg><ul class="dg-legend"><li><span class="dg-swatch b"></span>repeated work</li><li><span class="dg-swatch c"></span>base case</li></ul><figcaption>fib(4) needs 9 calls, and f(2) is worked out twice from scratch. For fib(40) the same waste grows to over 300 million calls.</figcaption></figure>

**Hanoi in words:** move the top $n - 1$ discs out of the way, move the biggest disc, then put the $n - 1$ discs back on top of it. The number of moves doubles and adds one each time: 1, 3, 7, 15, …

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,717px)" class="dg" viewBox="0 0 640 185" role="img" aria-labelledby="spl-hanoi-t"><title id="spl-hanoi-t">Towers of Hanoi with three discs in three stages.</title><defs><marker id="ah-spl-hanoi" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-spl-hanoi-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-spl-hanoi-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line" x1="8" y1="120" x2="150" y2="120"/><line class="dg-line" x1="32" y1="45" x2="32" y2="120"/><line class="dg-line" x1="79" y1="45" x2="79" y2="120"/><line class="dg-line" x1="126" y1="45" x2="126" y2="120"/><line class="dg-line" x1="168" y1="120" x2="310" y2="120"/><line class="dg-line" x1="192" y1="45" x2="192" y2="120"/><line class="dg-line" x1="239" y1="45" x2="239" y2="120"/><line class="dg-line" x1="286" y1="45" x2="286" y2="120"/><line class="dg-line" x1="328" y1="120" x2="470" y2="120"/><line class="dg-line" x1="352" y1="45" x2="352" y2="120"/><line class="dg-line" x1="399" y1="45" x2="399" y2="120"/><line class="dg-line" x1="446" y1="45" x2="446" y2="120"/><line class="dg-line" x1="488" y1="120" x2="630" y2="120"/><line class="dg-line" x1="512" y1="45" x2="512" y2="120"/><line class="dg-line" x1="559" y1="45" x2="559" y2="120"/><line class="dg-line" x1="606" y1="45" x2="606" y2="120"/><text class="dg-t-muted" x="32" y="136" text-anchor="middle" style="font-size:13px">A</text><rect class="dg-cell-b" x="11.5" y="102" width="41" height="17" rx="4"/><rect class="dg-cell-a" x="16" y="84" width="32" height="17" rx="4"/><rect class="dg-cell-a" x="20.5" y="66" width="23" height="17" rx="4"/><text class="dg-t-muted" x="79" y="136" text-anchor="middle" style="font-size:13px">B</text><text class="dg-t-muted" x="126" y="136" text-anchor="middle" style="font-size:13px">C</text><text class="dg-t-strong" x="79" y="20" text-anchor="middle" style="font-size:13.5px">start</text><text class="dg-t-muted" x="79" y="162" text-anchor="middle"></text><text class="dg-t-muted" x="192" y="136" text-anchor="middle" style="font-size:13px">A</text><rect class="dg-cell-b" x="171.5" y="102" width="41" height="17" rx="4"/><text class="dg-t-muted" x="239" y="136" text-anchor="middle" style="font-size:13px">B</text><rect class="dg-cell-a" x="223" y="102" width="32" height="17" rx="4"/><rect class="dg-cell-a" x="227.5" y="84" width="23" height="17" rx="4"/><text class="dg-t-muted" x="286" y="136" text-anchor="middle" style="font-size:13px">C</text><text class="dg-t-strong" x="239" y="20" text-anchor="middle" style="font-size:13.5px">1. top two to B</text><text class="dg-t-muted" x="239" y="162" text-anchor="middle">3 moves</text><text class="dg-t-muted" x="352" y="136" text-anchor="middle" style="font-size:13px">A</text><text class="dg-t-muted" x="399" y="136" text-anchor="middle" style="font-size:13px">B</text><rect class="dg-cell-a" x="383" y="102" width="32" height="17" rx="4"/><rect class="dg-cell-a" x="387.5" y="84" width="23" height="17" rx="4"/><text class="dg-t-muted" x="446" y="136" text-anchor="middle" style="font-size:13px">C</text><rect class="dg-cell-b" x="425.5" y="102" width="41" height="17" rx="4"/><text class="dg-t-strong" x="399" y="20" text-anchor="middle" style="font-size:13.5px">2. biggest to C</text><text class="dg-t-muted" x="399" y="162" text-anchor="middle">1 move</text><text class="dg-t-muted" x="512" y="136" text-anchor="middle" style="font-size:13px">A</text><text class="dg-t-muted" x="559" y="136" text-anchor="middle" style="font-size:13px">B</text><text class="dg-t-muted" x="606" y="136" text-anchor="middle" style="font-size:13px">C</text><rect class="dg-cell-b" x="585.5" y="102" width="41" height="17" rx="4"/><rect class="dg-cell-a" x="590" y="84" width="32" height="17" rx="4"/><rect class="dg-cell-a" x="594.5" y="66" width="23" height="17" rx="4"/><text class="dg-t-strong" x="559" y="20" text-anchor="middle" style="font-size:13.5px">3. top two to C</text><text class="dg-t-muted" x="559" y="162" text-anchor="middle">3 moves</text></svg><figcaption>hanoi(3, A, C, B). Steps 1 and 3 are the two recursive calls, each moving 2 discs; step 2 is the printf line. Total: 3 + 1 + 3 = 7 moves.</figcaption></figure>

Naive `fib` recomputes the same values repeatedly and takes exponential time; [dynamic programming](/algorithms/dynamic-programming/#1-why-storing-answers-matters) fixes this.

## 5. Recursion vs iteration

| | Recursion | Iteration |
|---|---|---|
| Code | Often shorter and closer to the mathematical definition | Can be longer |
| Memory | A stack frame per call | Constant |
| Speed | Function-call overhead | Usually faster |
| Risk | Stack overflow if too deep | Infinite loop if the condition is wrong |
| Natural for | Trees, divide and conquer, backtracking | Simple counting and accumulation |

Any recursion can be rewritten iteratively, using an explicit stack if necessary.

## Summary

- Declare functions with prototypes; parameters receive copies of the arguments (call by value).
- To change a caller's variable, pass its address and use a pointer parameter.
- Local `static` variables keep their value between calls and default to 0; global `static` limits visibility to the file; `extern` shares globals across files.
- Recursion needs a base case and progress towards it; printing before or after the recursive call reverses the output order.

## Check yourself

<details>
<summary>What does this print? int f(int n) { return n == 0 ? 0 : n + f(n - 1); } … printf("%d", f(4));</summary>

`10`: 4 + 3 + 2 + 1 + 0.
</details>

<details>
<summary>Why does swap(int a, int b) fail to swap the caller's variables?</summary>

C passes copies. The function swaps its own local copies, which are discarded when it returns.
</details>

<details>
<summary>What is the default initial value of a static local variable?</summary>

0 (all static-storage variables are zero-initialised). An automatic local variable starts with garbage.
</details>
