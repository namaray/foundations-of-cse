---
title: C Basics
description: Structure of a C program and how it is compiled, data types and their sizes, variables and constants, printf and scanf format specifiers, operators and precedence, and type conversion, with the classic output-prediction traps.
sidebar:
  label: "1. C basics"
  order: 1
lesson:
  module: Fundamentals
  outcomes:
    - Describe the steps from C source code to a running program
    - Choose suitable data types and format specifiers
    - Evaluate expressions using precedence, associativity and integer arithmetic rules
    - Predict the output of programs using increment operators and type conversion
  keyIdea: >-
    A C program is a set of functions starting at **main**, translated by the preprocessor, compiler, assembler and linker into an executable. Most beginner bugs come from three things: **integer division**, **operator precedence**, and the difference between **i++** and **++i**.
---

## 1. Program structure

```c
#include <stdio.h>          // preprocessor: include the standard I/O header

int main(void) {            // execution starts here
    int age = 20;           // declaration with initialisation
    printf("Age: %d\n", age);
    return 0;               // 0 tells the operating system "success"
}
```

**From source to executable:**

| Step | Tool | Output |
|---|---|---|
| Preprocessing | Preprocessor | Expands `#include` and `#define`, removes comments (`.i`) |
| Compilation | Compiler | Assembly code (`.s`); syntax and type errors are found here |
| Assembly | Assembler | Object code (`.o` / `.obj`) |
| Linking | Linker | Executable, combining object files and library code such as `printf` |

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,717px)" class="dg" viewBox="0 0 640 190" role="img" aria-labelledby="spl-build-t"><title id="spl-build-t">hello.c passes through the preprocessor, compiler, assembler and linker to become an executable.</title><defs><marker id="ah-spl-build" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-spl-build-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-spl-build-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line-a" x1="84" y1="69" x2="141" y2="69" marker-end="url(#ah-spl-build-a)"/><line class="dg-line-a" x1="219" y1="69" x2="276" y2="69" marker-end="url(#ah-spl-build-a)"/><line class="dg-line-a" x1="354" y1="69" x2="411" y2="69" marker-end="url(#ah-spl-build-a)"/><line class="dg-line-a" x1="489" y1="69" x2="546" y2="69" marker-end="url(#ah-spl-build-a)"/><line class="dg-line-b" x1="510" y1="142" x2="510" y2="73" marker-end="url(#ah-spl-build-b)"/><rect class="dg-cell" x="8" y="50" width="76" height="38" rx="5"/><text x="46" y="69" text-anchor="middle" style="font-size:14px">hello.c</text><text class="dg-t-a" x="112" y="30" text-anchor="middle" style="font-size:12.5px">Preprocessor</text><rect class="dg-cell" x="143" y="50" width="76" height="38" rx="5"/><text x="181" y="69" text-anchor="middle" style="font-size:14px">hello.i</text><text class="dg-t-a" x="247" y="30" text-anchor="middle" style="font-size:12.5px">Compiler</text><rect class="dg-cell" x="278" y="50" width="76" height="38" rx="5"/><text x="316" y="69" text-anchor="middle" style="font-size:14px">hello.s</text><text class="dg-t-a" x="382" y="30" text-anchor="middle" style="font-size:12.5px">Assembler</text><rect class="dg-cell" x="413" y="50" width="76" height="38" rx="5"/><text x="451" y="69" text-anchor="middle" style="font-size:14px">hello.o</text><text class="dg-t-a" x="517" y="30" text-anchor="middle" style="font-size:12.5px">Linker</text><rect class="dg-cell-c" x="548" y="50" width="76" height="38" rx="5"/><text class="dg-t-c" x="586" y="69" text-anchor="middle" style="font-size:14px">hello</text><text class="dg-t-muted" x="46" y="106" text-anchor="middle" style="font-size:12px">your code</text><text class="dg-t-muted" x="181" y="106" text-anchor="middle" style="font-size:12px">plain C</text><text class="dg-t-muted" x="316" y="106" text-anchor="middle" style="font-size:12px">assembly</text><text class="dg-t-muted" x="451" y="106" text-anchor="middle" style="font-size:12px">machine code</text><text class="dg-t-muted" x="586" y="106" text-anchor="middle" style="font-size:12px">program</text><rect class="dg-cell-b" x="440" y="142" width="140" height="34" rx="5"/><text class="dg-t-b" x="510" y="159" text-anchor="middle" style="font-size:13px">library (printf)</text></svg><figcaption>Each tool reads the file on its left and produces the one on its right. The linker also adds library code such as printf, which you never wrote yourself.</figcaption></figure>

