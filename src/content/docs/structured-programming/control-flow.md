---
title: Control Flow
description: if-else and nested conditions, the switch statement and fall-through, while, do-while and for loops, break and continue, nested loops and pattern printing, and common loop traps.
sidebar:
  label: "2. Control flow"
  order: 2
lesson:
  module: Fundamentals
  prerequisites:
    - label: C basics
      link: /structured-programming/c-basics/
  outcomes:
    - Choose between if-else, switch and the three loop forms
    - Predict the output of switch statements with fall-through
    - Trace nested loops, including pattern-printing programs
    - Spot common loop bugs
  keyIdea: >-
    Structured programming builds every program from three constructs: **sequence**, **selection** (if, switch) and **repetition** (while, do-while, for). A switch **falls through** to the next case unless you write `break`, and a do-while loop always runs at least once.
---

## 1. Selection

```c
if (marks >= 80)
    printf("A+\n");
else if (marks >= 70)
    printf("A\n");
else
    printf("Below A\n");
```

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,672px)" class="dg" viewBox="0 0 600 205" role="img" aria-labelledby="spl-ladder-t"><title id="spl-ladder-t">if, else if, else tested in order for marks = 75.</title><defs><marker id="ah-spl-ladder" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-spl-ladder-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-spl-ladder-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line" x1="120" y1="50" x2="143" y2="50" marker-end="url(#ah-spl-ladder)"/><line class="dg-line-a" x1="286" y1="50" x2="327" y2="50" marker-end="url(#ah-spl-ladder-a)"/><line class="dg-line" x1="471" y1="50" x2="518" y2="50" marker-end="url(#ah-spl-ladder)"/><line class="dg-line" x1="215" y1="83" x2="215" y2="133" marker-end="url(#ah-spl-ladder)"/><line class="dg-line-a" x1="400" y1="83" x2="400" y2="133" marker-end="url(#ah-spl-ladder-a)"/><rect class="dg-cell" x="10" y="30" width="110" height="40" rx="5"/><text x="65" y="50" text-anchor="middle" style="font-size:14px">marks = 75</text><path class="dg-cell-b" d="M144.0,50 L215,17.0 L286.0,50 L215,83.0 Z"/><text class="dg-t-b" x="215" y="50" text-anchor="middle" style="font-size:14px">marks &gt;= 80</text><path class="dg-cell-b" d="M329.0,50 L400,17.0 L471.0,50 L400,83.0 Z"/><text class="dg-t-b" x="400" y="50" text-anchor="middle" style="font-size:14px">marks &gt;= 70</text><text class="dg-t-muted" x="306" y="36" text-anchor="middle" style="font-size:12.5px">false</text><text class="dg-t-muted" x="494" y="36" text-anchor="middle" style="font-size:12.5px">false</text><text class="dg-t-muted" x="224" y="108" style="font-size:12.5px">true</text><text class="dg-t-a" x="409" y="108" style="font-size:12.5px">true</text><rect class="dg-cell-dim" x="170" y="135" width="90" height="38" rx="5"/><text x="215" y="154" text-anchor="middle">A+</text><rect class="dg-cell-c" x="355" y="135" width="90" height="38" rx="5"/><text class="dg-t-c" x="400" y="154" text-anchor="middle">A</text><rect class="dg-cell-dim" x="520" y="31" width="72" height="38" rx="5"/><text x="556" y="50" text-anchor="middle" style="font-size:13px">Below A</text><text class="dg-t-muted" x="400" y="192" text-anchor="middle">the rest is skipped</text></svg><figcaption>The conditions are tested from left to right and only the first true one runs. That is why the second test needs no &quot;and less than 80&quot;: reaching it already means the first was false.</figcaption></figure>

**The dangling else:** an `else` belongs to the **nearest** unmatched `if`. Use braces to make your intention clear.

```c
if (a > 0)
    if (b > 0)
        printf("both positive");
else                      // belongs to "if (b > 0)", despite the indentation
    printf("?");
```

Trace it. With `a = 5, b = -1` it prints `?`. With `a = -1` it prints **nothing**: the inner `if` is never reached, and the `else` belongs to it.

**Conditional operator:** `max = (a > b) ? a : b;`

## 2. switch

```c
switch (grade) {
    case 'A': printf("Excellent\n"); break;
    case 'B':
    case 'C': printf("Good\n");      break;   // B and C share this code
    default:  printf("Try harder\n");
}
```

