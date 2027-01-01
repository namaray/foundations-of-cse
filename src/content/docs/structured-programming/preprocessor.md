---
title: Preprocessor and Program Organisation
description: File inclusion, object-like and function-like macros and their pitfalls, conditional compilation and header guards, splitting programs across files, and command-line arguments with argc and argv.
sidebar:
  label: "9. Preprocessor and multi-file programs"
  order: 9
lesson:
  module: Programs and files
  prerequisites:
    - label: Functions and recursion
      link: /structured-programming/functions/
  outcomes:
    - Predict the expansion of a macro, including precedence pitfalls
    - Use conditional compilation and header guards
    - Split a program into header and source files
    - Read command-line arguments with argc and argv
  keyIdea: >-
    The preprocessor runs before the compiler and only manipulates **text**: it pastes in headers, replaces macros and keeps or drops code. Because a macro is pure text substitution, every parameter and the whole body need **parentheses**, or precedence will surprise you.
---

## 1. File inclusion

```c
#include <stdio.h>      // standard header: searched in the system directories
#include "student.h"    // your own header: searched in the current directory first
```

`#include` literally pastes the file's contents in place.

To see the result for yourself, run `gcc -E main.c`. It stops after preprocessing and prints the expanded code.

## 2. Macros

**Object-like macros** name constants:

```c
#define PI     3.14159
#define MAX    100
```

Don't put a semicolon at the end. With `#define MAX 100;`, the line `int a[MAX];` becomes `int a[100;];`, which doesn't compile.

**Function-like macros** take parameters:

```c
#define SQUARE(x)   ((x) * (x))
#define MAX2(a, b)  ((a) > (b) ? (a) : (b))
```

### The parentheses trap

```c
#define SQ_BAD(x)  x * x

SQ_BAD(2 + 3)   // expands to 2 + 3 * 2 + 3  =  11, not 25
SQUARE(2 + 3)   // expands to ((2 + 3) * (2 + 3))  =  25
```

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,672px)" class="dg" viewBox="0 0 600 235" role="img" aria-labelledby="spl-macro-t"><title id="spl-macro-t">The bad macro multiplies 3 by 2 first; the good macro adds first.</title><defs><marker id="ah-spl-macro" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-spl-macro-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-spl-macro-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line" x1="150" y1="34" x2="150" y2="64" marker-end="url(#ah-spl-macro)"/><line class="dg-line" x1="150" y1="101" x2="150" y2="122" marker-end="url(#ah-spl-macro)"/><line class="dg-line" x1="150" y1="159" x2="150" y2="180" marker-end="url(#ah-spl-macro)"/><line class="dg-line" x1="450" y1="34" x2="450" y2="64" marker-end="url(#ah-spl-macro)"/><line class="dg-line" x1="450" y1="101" x2="450" y2="122" marker-end="url(#ah-spl-macro)"/><line class="dg-line" x1="450" y1="159" x2="450" y2="180" marker-end="url(#ah-spl-macro)"/><text class="dg-t-strong" x="150" y="20" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:15px">SQ_BAD(2 + 3)</text><text class="dg-t-muted" x="162" y="48" style="font-size:12.5px">paste</text><rect class="dg-cell-a" x="50" y="67" width="200" height="34" rx="5"/><text class="dg-t-a" x="150" y="84" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">2 + 3 * 2 + 3</text><rect class="dg-cell" x="50" y="125" width="200" height="34" rx="5"/><text class="" x="150" y="142" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">2 + 6 + 3</text><rect class="dg-cell-b" x="110" y="183" width="80" height="38" rx="5"/><text class="dg-t-b" x="150" y="202" text-anchor="middle">11</text><text class="dg-t-strong" x="450" y="20" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:15px">SQUARE(2 + 3)</text><text class="dg-t-muted" x="462" y="48" style="font-size:12.5px">paste</text><rect class="dg-cell-a" x="350" y="67" width="200" height="34" rx="5"/><text class="dg-t-a" x="450" y="84" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">((2 + 3) * (2 + 3))</text><rect class="dg-cell" x="350" y="125" width="200" height="34" rx="5"/><text class="" x="450" y="142" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">5 * 5</text><rect class="dg-cell-c" x="410" y="183" width="80" height="38" rx="5"/><text class="dg-t-c" x="450" y="202" text-anchor="middle">25</text></svg><figcaption>The preprocessor only pastes text. On the left, the pasted 3 * 2 binds tighter than the additions around it. On the right, the brackets keep each 2 + 3 together.</figcaption></figure>

```c
#define DOUBLE_BAD(x)  (x) + (x)

10 * DOUBLE_BAD(3)   // 10 * (3) + (3)  =  33, not 60
```

**Rule:** put parentheses around **each parameter** and around the **whole body**.

**To expand a macro by hand**, copy the body and replace the parameter with the argument exactly as typed. Calculate nothing until the replacement is finished.