`gcc hello.c -o hello` does all four steps.

Knowing the steps helps you read error messages. A missing semicolon is a **compiler** error. Calling a function that is declared but never defined gets past the compiler and fails at the **linker** (`undefined reference`).

## 2. Data types

| Type | Typical size | Typical range | Format specifier |
|---|---|---|---|
| `char` | 1 byte | −128 to 127 (or 0 to 255) | `%c` (character), `%d` (number) |
| `short` | 2 bytes | −32,768 to 32,767 | `%hd` |
| `int` | 4 bytes | about ±2.1 × 10⁹ | `%d` |
| `long` | 4 or 8 bytes | | `%ld` |
| `long long` | 8 bytes | about ±9.2 × 10¹⁸ | `%lld` |
| `float` | 4 bytes | about 7 significant digits | `%f` |
| `double` | 8 bytes | about 15 significant digits | `%lf` in `scanf`, `%f` in `printf` |
| unsigned versions | same | 0 upwards | `%u` |

Sizes are **implementation-defined**; C only guarantees minimums (for example, `int` is at least 16 bits). Use `sizeof` to check: `printf("%zu", sizeof(int));`.

Other useful specifiers: `%x` (hex), `%o` (octal), `%e` (scientific), `%s` (string), `%p` (pointer), `%%` (a literal %). Width and precision: `%5d` (width 5), `%.2f` (2 decimal places), `%-10s` (left-justified).

## 3. Variables and constants

- A **variable** is a named memory location; it must be **declared** before use.
- An uninitialised local variable holds **garbage** (whatever was in that memory).
- Names may contain letters, digits and `_`, cannot start with a digit, are case-sensitive, and cannot be keywords.

**Think of a variable as a labelled box.** The type decides how many bytes the box has and how the bits inside are read. That is why the same byte, 65, prints as `65` with `%d` and as `A` with `%c`.

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,672px)" class="dg" viewBox="0 0 600 170" role="img" aria-labelledby="spl-sizes-t"><title id="spl-sizes-t">char takes 1 byte, int 4 bytes and double 8 bytes.</title><defs><marker id="ah-spl-sizes" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-spl-sizes-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-spl-sizes-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><text class="dg-t-strong" x="15" y="32" text-anchor="start" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">char c = 'A'</text><rect class="dg-cell-a" x="175" y="15" width="38" height="34" rx="2"/><text class="dg-t-muted" x="225" y="32">1 byte</text><text class="dg-t-strong" x="15" y="82" text-anchor="start" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">int age = 20</text><rect class="dg-cell-b" x="175" y="65" width="38" height="34" rx="2"/><rect class="dg-cell-b" x="213" y="65" width="38" height="34" rx="2"/><rect class="dg-cell-b" x="251" y="65" width="38" height="34" rx="2"/><rect class="dg-cell-b" x="289" y="65" width="38" height="34" rx="2"/><text class="dg-t-muted" x="339" y="82">4 bytes</text><text class="dg-t-strong" x="15" y="132" text-anchor="start" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">double x = 3.75</text><rect class="dg-cell-c" x="175" y="115" width="38" height="34" rx="2"/><rect class="dg-cell-c" x="213" y="115" width="38" height="34" rx="2"/><rect class="dg-cell-c" x="251" y="115" width="38" height="34" rx="2"/><rect class="dg-cell-c" x="289" y="115" width="38" height="34" rx="2"/><rect class="dg-cell-c" x="327" y="115" width="38" height="34" rx="2"/><rect class="dg-cell-c" x="365" y="115" width="38" height="34" rx="2"/><rect class="dg-cell-c" x="403" y="115" width="38" height="34" rx="2"/><rect class="dg-cell-c" x="441" y="115" width="38" height="34" rx="2"/><text class="dg-t-muted" x="491" y="132">8 bytes</text></svg><figcaption>Each small square is one byte. A bigger type uses more bytes, so it can hold a larger range or more digits.</figcaption></figure>