- The expression must be an **integer** type (including `char`); case labels must be **constants**.
- Without `break`, execution **falls through** into the next case.

**switch or if-else?** A `switch` compares one integer value with fixed constants. For ranges (`marks >= 80`), decimals or several variables, use if-else.

**Output prediction:**

```c
int x = 2;
switch (x) {
    case 1: printf("one ");
    case 2: printf("two ");
    case 3: printf("three ");
    default: printf("other");
}
```

Prints `two three other`: it jumps to case 2, then falls through every later case.

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,627px)" class="dg" viewBox="0 0 560 225" role="img" aria-labelledby="spl-switch-t"><title id="spl-switch-t">With x = 2 the switch jumps to case 2 and runs every line after it.</title><defs><marker id="ah-spl-switch" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-spl-switch-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-spl-switch-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line-b" x1="295" y1="103" x2="295" y2="113" marker-end="url(#ah-spl-switch-b)"/><line class="dg-line-b" x1="295" y1="153" x2="295" y2="163" marker-end="url(#ah-spl-switch-b)"/><line class="dg-line-b" x1="120" y1="84" x2="188" y2="84" marker-end="url(#ah-spl-switch-b)"/><rect class="dg-cell-dim" x="190" y="15" width="210" height="38" rx="4"/><text class="dg-t-muted" x="204" y="34" text-anchor="start" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">case 1:</text><text class="dg-t-muted" x="290" y="34" text-anchor="start" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:12.5px">print "one"</text><text class="dg-t-muted" x="415" y="34" style="font-size:14px">skipped</text><rect class="dg-cell-a" x="190" y="65" width="210" height="38" rx="4"/><text class="dg-t-a" x="204" y="84" text-anchor="start" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">case 2:</text><text class="dg-t-a" x="290" y="84" text-anchor="start" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:12.5px">print "two"</text><text class="dg-t-c" x="415" y="84" style="font-size:14px">runs</text><rect class="dg-cell-a" x="190" y="115" width="210" height="38" rx="4"/><text class="dg-t-a" x="204" y="134" text-anchor="start" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">case 3:</text><text class="dg-t-a" x="290" y="134" text-anchor="start" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:12.5px">print "three"</text><text class="dg-t-c" x="415" y="134" style="font-size:14px">runs</text><rect class="dg-cell-a" x="190" y="165" width="210" height="38" rx="4"/><text class="dg-t-a" x="204" y="184" text-anchor="start" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">default:</text><text class="dg-t-a" x="290" y="184" text-anchor="start" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:12.5px">print "other"</text><text class="dg-t-c" x="415" y="184" style="font-size:14px">runs</text><rect class="dg-cell-b" x="30" y="65" width="90" height="38" rx="5"/><text class="dg-t-b" x="75" y="84" text-anchor="middle">x = 2</text><text class="dg-t-b" x="154" y="70" text-anchor="middle" style="font-size:13px">jump</text><text class="dg-t-muted" x="478" y="140" style="font-size:12.5px">no break,</text><text class="dg-t-muted" x="478" y="158" style="font-size:12.5px">so it falls</text></svg><figcaption>A case label is only an entry point. Once inside, nothing stops the program at the next label except a break.</figcaption></figure>

## 3. Loops

| Loop | Condition checked | Runs at least once? | Typical use |
|---|---|---|---|
| `while (cond) { … }` | before each iteration | No | Unknown number of iterations |
| `do { … } while (cond);` | after each iteration | **Yes** | Menus, input validation |
| `for (init; cond; update) { … }` | before each iteration | No | Counting loops |

**Which loop should you pick?** If you know the number of repetitions, use `for`. If you repeat until something changes, use `while`. If the body must happen before you can test anything, such as asking for input, use `do-while`.