### The side-effect trap

```c
int i = 3;
int r = SQUARE(i++);   // ((i++) * (i++)): i modified twice, undefined behaviour
```

A function would evaluate its argument once; a macro pastes the expression wherever the parameter appears.

### Macros vs functions

| | Macro | Function |
|---|---|---|
| Processed by | Preprocessor (text substitution) | Compiler |
| Type checking | None | Yes |
| Speed | No call overhead | Call overhead (unless inlined) |
| Code size | Grows with each use | One copy |
| Arguments evaluated | Possibly several times | Exactly once |
| Debugging | Hard (you never see the expanded code) | Easy |

Modern C prefers `const` variables and `inline` functions for most of what macros used to do.

**Special operators:** `#x` turns a parameter into a string (`#define STR(x) #x`, so `STR(hello)` gives `"hello"`); `a ## b` pastes two tokens together.

## 3. Conditional compilation

```c
#define DEBUG

#ifdef DEBUG
    printf("x = %d\n", x);      // compiled only when DEBUG is defined
#endif

#if MAX > 50
    /* ... */
#elif MAX > 10
    /* ... */
#else
    /* ... */
#endif
```

Uses: debugging output, platform-specific code (`#ifdef _WIN32`), and **header guards**.

### Header guards

Stop a header's contents being included twice (which would cause "redefinition" errors):

```c
// student.h
#ifndef STUDENT_H
#define STUDENT_H

struct Student { int id; char name[50]; };
void print_student(const struct Student *s);

#endif
```

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,672px)" class="dg" viewBox="0 0 600 205" role="img" aria-labelledby="spl-guard-t"><title id="spl-guard-t">First include keeps the contents; second include skips them.</title><defs><marker id="ah-spl-guard" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-spl-guard-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-spl-guard-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line" x1="124" y1="50" x2="148" y2="50" marker-end="url(#ah-spl-guard)"/><line class="dg-line" x1="350" y1="50" x2="393" y2="50" marker-end="url(#ah-spl-guard)"/><line class="dg-line" x1="124" y1="150" x2="148" y2="150" marker-end="url(#ah-spl-guard)"/><line class="dg-line" x1="350" y1="150" x2="393" y2="150" marker-end="url(#ah-spl-guard)"/><rect class="dg-cell-a" x="8" y="30" width="116" height="40" rx="5"/><text class="dg-t-a" x="66" y="50" text-anchor="middle" style="font-size:13.5px">1st #include</text><path class="dg-cell-b" d="M150.0,50 L250,12.0 L350.0,50 L250,88.0 Z"/><text class="dg-t-b" x="250" y="50" text-anchor="middle" style="font-size:14px">STUDENT_H defined?</text><text class="dg-t-strong" x="370" y="37" text-anchor="middle" style="font-size:13px">no</text><rect class="dg-cell-c" x="395" y="30" width="198" height="40" rx="5"/><text class="dg-t-c" x="494" y="50" text-anchor="middle" style="font-size:13.5px">define it, keep contents</text><rect class="dg-cell-a" x="8" y="130" width="116" height="40" rx="5"/><text class="dg-t-a" x="66" y="150" text-anchor="middle" style="font-size:13.5px">2nd #include</text><path class="dg-cell-b" d="M150.0,150 L250,112.0 L350.0,150 L250,188.0 Z"/><text class="dg-t-b" x="250" y="150" text-anchor="middle" style="font-size:14px">STUDENT_H defined?</text><text class="dg-t-strong" x="370" y="137" text-anchor="middle" style="font-size:13px">yes</text><rect class="dg-cell-dim" x="395" y="130" width="198" height="40" rx="5"/><text x="494" y="150" text-anchor="middle" style="font-size:13.5px">skip to #endif</text></svg><figcaption>The same header included twice in one source file. The name STUDENT_H works as a note saying &quot;already done&quot;.</figcaption></figure>

`#pragma once` does the same thing on most compilers.

**How it works:** the first time, `STUDENT_H` is not defined, so the contents are kept and `STUDENT_H` gets defined. The second time it is already defined, so everything up to `#endif` is skipped.

## 4. Multi-file programs

Put **declarations** in a header (`.h`) and **definitions** in a source file (`.c`):

```c
// student.c
#include <stdio.h>
#include "student.h"

void print_student(const struct Student *s) {
    printf("%d %s\n", s->id, s->name);
}
```

```c
// main.c
#include "student.h"

int main(void) {
    struct Student s = {101, "Rina"};
    print_student(&s);
    return 0;
}
```