Constants: `const int MAX = 100;` (a read-only variable), `#define PI 3.14159` (text replacement by the preprocessor), and literals such as `42`, `3.14f`, `'A'`, `"text"`, `0x1F` (hex), `017` (octal: **15**, not 17).

## 4. Input and output

```c
int n;
float x;
scanf("%d %f", &n, &x);     // & passes the variable's address
printf("n = %d, x = %.2f\n", n, x);
```

Forgetting `&` in `scanf` is a classic bug (except for strings, since an array name is already an address). `scanf("%c", ...)` reads the leftover newline from a previous input; `scanf(" %c", ...)` with a space skips it.

- **Why `&`?** C gives functions copies. `scanf("%d", n)` would hand over a copy of the value in `n`, which is no help for storing an answer. `&n` says *where* to put it.
- **Why a leftover newline?** When you type `5` and press Enter, the input holds `5` and then `\n`. `%d` takes only the `5`, so the next `%c` picks up the `\n`.

## 5. Operators and precedence

| Precedence (high to low) | Operators | Associativity |
|---|---|---|
| 1 | `()` `[]` `->` `.` postfix `++` `--` | left to right |
| 2 | unary `+ -` `!` `~` prefix `++ --` `*` (dereference) `&` (address) `sizeof` casts | **right to left** |
| 3 | `*` `/` `%` | left to right |
| 4 | `+` `-` | left to right |
| 5 | `<<` `>>` | left to right |
| 6 | `<` `<=` `>` `>=` | left to right |
| 7 | `==` `!=` | left to right |
| 8–10 | `&`, then `^`, then `\|` (bitwise) | left to right |
| 11–12 | `&&`, then `\|\|` | left to right |
| 13 | `?:` | **right to left** |
| 14 | `=` `+=` `-=` etc. | **right to left** |
| 15 | `,` | left to right |

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,627px)" class="dg" viewBox="0 0 560 275" role="img" aria-labelledby="spl-prec-t"><title id="spl-prec-t">Expression tree for 2 + 3 * 4 &gt; 10 &amp;&amp; 7 % 2.</title><defs><marker id="ah-spl-prec" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-spl-prec-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-spl-prec-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line" x1="285.1" y1="38.1" x2="204.9" y2="81.9"/><line class="dg-line" x1="314.9" y1="38.1" x2="395.1" y2="81.9"/><line class="dg-line" x1="177.1" y1="101.1" x2="132.9" y2="138.9"/><line class="dg-line" x1="202.9" y1="101.1" x2="247.1" y2="138.9"/><line class="dg-line" x1="400.6" y1="104.1" x2="379.4" y2="135.9"/><line class="dg-line" x1="419.4" y1="104.1" x2="440.6" y2="135.9"/><line class="dg-line" x1="109.1" y1="163.1" x2="80.9" y2="196.9"/><line class="dg-line" x1="130.9" y1="163.1" x2="159.1" y2="196.9"/><line class="dg-line" x1="158.7" y1="222.7" x2="141.3" y2="242.3"/><line class="dg-line" x1="181.3" y1="222.7" x2="198.7" y2="242.3"/><circle class="dg-cell-a" cx="300" cy="30" r="17"/><text class="dg-t-a" x="300" y="30" text-anchor="middle" style="font-size:14px">&amp;&amp;</text><circle class="dg-cell-a" cx="190" cy="90" r="17"/><text class="dg-t-a" x="190" y="90" text-anchor="middle" style="font-size:14px">&gt;</text><circle class="dg-cell-a" cx="410" cy="90" r="17"/><text class="dg-t-a" x="410" y="90" text-anchor="middle" style="font-size:14px">%</text><circle class="dg-cell-a" cx="120" cy="150" r="17"/><text class="dg-t-a" x="120" y="150" text-anchor="middle" style="font-size:14px">+</text><circle class="dg-cell" cx="260" cy="150" r="17"/><text x="260" y="150" text-anchor="middle" style="font-size:14px">10</text><circle class="dg-cell" cx="370" cy="150" r="17"/><text x="370" y="150" text-anchor="middle" style="font-size:14px">7</text><circle class="dg-cell" cx="450" cy="150" r="17"/><text x="450" y="150" text-anchor="middle" style="font-size:14px">2</text><circle class="dg-cell" cx="70" cy="210" r="17"/><text x="70" y="210" text-anchor="middle" style="font-size:14px">2</text><circle class="dg-cell-a" cx="170" cy="210" r="17"/><text class="dg-t-a" x="170" y="210" text-anchor="middle" style="font-size:14px">*</text><circle class="dg-cell" cx="130" cy="255" r="17"/><text x="130" y="255" text-anchor="middle" style="font-size:14px">3</text><circle class="dg-cell" cx="210" cy="255" r="17"/><text x="210" y="255" text-anchor="middle" style="font-size:14px">4</text><text class="dg-t-c" x="194" y="206" style="font-size:14px">= 12</text><text class="dg-t-c" x="96" y="146" text-anchor="end" style="font-size:14px">= 14</text><text class="dg-t-c" x="166" y="86" text-anchor="end" style="font-size:14px">= 1</text><text class="dg-t-c" x="434" y="86" style="font-size:14px">= 1</text><text class="dg-t-c" x="324" y="26" style="font-size:14px">= 1</text></svg><figcaption>How C reads 2 + 3 * 4 &gt; 10 &amp;&amp; 7 % 2. Operators with higher precedence sit lower in the tree and are worked out first: 12, then 14, then 14 &gt; 10 is 1, and 1 &amp;&amp; 1 is 1.</figcaption></figure>