A `for` loop is just a `while` loop with its three parts in one place: `init; while (cond) { body; update; }`.

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,717px)" class="dg" viewBox="0 0 640 300" role="img" aria-labelledby="spl-loops-t"><title id="spl-loops-t">Flowcharts of while, do-while and for loops.</title><defs><marker id="ah-spl-loops" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-spl-loops-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-spl-loops-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line" x1="105" y1="28" x2="105" y2="58" marker-end="url(#ah-spl-loops)"/><line class="dg-line" x1="105" y1="116" x2="105" y2="158" marker-end="url(#ah-spl-loops)"/><path class="dg-line-a" d="M59,177 H28 V88 H53" marker-end="url(#ah-spl-loops-a)"/><path class="dg-line" d="M155,88 H185 V272" marker-end="url(#ah-spl-loops)"/><line class="dg-line" x1="315" y1="28" x2="315" y2="68" marker-end="url(#ah-spl-loops)"/><line class="dg-line" x1="315" y1="104" x2="315" y2="146" marker-end="url(#ah-spl-loops)"/><path class="dg-line-a" d="M265,176 H238 V87 H267" marker-end="url(#ah-spl-loops-a)"/><line class="dg-line" x1="315" y1="204" x2="315" y2="272" marker-end="url(#ah-spl-loops)"/><line class="dg-line" x1="525" y1="26" x2="525" y2="42" marker-end="url(#ah-spl-loops)"/><line class="dg-line" x1="525" y1="70" x2="525" y2="88" marker-end="url(#ah-spl-loops)"/><line class="dg-line" x1="525" y1="146" x2="525" y2="172" marker-end="url(#ah-spl-loops)"/><line class="dg-line" x1="525" y1="208" x2="525" y2="228" marker-end="url(#ah-spl-loops)"/><path class="dg-line-a" d="M479,247 H448 V118 H473" marker-end="url(#ah-spl-loops-a)"/><path class="dg-line" d="M575,118 H605 V272" marker-end="url(#ah-spl-loops)"/><text class="dg-t-strong" x="105" y="14" text-anchor="middle" style="font-size:16px">while</text><text class="dg-t-strong" x="315" y="14" text-anchor="middle" style="font-size:16px">do-while</text><text class="dg-t-strong" x="525" y="14" text-anchor="middle" style="font-size:16px">for</text><path class="dg-cell-b" d="M55.0,88 L105,60.0 L155.0,88 L105,116.0 Z"/><text class="dg-t-b" x="105" y="88" text-anchor="middle" style="font-size:14px">cond</text><rect class="dg-cell-a" x="59" y="160" width="92" height="34" rx="5"/><text class="dg-t-a" x="105" y="177" text-anchor="middle" style="font-size:14px">body</text><text class="dg-t-muted" x="114" y="137" style="font-size:12.5px">true</text><text class="dg-t-muted" x="170" y="75" text-anchor="middle" style="font-size:12.5px">false</text><rect class="dg-cell-a" x="269" y="70" width="92" height="34" rx="5"/><text class="dg-t-a" x="315" y="87" text-anchor="middle" style="font-size:14px">body</text><path class="dg-cell-b" d="M265.0,176 L315,148.0 L365.0,176 L315,204.0 Z"/><text class="dg-t-b" x="315" y="176" text-anchor="middle" style="font-size:14px">cond</text><text class="dg-t-muted" x="250" y="192" text-anchor="middle" style="font-size:12.5px">true</text><text class="dg-t-muted" x="324" y="228" style="font-size:12.5px">false</text><rect class="dg-cell" x="479" y="44" width="92" height="26" rx="5"/><text x="525" y="57" text-anchor="middle" style="font-size:14px">init</text><path class="dg-cell-b" d="M475.0,118 L525,90.0 L575.0,118 L525,146.0 Z"/><text class="dg-t-b" x="525" y="118" text-anchor="middle" style="font-size:14px">cond</text><rect class="dg-cell-a" x="479" y="174" width="92" height="34" rx="5"/><text class="dg-t-a" x="525" y="191" text-anchor="middle" style="font-size:14px">body</text><rect class="dg-cell" x="479" y="230" width="92" height="34" rx="5"/><text x="525" y="247" text-anchor="middle" style="font-size:14px">update</text><text class="dg-t-muted" x="534" y="159" style="font-size:12.5px">true</text><text class="dg-t-muted" x="590" y="105" text-anchor="middle" style="font-size:12.5px">false</text><text class="dg-t-c" x="185" y="286" text-anchor="middle" style="font-size:13px">exit</text><text class="dg-t-c" x="315" y="286" text-anchor="middle" style="font-size:13px">exit</text><text class="dg-t-c" x="605" y="286" text-anchor="middle" style="font-size:13px">exit</text></svg><figcaption>Follow the arrows from the top. In while and for you meet the condition before the body, so the body may never run. In do-while you meet the body first, so it always runs once.</figcaption></figure>