Compile and link together: `gcc main.c student.c -o app`. Each `.c` file is compiled separately into an object file; the **linker** joins them, matching calls to definitions.

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,694px)" class="dg" viewBox="0 0 620 240" role="img" aria-labelledby="spl-multi-t"><title id="spl-multi-t">main.c and student.c both include student.h, are compiled separately and then linked.</title><defs><marker id="ah-spl-multi" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-spl-multi-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-spl-multi-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line" x1="280" y1="50" x2="343" y2="50" marker-end="url(#ah-spl-multi)"/><line class="dg-line" x1="280" y1="178" x2="343" y2="178" marker-end="url(#ah-spl-multi)"/><line class="dg-line-b" x1="110" y1="92" x2="178" y2="54" marker-end="url(#ah-spl-multi-b)" stroke-dasharray="5 4"/><line class="dg-line-b" x1="110" y1="136" x2="178" y2="174" marker-end="url(#ah-spl-multi-b)" stroke-dasharray="5 4"/><line class="dg-line" x1="445" y1="54" x2="506" y2="90" marker-end="url(#ah-spl-multi)"/><line class="dg-line" x1="445" y1="174" x2="506" y2="138" marker-end="url(#ah-spl-multi)"/><rect class="dg-cell-b" x="20" y="92" width="110" height="44" rx="5"/><text class="dg-t-b" x="75" y="114" text-anchor="middle" style="font-size:14px">student.h</text><rect class="dg-cell-a" x="180" y="28" width="100" height="44" rx="5"/><text class="dg-t-a" x="230" y="50" text-anchor="middle" style="font-size:14px">main.c</text><rect class="dg-cell" x="345" y="28" width="100" height="44" rx="5"/><text x="395" y="50" text-anchor="middle" style="font-size:14px">main.o</text><text class="dg-t-muted" x="311" y="36" text-anchor="middle" style="font-size:12px">compile</text><rect class="dg-cell-a" x="180" y="156" width="100" height="44" rx="5"/><text class="dg-t-a" x="230" y="178" text-anchor="middle" style="font-size:14px">student.c</text><rect class="dg-cell" x="345" y="156" width="100" height="44" rx="5"/><text x="395" y="178" text-anchor="middle" style="font-size:14px">student.o</text><text class="dg-t-muted" x="311" y="164" text-anchor="middle" style="font-size:12px">compile</text><text class="dg-t-muted" x="75" y="76" text-anchor="middle" style="font-size:12px">included by both</text><rect class="dg-cell-c" x="505" y="92" width="95" height="44" rx="5"/><text class="dg-t-c" x="552.5" y="114" text-anchor="middle">app</text><text class="dg-t-muted" x="470" y="114" text-anchor="middle" style="font-size:12.5px">link</text><text class="dg-t-muted" x="230" y="86" text-anchor="middle" style="font-size:12px">calls print_student</text><text class="dg-t-muted" x="230" y="214" text-anchor="middle" style="font-size:12px">defines print_student</text></svg><figcaption>While compiling main.c, the compiler sees only the promise in student.h that print_student exists. The linker later connects the call in main.o to the real function in student.o.</figcaption></figure>

**Why not put definitions in the header?** Every `.c` file that includes it would get its own copy of the function, and the linker would report a "multiple definition" error. A declaration can be repeated safely.

- To share a **global variable**, define it in one `.c` file (`int count = 0;`) and declare it everywhere else with `extern int count;` (usually in the header).
- Mark helper functions and globals that other files shouldn't see as `static`.

## 5. Command-line arguments

```c
int main(int argc, char *argv[]) {
    printf("Program: %s\n", argv[0]);
    for (int i = 1; i < argc; i++)
        printf("Argument %d: %s\n", i, argv[i]);
    return 0;
}
```

Running `./app hello 42`:

| | Value |
|---|---|
| `argc` | 3 |
| `argv[0]` | `"./app"` (the program name) |
| `argv[1]` | `"hello"` |
| `argv[2]` | `"42"`, a **string**: convert with `atoi(argv[2])` or `strtol` |
| `argv[3]` | `NULL` |

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,627px)" class="dg" viewBox="0 0 560 215" role="img" aria-labelledby="spl-argv-t"><title id="spl-argv-t">argv for ./app hello 42: three strings and a final NULL.</title><defs><marker id="ah-spl-argv" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-spl-argv-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-spl-argv-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line-a" x1="187" y1="30" x2="288" y2="30" marker-end="url(#ah-spl-argv-a)"/><line class="dg-line-a" x1="187" y1="78" x2="288" y2="78" marker-end="url(#ah-spl-argv-a)"/><line class="dg-line-a" x1="187" y1="126" x2="288" y2="126" marker-end="url(#ah-spl-argv-a)"/><path class="dg-line" d="M58,14 h-8 v128 h8"/><text class="dg-t-strong" x="70" y="30" text-anchor="start" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">argv[0]</text><rect class="dg-cell-a" x="155" y="12" width="64" height="36" rx="0"/><circle class="dg-head-a" cx="187" cy="30" r="4.5"/><rect class="dg-cell" x="290" y="12" width="40" height="36" rx="0"/><text x="310" y="30" text-anchor="middle" style="font-size:14px">.</text><rect class="dg-cell" x="330" y="12" width="40" height="36" rx="0"/><text x="350" y="30" text-anchor="middle" style="font-size:14px">/</text><rect class="dg-cell" x="370" y="12" width="40" height="36" rx="0"/><text x="390" y="30" text-anchor="middle" style="font-size:14px">a</text><rect class="dg-cell" x="410" y="12" width="40" height="36" rx="0"/><text x="430" y="30" text-anchor="middle" style="font-size:14px">p</text><rect class="dg-cell" x="450" y="12" width="40" height="36" rx="0"/><text x="470" y="30" text-anchor="middle" style="font-size:14px">p</text><rect class="dg-cell-dim" x="490" y="12" width="40" height="36" rx="0"/><text x="510" y="30" text-anchor="middle" style="font-size:14px">\0</text><text class="dg-t-strong" x="70" y="78" text-anchor="start" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">argv[1]</text><rect class="dg-cell-a" x="155" y="60" width="64" height="36" rx="0"/><circle class="dg-head-a" cx="187" cy="78" r="4.5"/><rect class="dg-cell" x="290" y="60" width="40" height="36" rx="0"/><text x="310" y="78" text-anchor="middle" style="font-size:14px">h</text><rect class="dg-cell" x="330" y="60" width="40" height="36" rx="0"/><text x="350" y="78" text-anchor="middle" style="font-size:14px">e</text><rect class="dg-cell" x="370" y="60" width="40" height="36" rx="0"/><text x="390" y="78" text-anchor="middle" style="font-size:14px">l</text><rect class="dg-cell" x="410" y="60" width="40" height="36" rx="0"/><text x="430" y="78" text-anchor="middle" style="font-size:14px">l</text><rect class="dg-cell" x="450" y="60" width="40" height="36" rx="0"/><text x="470" y="78" text-anchor="middle" style="font-size:14px">o</text><rect class="dg-cell-dim" x="490" y="60" width="40" height="36" rx="0"/><text x="510" y="78" text-anchor="middle" style="font-size:14px">\0</text><text class="dg-t-strong" x="70" y="126" text-anchor="start" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">argv[2]</text><rect class="dg-cell-a" x="155" y="108" width="64" height="36" rx="0"/><circle class="dg-head-a" cx="187" cy="126" r="4.5"/><rect class="dg-cell" x="290" y="108" width="40" height="36" rx="0"/><text x="310" y="126" text-anchor="middle" style="font-size:14px">4</text><rect class="dg-cell" x="330" y="108" width="40" height="36" rx="0"/><text x="350" y="126" text-anchor="middle" style="font-size:14px">2</text><rect class="dg-cell-dim" x="370" y="108" width="40" height="36" rx="0"/><text x="390" y="126" text-anchor="middle" style="font-size:14px">\0</text><text class="dg-t-strong" x="70" y="174" text-anchor="start" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">argv[3]</text><rect class="dg-cell-dim" x="155" y="156" width="64" height="36" rx="0"/><text x="187" y="174" text-anchor="middle" style="font-size:13px">NULL</text><text class="dg-t-b" x="40" y="70" text-anchor="end" style="font-size:13px">argc</text><text class="dg-t-b" x="40" y="88" text-anchor="end" style="font-size:13px">= 3</text><text class="dg-t-b" x="420" y="126" style="font-size:12.5px">text, not a number</text></svg><figcaption>The shell splits the command at the spaces and hands your program an array of strings. Even 42 arrives as the characters 4 and 2.</figcaption></figure>

## Summary

- The preprocessor handles `#include`, `#define` and conditional compilation before compilation, working purely on text.
- Parenthesise every macro parameter and the whole body; avoid arguments with side effects.
- Macros have no type checking and may evaluate arguments more than once; prefer `const` and `inline` functions.
- Header guards (`#ifndef … #define … #endif`) prevent double inclusion.
- Declarations go in headers, definitions in `.c` files; share globals with `extern`.
- `argc` counts the arguments including the program name; `argv` holds them as strings.

## Check yourself

<details>
<summary>#define CUBE(x) x*x*x — what is CUBE(1+1)?</summary>

It expands to `1+1*1+1*1+1`, which is 4, not 8.
</details>

<details>
<summary>What is the purpose of a header guard?</summary>

To make sure a header's contents are processed only once per source file, even if it is included several times directly or indirectly, avoiding redefinition errors.
</details>

<details>
<summary>The command ./calc 5 + 3 is run. What is argc, and what type is argv[1]?</summary>

`argc` is 4 (`./calc`, `5`, `+`, `3`). `argv[1]` is the string `"5"` (a `char *`), not a number.
</details>