**Key facts:**

- **Integer division truncates** towards zero: `7 / 2` is `3`, and `-7 / 2` is `-3`. `%` gives the remainder with the sign of the left operand: `-7 % 3` is `-1`.
- **Relational and logical operators give 1 or 0.** `5 > 3` is 1.
- **Short-circuit evaluation:** in `a && b`, `b` is not evaluated if `a` is false; in `a || b`, not if `a` is true.
- `=` is assignment; `==` is comparison. `if (x = 5)` assigns 5 and is always true.
- Bitwise operators work on individual bits: `5 & 3` is `1`, `5 | 3` is `7`, `5 ^ 3` is `6`, `1 << 3` is `8`.

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,627px)" class="dg" viewBox="0 0 560 165" role="img" aria-labelledby="spl-bits-t"><title id="spl-bits-t">Bitwise and, or, xor of 5 and 3, column by column.</title><defs><marker id="ah-spl-bits" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-spl-bits-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-spl-bits-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line" x1="49" y1="88" x2="151" y2="88"/><line class="dg-line" x1="229" y1="88" x2="331" y2="88"/><line class="dg-line" x1="409" y1="88" x2="511" y2="88"/><rect class="dg-cell" x="55" y="12" width="30" height="32" rx="2"/><text x="70" y="28" text-anchor="middle">1</text><rect class="dg-cell" x="85" y="12" width="30" height="32" rx="2"/><text x="100" y="28" text-anchor="middle">0</text><rect class="dg-cell" x="115" y="12" width="30" height="32" rx="2"/><text x="130" y="28" text-anchor="middle">1</text><text class="dg-t-muted" x="159" y="28">= 5</text><rect class="dg-cell" x="55" y="52" width="30" height="32" rx="2"/><text x="70" y="68" text-anchor="middle">0</text><rect class="dg-cell" x="85" y="52" width="30" height="32" rx="2"/><text x="100" y="68" text-anchor="middle">1</text><rect class="dg-cell" x="115" y="52" width="30" height="32" rx="2"/><text x="130" y="68" text-anchor="middle">1</text><text class="dg-t-muted" x="159" y="68">= 3</text><rect class="dg-cell" x="55" y="100" width="30" height="32" rx="2"/><text x="70" y="116" text-anchor="middle">0</text><rect class="dg-cell" x="85" y="100" width="30" height="32" rx="2"/><text x="100" y="116" text-anchor="middle">0</text><rect class="dg-cell-c" x="115" y="100" width="30" height="32" rx="2"/><text class="dg-t-c" x="130" y="116" text-anchor="middle">1</text><text class="dg-t-c" x="159" y="116">= 1</text><text class="dg-t-b" x="37" y="68" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:17px">&amp;</text><text class="dg-t-muted" x="100" y="153" text-anchor="middle">1 if both are 1</text><rect class="dg-cell" x="235" y="12" width="30" height="32" rx="2"/><text x="250" y="28" text-anchor="middle">1</text><rect class="dg-cell" x="265" y="12" width="30" height="32" rx="2"/><text x="280" y="28" text-anchor="middle">0</text><rect class="dg-cell" x="295" y="12" width="30" height="32" rx="2"/><text x="310" y="28" text-anchor="middle">1</text><text class="dg-t-muted" x="339" y="28">= 5</text><rect class="dg-cell" x="235" y="52" width="30" height="32" rx="2"/><text x="250" y="68" text-anchor="middle">0</text><rect class="dg-cell" x="265" y="52" width="30" height="32" rx="2"/><text x="280" y="68" text-anchor="middle">1</text><rect class="dg-cell" x="295" y="52" width="30" height="32" rx="2"/><text x="310" y="68" text-anchor="middle">1</text><text class="dg-t-muted" x="339" y="68">= 3</text><rect class="dg-cell-c" x="235" y="100" width="30" height="32" rx="2"/><text class="dg-t-c" x="250" y="116" text-anchor="middle">1</text><rect class="dg-cell-c" x="265" y="100" width="30" height="32" rx="2"/><text class="dg-t-c" x="280" y="116" text-anchor="middle">1</text><rect class="dg-cell-c" x="295" y="100" width="30" height="32" rx="2"/><text class="dg-t-c" x="310" y="116" text-anchor="middle">1</text><text class="dg-t-c" x="339" y="116">= 7</text><text class="dg-t-b" x="217" y="68" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:17px">|</text><text class="dg-t-muted" x="280" y="153" text-anchor="middle">1 if either is 1</text><rect class="dg-cell" x="415" y="12" width="30" height="32" rx="2"/><text x="430" y="28" text-anchor="middle">1</text><rect class="dg-cell" x="445" y="12" width="30" height="32" rx="2"/><text x="460" y="28" text-anchor="middle">0</text><rect class="dg-cell" x="475" y="12" width="30" height="32" rx="2"/><text x="490" y="28" text-anchor="middle">1</text><text class="dg-t-muted" x="519" y="28">= 5</text><rect class="dg-cell" x="415" y="52" width="30" height="32" rx="2"/><text x="430" y="68" text-anchor="middle">0</text><rect class="dg-cell" x="445" y="52" width="30" height="32" rx="2"/><text x="460" y="68" text-anchor="middle">1</text><rect class="dg-cell" x="475" y="52" width="30" height="32" rx="2"/><text x="490" y="68" text-anchor="middle">1</text><text class="dg-t-muted" x="519" y="68">= 3</text><rect class="dg-cell-c" x="415" y="100" width="30" height="32" rx="2"/><text class="dg-t-c" x="430" y="116" text-anchor="middle">1</text><rect class="dg-cell-c" x="445" y="100" width="30" height="32" rx="2"/><text class="dg-t-c" x="460" y="116" text-anchor="middle">1</text><rect class="dg-cell" x="475" y="100" width="30" height="32" rx="2"/><text x="490" y="116" text-anchor="middle">0</text><text class="dg-t-c" x="519" y="116">= 6</text><text class="dg-t-b" x="397" y="68" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:17px">^</text><text class="dg-t-muted" x="460" y="153" text-anchor="middle">1 if they differ</text></svg><figcaption>Write both numbers in binary, one under the other, and apply the rule to each column separately.</figcaption></figure>