```c
// sum of digits of n
int sum = 0;
while (n > 0) {
    sum += n % 10;   // last digit
    n /= 10;         // remove it
}
```

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,627px)" class="dg" viewBox="0 0 560 205" role="img" aria-labelledby="spl-digits-t"><title id="spl-digits-t">Trace of the sum-of-digits loop for n = 527.</title><defs><marker id="ah-spl-digits" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-spl-digits-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-spl-digits-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><path class="dg-line-a" d="M500,53 H525 V76 H70 V99 H88" marker-end="url(#ah-spl-digits-a)"/><path class="dg-line-a" d="M500,99 H525 V122 H70 V145 H88" marker-end="url(#ah-spl-digits-a)"/><text class="dg-t-strong" x="130" y="18" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">n</text><text class="dg-t-strong" x="240" y="18" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">n % 10</text><text class="dg-t-strong" x="350" y="18" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">sum</text><text class="dg-t-strong" x="460" y="18" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">n / 10</text><text class="dg-t-muted" x="8" y="53">round 1</text><rect class="dg-cell" x="90" y="35" width="80" height="36" rx="3"/><text x="130" y="53" text-anchor="middle">527</text><rect class="dg-cell-b" x="200" y="35" width="80" height="36" rx="3"/><text class="dg-t-b" x="240" y="53" text-anchor="middle">7</text><rect class="dg-cell-c" x="310" y="35" width="80" height="36" rx="3"/><text class="dg-t-c" x="350" y="53" text-anchor="middle">7</text><rect class="dg-cell-a" x="420" y="35" width="80" height="36" rx="3"/><text class="dg-t-a" x="460" y="53" text-anchor="middle">52</text><text class="dg-t-muted" x="8" y="99">round 2</text><rect class="dg-cell" x="90" y="81" width="80" height="36" rx="3"/><text x="130" y="99" text-anchor="middle">52</text><rect class="dg-cell-b" x="200" y="81" width="80" height="36" rx="3"/><text class="dg-t-b" x="240" y="99" text-anchor="middle">2</text><rect class="dg-cell-c" x="310" y="81" width="80" height="36" rx="3"/><text class="dg-t-c" x="350" y="99" text-anchor="middle">9</text><rect class="dg-cell-a" x="420" y="81" width="80" height="36" rx="3"/><text class="dg-t-a" x="460" y="99" text-anchor="middle">5</text><text class="dg-t-muted" x="8" y="145">round 3</text><rect class="dg-cell" x="90" y="127" width="80" height="36" rx="3"/><text x="130" y="145" text-anchor="middle">5</text><rect class="dg-cell-b" x="200" y="127" width="80" height="36" rx="3"/><text class="dg-t-b" x="240" y="145" text-anchor="middle">5</text><rect class="dg-cell-c" x="310" y="127" width="80" height="36" rx="3"/><text class="dg-t-c" x="350" y="145" text-anchor="middle">14</text><rect class="dg-cell-a" x="420" y="127" width="80" height="36" rx="3"/><text class="dg-t-a" x="460" y="145" text-anchor="middle">0</text><text class="dg-t-strong" x="280" y="190" text-anchor="middle" style="font-size:14px">n is 0, so the loop stops with sum = 14</text></svg><figcaption>Adding the digits of 527. Each round takes the last digit (amber), adds it to the sum (teal), and passes the shortened number (blue) to the next round.</figcaption></figure>

`n % 10` reads the last digit and `n / 10` throws it away. This pair solves most digit questions: sum, count, reverse, palindrome.

```c
// keep asking until the input is valid
do {
    printf("Enter 1-5: ");
    scanf("%d", &choice);
} while (choice < 1 || choice > 5);
```

**break and continue:** `break` leaves the innermost loop (or switch) at once; `continue` skips the rest of this iteration and goes to the next (in a `for` loop, the update still runs).

```c
for (int i = 1; i <= 10; i++) {
    if (i % 2 == 0) continue;   // skip even numbers
    if (i > 7) break;           // stop after 7
    printf("%d ", i);           // prints 1 3 5 7
}
```

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,694px)" class="dg" viewBox="0 0 620 145" role="img" aria-labelledby="spl-break-t"><title id="spl-break-t">The loop from 1 to 10: even numbers skipped, odd printed, break at 9.</title><defs><marker id="ah-spl-break" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-spl-break-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-spl-break-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line" x1="70" y1="51" x2="77" y2="51"/><line class="dg-line" x1="128" y1="51" x2="135" y2="51"/><line class="dg-line" x1="186" y1="51" x2="193" y2="51"/><line class="dg-line" x1="244" y1="51" x2="251" y2="51"/><line class="dg-line" x1="302" y1="51" x2="309" y2="51"/><line class="dg-line" x1="360" y1="51" x2="367" y2="51"/><line class="dg-line" x1="418" y1="51" x2="425" y2="51"/><line class="dg-line" x1="476" y1="51" x2="483" y2="51"/><rect class="dg-cell-c" x="20" y="30" width="50" height="42" rx="5"/><text class="dg-t-c" x="45" y="51" text-anchor="middle">1</text><text class="dg-t-c" x="45" y="89" text-anchor="middle" style="font-size:12.5px">print</text><rect class="dg-cell-dim" x="78" y="30" width="50" height="42" rx="5"/><text x="103" y="51" text-anchor="middle">2</text><text class="dg-t-muted" x="103" y="89" text-anchor="middle" style="font-size:12.5px">skip</text><rect class="dg-cell-c" x="136" y="30" width="50" height="42" rx="5"/><text class="dg-t-c" x="161" y="51" text-anchor="middle">3</text><text class="dg-t-c" x="161" y="89" text-anchor="middle" style="font-size:12.5px">print</text><rect class="dg-cell-dim" x="194" y="30" width="50" height="42" rx="5"/><text x="219" y="51" text-anchor="middle">4</text><text class="dg-t-muted" x="219" y="89" text-anchor="middle" style="font-size:12.5px">skip</text><rect class="dg-cell-c" x="252" y="30" width="50" height="42" rx="5"/><text class="dg-t-c" x="277" y="51" text-anchor="middle">5</text><text class="dg-t-c" x="277" y="89" text-anchor="middle" style="font-size:12.5px">print</text><rect class="dg-cell-dim" x="310" y="30" width="50" height="42" rx="5"/><text x="335" y="51" text-anchor="middle">6</text><text class="dg-t-muted" x="335" y="89" text-anchor="middle" style="font-size:12.5px">skip</text><rect class="dg-cell-c" x="368" y="30" width="50" height="42" rx="5"/><text class="dg-t-c" x="393" y="51" text-anchor="middle">7</text><text class="dg-t-c" x="393" y="89" text-anchor="middle" style="font-size:12.5px">print</text><rect class="dg-cell-dim" x="426" y="30" width="50" height="42" rx="5"/><text x="451" y="51" text-anchor="middle">8</text><text class="dg-t-muted" x="451" y="89" text-anchor="middle" style="font-size:12.5px">skip</text><rect class="dg-cell-b" x="484" y="30" width="50" height="42" rx="5"/><text class="dg-t-b" x="509" y="51" text-anchor="middle">9</text><text class="dg-t-b" x="509" y="89" text-anchor="middle" style="font-size:12.5px">break</text><rect class="dg-cell-dim" x="542" y="30" width="50" height="42" rx="5"/><text x="567" y="51" text-anchor="middle">10</text><text class="dg-t-muted" x="567" y="89" text-anchor="middle" style="font-size:12.5px">never</text><text class="dg-t-strong" x="310" y="125" text-anchor="middle">output: 1 3 5 7</text></svg><figcaption>The value 8 is skipped by continue before the break test is reached, so the loop actually ends at 9. The value 10 is never looked at.</figcaption></figure>