**Short-circuiting is useful, not just a trick.** `if (b != 0 && a / b > 2)` never divides by zero: when `b` is 0 the left side is false, so the division is skipped.

**Why is `-7 % 3` equal to −1?** C guarantees that `(a / b) * b + a % b` gives back `a`. Here `-7 / 3` is −2, and −2 × 3 = −6, so the remainder must be −1.

## 6. Increment and decrement

```c
int i = 5;
int a = i++;   // a = 5 (old value used), then i = 6
int b = ++i;   // i = 7 first, then b = 7
```

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,672px)" class="dg" viewBox="0 0 600 185" role="img" aria-labelledby="spl-incr-t"><title id="spl-incr-t">a = i++ stores first and then adds; b = ++i adds first and then stores.</title><defs><marker id="ah-spl-incr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-spl-incr-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-spl-incr-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line" x1="227" y1="100" x2="227" y2="118" marker-end="url(#ah-spl-incr)"/><line class="dg-line" x1="527" y1="100" x2="527" y2="118" marker-end="url(#ah-spl-incr)"/><text class="dg-t-strong" x="150" y="18" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:16px">a = i++;</text><text class="dg-t-muted" x="150" y="43" text-anchor="middle">starts with i = 5</text><text x="20" y="81" style="font-size:14px">1. copy i into a</text><rect class="dg-cell-b" x="185" y="62" width="84" height="38" rx="5"/><text class="dg-t-b" x="227" y="81" text-anchor="middle">a = 5</text><text x="20" y="139" style="font-size:14px">2. add 1 to i</text><rect class="dg-cell-a" x="185" y="120" width="84" height="38" rx="5"/><text class="dg-t-a" x="227" y="139" text-anchor="middle">i = 6</text><text class="dg-t-strong" x="450" y="18" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:16px">b = ++i;</text><text class="dg-t-muted" x="450" y="43" text-anchor="middle">starts with i = 6</text><text x="320" y="81" style="font-size:14px">1. add 1 to i</text><rect class="dg-cell-a" x="485" y="62" width="84" height="38" rx="5"/><text class="dg-t-a" x="527" y="81" text-anchor="middle">i = 7</text><text x="320" y="139" style="font-size:14px">2. copy i into b</text><rect class="dg-cell-b" x="485" y="120" width="84" height="38" rx="5"/><text class="dg-t-b" x="527" y="139" text-anchor="middle">b = 7</text></svg><figcaption>Both versions add 1 to i. The only difference is whether the old or the new value is handed to the assignment.</figcaption></figure>

**Undefined behaviour:** modifying a variable twice in one expression without a sequence point, such as `i = i++ + ++i;` or `printf("%d %d", i++, i++);`, has **no defined result**. Different compilers give different answers. In an exam, say it is undefined.

## 7. Type conversion

**Implicit (usual arithmetic conversions):** in a mixed expression, the narrower operand is converted to the wider type: `char`/`short` → `int` → `long` → `float` → `double`.

```c
int a = 5, b = 2;
float r1 = a / b;            // 2.000000: integer division happens first
float r2 = (float)a / b;     // 2.500000: cast makes the division floating point
float r3 = a / 2.0;          // 2.500000
int   t  = 3.99;             // 3: conversion to int truncates
char  c  = 'A' + 2;          // 'C' (65 + 2 = 67)
```

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,672px)" class="dg" viewBox="0 0 600 172" role="img" aria-labelledby="spl-cast-t"><title id="spl-cast-t">Integer division loses the fraction before the conversion to float; a cast first keeps it.</title><defs><marker id="ah-spl-cast" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-spl-cast-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-spl-cast-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line" x1="250" y1="49" x2="303" y2="49" marker-end="url(#ah-spl-cast)"/><line class="dg-line" x1="405" y1="49" x2="458" y2="49" marker-end="url(#ah-spl-cast)"/><line class="dg-line" x1="250" y1="135" x2="303" y2="135" marker-end="url(#ah-spl-cast)"/><line class="dg-line" x1="405" y1="135" x2="458" y2="135" marker-end="url(#ah-spl-cast)"/><text class="dg-t-strong" x="15" y="49" text-anchor="start" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">a / b</text><rect class="dg-cell" x="150" y="30" width="100" height="38" rx="5"/><text x="200" y="49" text-anchor="middle" style="font-size:15px">5 / 2</text><rect class="dg-cell-b" x="305" y="30" width="100" height="38" rx="5"/><text class="dg-t-b" x="355" y="49" text-anchor="middle" style="font-size:15px">2</text><rect class="dg-cell-b" x="460" y="30" width="100" height="38" rx="5"/><text class="dg-t-b" x="510" y="49" text-anchor="middle" style="font-size:15px">2.0</text><text class="dg-t-strong" x="15" y="135" text-anchor="start" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">(float)a / b</text><rect class="dg-cell" x="150" y="116" width="100" height="38" rx="5"/><text x="200" y="135" text-anchor="middle" style="font-size:15px">5.0 / 2</text><rect class="dg-cell" x="305" y="116" width="100" height="38" rx="5"/><text x="355" y="135" text-anchor="middle" style="font-size:15px">5.0 / 2.0</text><rect class="dg-cell-c" x="460" y="116" width="100" height="38" rx="5"/><text class="dg-t-c" x="510" y="135" text-anchor="middle" style="font-size:15px">2.5</text><text class="dg-t-muted" x="277" y="22" text-anchor="middle" style="font-size:12px">divide</text><text class="dg-t-muted" x="432" y="22" text-anchor="middle" style="font-size:12px">store</text><text class="dg-t-muted" x="277" y="108" text-anchor="middle" style="font-size:12px">convert 2</text><text class="dg-t-muted" x="432" y="108" text-anchor="middle" style="font-size:12px">divide</text><text class="dg-t-b" x="355" y="84" text-anchor="middle" style="font-size:12.5px">the .5 is lost here</text></svg><figcaption>With a = 5 and b = 2. In the first row the fraction is gone before the float ever sees the result. One float operand is enough to make the whole division a float division.</figcaption></figure>

**Explicit (casting):** `(type) expression`.

Where you put the cast matters. `(float)a / b` converts `a` first and gives 2.5. `(float)(a / b)` divides the integers first, so it gives 2.0.

Assigning a value out of range for an unsigned type wraps around (modulo $2^n$); signed overflow is undefined behaviour.

For example, an `unsigned char` holds 0 to 255. Adding 1 to 255 gives 0, like an odometer rolling over.

## Summary

- Preprocess → compile → assemble → link; `main` is the entry point and returns 0 on success.
- Know the types, their usual sizes and format specifiers; `scanf` needs `&` for non-array variables.
- Integer division truncates; `%` takes the sign of the left operand; relational operators give 0 or 1.
- Postfix `i++` uses the old value, prefix `++i` the new one; modifying a variable twice in one expression is undefined.
- Mixed arithmetic promotes to the wider type; casting before dividing avoids integer division.

## Check yourself

<details>
<summary>What does printf("%d", 10 / 3 * 3); print?</summary>

`9`. Left to right: `10 / 3` is `3` (integer division), then `3 * 3` is 9.
</details>

<details>
<summary>int x = 10; printf("%d %d", x++, x); — is the output defined?</summary>

No. The order in which function arguments are evaluated is unspecified, and `x` is both modified and read without a sequence point, so the behaviour is undefined.
</details>

<details>
<summary>What is the value of 017 + 1?</summary>

16. A leading 0 makes `017` an octal literal, which is 15 in decimal.
</details>