## 4. Nested loops and patterns

The outer loop picks the **row**; the inner loop prints that row's contents.

**For any pattern question**, number the rows, count the spaces and symbols in each, and find a formula in terms of the row number $i$. Each formula becomes one inner loop.

```c
for (int i = 1; i <= 4; i++) {
    for (int j = 1; j <= i; j++)
        printf("* ");
    printf("\n");
}
```

```text
*
* *
* * *
* * * *
```

**Right-aligned pyramid:** print $n - i$ spaces, then $2i - 1$ stars on row $i$.

```c
for (int i = 1; i <= n; i++) {
    for (int s = 1; s <= n - i; s++) printf(" ");
    for (int k = 1; k <= 2 * i - 1; k++) printf("*");
    printf("\n");
}
```

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,627px)" class="dg" viewBox="0 0 560 210" role="img" aria-labelledby="spl-pyramid-t"><title id="spl-pyramid-t">Pyramid for n = 4 with the number of spaces and stars in each row.</title><defs><marker id="ah-spl-pyramid" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-spl-pyramid-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-spl-pyramid-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><text class="dg-t-strong" x="40" y="16" text-anchor="middle" style="font-size:14px">i</text><text class="dg-t-strong" x="380" y="16" text-anchor="middle" style="font-size:14px">spaces</text><text class="dg-t-strong" x="475" y="16" text-anchor="middle" style="font-size:14px">stars</text><text class="dg-t-muted" x="380" y="34" text-anchor="middle" style="font-size:12.5px">n − i</text><text class="dg-t-muted" x="475" y="34" text-anchor="middle" style="font-size:12.5px">2i − 1</text><text class="dg-t-strong" x="40" y="63" text-anchor="middle">1</text><rect class="dg-cell-dim" x="75" y="46" width="34" height="34" rx="3"/><text x="92" y="63" text-anchor="middle" style="font-size:18px">·</text><rect class="dg-cell-dim" x="111" y="46" width="34" height="34" rx="3"/><text x="128" y="63" text-anchor="middle" style="font-size:18px">·</text><rect class="dg-cell-dim" x="147" y="46" width="34" height="34" rx="3"/><text x="164" y="63" text-anchor="middle" style="font-size:18px">·</text><rect class="dg-cell-a" x="183" y="46" width="34" height="34" rx="3"/><text class="dg-t-a" x="200" y="63" text-anchor="middle" style="font-size:18px">*</text><text x="380" y="63" text-anchor="middle">3</text><text class="dg-t-a" x="475" y="63" text-anchor="middle">1</text><text class="dg-t-strong" x="40" y="102" text-anchor="middle">2</text><rect class="dg-cell-dim" x="75" y="85" width="34" height="34" rx="3"/><text x="92" y="102" text-anchor="middle" style="font-size:18px">·</text><rect class="dg-cell-dim" x="111" y="85" width="34" height="34" rx="3"/><text x="128" y="102" text-anchor="middle" style="font-size:18px">·</text><rect class="dg-cell-a" x="147" y="85" width="34" height="34" rx="3"/><text class="dg-t-a" x="164" y="102" text-anchor="middle" style="font-size:18px">*</text><rect class="dg-cell-a" x="183" y="85" width="34" height="34" rx="3"/><text class="dg-t-a" x="200" y="102" text-anchor="middle" style="font-size:18px">*</text><rect class="dg-cell-a" x="219" y="85" width="34" height="34" rx="3"/><text class="dg-t-a" x="236" y="102" text-anchor="middle" style="font-size:18px">*</text><text x="380" y="102" text-anchor="middle">2</text><text class="dg-t-a" x="475" y="102" text-anchor="middle">3</text><text class="dg-t-strong" x="40" y="141" text-anchor="middle">3</text><rect class="dg-cell-dim" x="75" y="124" width="34" height="34" rx="3"/><text x="92" y="141" text-anchor="middle" style="font-size:18px">·</text><rect class="dg-cell-a" x="111" y="124" width="34" height="34" rx="3"/><text class="dg-t-a" x="128" y="141" text-anchor="middle" style="font-size:18px">*</text><rect class="dg-cell-a" x="147" y="124" width="34" height="34" rx="3"/><text class="dg-t-a" x="164" y="141" text-anchor="middle" style="font-size:18px">*</text><rect class="dg-cell-a" x="183" y="124" width="34" height="34" rx="3"/><text class="dg-t-a" x="200" y="141" text-anchor="middle" style="font-size:18px">*</text><rect class="dg-cell-a" x="219" y="124" width="34" height="34" rx="3"/><text class="dg-t-a" x="236" y="141" text-anchor="middle" style="font-size:18px">*</text><rect class="dg-cell-a" x="255" y="124" width="34" height="34" rx="3"/><text class="dg-t-a" x="272" y="141" text-anchor="middle" style="font-size:18px">*</text><text x="380" y="141" text-anchor="middle">1</text><text class="dg-t-a" x="475" y="141" text-anchor="middle">5</text><text class="dg-t-strong" x="40" y="180" text-anchor="middle">4</text><rect class="dg-cell-a" x="75" y="163" width="34" height="34" rx="3"/><text class="dg-t-a" x="92" y="180" text-anchor="middle" style="font-size:18px">*</text><rect class="dg-cell-a" x="111" y="163" width="34" height="34" rx="3"/><text class="dg-t-a" x="128" y="180" text-anchor="middle" style="font-size:18px">*</text><rect class="dg-cell-a" x="147" y="163" width="34" height="34" rx="3"/><text class="dg-t-a" x="164" y="180" text-anchor="middle" style="font-size:18px">*</text><rect class="dg-cell-a" x="183" y="163" width="34" height="34" rx="3"/><text class="dg-t-a" x="200" y="180" text-anchor="middle" style="font-size:18px">*</text><rect class="dg-cell-a" x="219" y="163" width="34" height="34" rx="3"/><text class="dg-t-a" x="236" y="180" text-anchor="middle" style="font-size:18px">*</text><rect class="dg-cell-a" x="255" y="163" width="34" height="34" rx="3"/><text class="dg-t-a" x="272" y="180" text-anchor="middle" style="font-size:18px">*</text><rect class="dg-cell-a" x="291" y="163" width="34" height="34" rx="3"/><text class="dg-t-a" x="308" y="180" text-anchor="middle" style="font-size:18px">*</text><text x="380" y="180" text-anchor="middle">0</text><text class="dg-t-a" x="475" y="180" text-anchor="middle">7</text></svg><figcaption>The pyramid for n = 4, drawn as a grid. Dashed squares are the spaces printed by the first inner loop; blue squares are the stars printed by the second.</figcaption></figure>

The spaces shrink by 1 each row, so they are $n - i$. The stars go 1, 3, 5, 7, so they are $2i - 1$.

Total work for nested loops multiplies: two nested loops of $n$ iterations each run the inner body $n^2$ times (see [complexity analysis](/data-structures/complexity-analysis/#3-counting-steps-in-code)).

## 5. Classic programs

- **Prime test:** check divisors from 2 up to $\sqrt{n}$; if none divides $n$, it is prime.
- **GCD** (Euclid): `while (b != 0) { int t = b; b = a % b; a = t; }`, and the answer is `a`.
- **Reverse a number:** `rev = rev * 10 + n % 10; n /= 10;` in a loop.
- **Fibonacci series:** keep the last two terms and add them.
- **Factorial:** multiply 1 × 2 × … × $n$ (use `long long`, since 13! overflows a 32-bit `int`).

**Why stop at $\sqrt{n}$ in the prime test?** If $n = a \times b$, the smaller factor is at most $\sqrt{n}$. For 36 the pairs are 2 × 18, 3 × 12, 4 × 9 and 6 × 6: nothing new appears after 6.

**Euclid traced for 48 and 18:** (48, 18) → (18, 12) → (12, 6) → (6, 0), so the GCD is **6**. Each step keeps `b` and the remainder `a % b`.

## 6. Common traps

| Code | Problem |
|---|---|
| `for (i = 0; i < 10; i++);` | The `;` is an empty loop body: the block after it runs once |
| `while (i < 10) { … }` with no change to `i` | Infinite loop |
| `if (x = 0)` | Assigns 0, so the condition is always false |
| `for (i = 0; i <= n; i++)` over an array of size `n` | Off-by-one: reads past the end |
| `float f = 0.1; while (f != 1.0) f += 0.1;` | Never exactly 1.0, so it may never stop; compare floats with a tolerance |

The last one happens because 0.1 has no exact binary form, just as 1/3 has no exact decimal form. The tiny errors add up. Test `fabs(f - 1.0) < 0.0001` instead.

## Summary

- Structured programs use only sequence, selection and repetition; `else` binds to the nearest `if`.
- `switch` works on integer expressions with constant cases and falls through without `break`.
- `while` and `for` check first; `do-while` checks last, so it runs at least once.
- `break` exits the loop; `continue` jumps to the next iteration.
- Nested loops: the outer loop chooses rows, the inner loop fills them.

## Check yourself

<details>
<summary>How many times does this loop run? for (int i = 0; i < 10; i += 3)</summary>

4 times: i = 0, 3, 6, 9.
</details>

<details>
<summary>What does this print? int i = 0; do { printf("%d ", i); } while (i++ < 2);</summary>

`0 1 2`. The test `i++ < 2` compares the old value (0, 1, then 2) before incrementing; when it compares 2 < 2 the loop stops.
</details>

<details>
<summary>Can a switch case use a range like case 1..5 in standard C?</summary>

No. Standard C needs one constant per case label; list several labels (`case 1: case 2: …`) or use if-else. (Ranges are a GCC extension.)
</details>
