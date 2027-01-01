---
title: Structures, Unions and Enums
description: Defining and using structures, typedef, arrays of structures, nested structures, pointers to structures and the arrow operator, passing structures to functions, structure padding, unions, enumerations and bit fields.
sidebar:
  label: "6. Structures and unions"
  order: 6
lesson:
  module: Data and memory
  prerequisites:
    - label: Pointers
      link: /structured-programming/pointers/
  outcomes:
    - Define structures and access members with . and ->
    - Explain why sizeof a structure can exceed the sum of its members
    - Compare structures and unions
    - Use enums and typedef to make code clearer
  keyIdea: >-
    A **structure** groups related variables of different types under one name, each member with its **own** memory. A **union** overlaps its members in the **same** memory, so it is only as big as its largest member and holds one value at a time. Use `.` with a structure variable and `->` with a pointer to one.
---

## 1. Structures

```c
struct Student {
    int   id;
    char  name[50];
    float cgpa;
};

struct Student s1 = {101, "Rina", 3.75};
struct Student s2;
s2.id = 102;
strcpy(s2.name, "Tanvir");     // arrays inside structs still need strcpy
s2.cgpa = 3.50;

printf("%s %.2f\n", s1.name, s1.cgpa);
```

- The structure definition creates a **type**; variables of that type hold the data.
- Members are accessed with the **dot** operator.
- Whole structures **can** be assigned (`s2 = s1;` copies every member) but **cannot** be compared with `==`.

**Why use a structure?** Without one, you would keep separate arrays `id[]`, `name[]` and `cgpa[]` and have to move all three together when sorting. A structure keeps one student's data in one piece.

**typedef** gives a type a shorter name:

```c
typedef struct {
    int x, y;
} Point;

Point p = {3, 4};
```

## 2. Arrays of structures and nested structures

```c
struct Student class[60];
for (int i = 0; i < 60; i++)
    if (class[i].cgpa >= 3.75)
        printf("%s\n", class[i].name);
```

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,672px)" class="dg" viewBox="0 0 600 185" role="img" aria-labelledby="spl-struct-t"><title id="spl-struct-t">An array of Student structures, with one opened up to show its members.</title><defs><marker id="ah-spl-struct" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-spl-struct-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-spl-struct-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><path class="dg-line" d="M195,74 L90,116"/><path class="dg-line" d="M300,74 L510,116"/><rect class="dg-cell" x="90" y="32" width="105" height="40" rx="0"/><text x="142.5" y="52" text-anchor="middle" style="font-size:14px">class[0]</text><rect class="dg-cell-a" x="195" y="32" width="105" height="40" rx="0"/><text class="dg-t-a" x="247.5" y="52" text-anchor="middle" style="font-size:14px">class[1]</text><rect class="dg-cell" x="300" y="32" width="105" height="40" rx="0"/><text x="352.5" y="52" text-anchor="middle" style="font-size:14px">class[2]</text><rect class="dg-cell" x="405" y="32" width="105" height="40" rx="0"/><text x="457.5" y="52" text-anchor="middle" style="font-size:14px">…</text><rect class="dg-cell-c" x="90" y="118" width="90" height="40" rx="0"/><text class="dg-t-c" x="135" y="138" text-anchor="middle" style="font-size:14px">102</text><text class="dg-t-muted" x="135.0" y="172" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">id</text><rect class="dg-cell-c" x="180" y="118" width="230" height="40" rx="0"/><text class="dg-t-c" x="295" y="138" text-anchor="middle" style="font-size:14px">Tanvir</text><text class="dg-t-muted" x="295.0" y="172" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">name</text><rect class="dg-cell-c" x="410" y="118" width="100" height="40" rx="0"/><text class="dg-t-c" x="460" y="138" text-anchor="middle" style="font-size:14px">3.50</text><text class="dg-t-muted" x="460.0" y="172" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">cgpa</text><text class="dg-t-strong" x="300" y="14" text-anchor="middle" style="font-size:14px">struct Student class[60]</text></svg><figcaption>Read class[1].name from left to right: take the array, pick element 1, then open it and take the member called name.</figcaption></figure>

```c
struct Date { int day, month, year; };
struct Employee {
    char name[30];
    struct Date joined;          // nested structure
};

struct Employee e;
e.joined.year = 2024;
```

## 3. Pointers to structures

```c
struct Student *ptr = &s1;
printf("%d\n", (*ptr).id);   // parentheses needed: . binds tighter than *
printf("%d\n", ptr->id);     // the same thing, much neater
```

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,627px)" class="dg" viewBox="0 0 560 165" role="img" aria-labelledby="spl-arrow-t"><title id="spl-arrow-t">ptr points to s1; the arrow operator follows the pointer and picks a member.</title><defs><marker id="ah-spl-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-spl-arrow-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-spl-arrow-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line-a" x1="140" y1="83" x2="268" y2="83" marker-end="url(#ah-spl-arrow-a)"/><rect class="dg-cell-a" x="50" y="62" width="90" height="42" rx="3"/><text class="dg-t-a" x="95" y="83" text-anchor="middle">1000</text><text class="dg-t-strong" x="95.0" y="50" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">ptr</text><text class="dg-t-muted" x="95" y="117" text-anchor="middle" style="font-size:12px">address 2000</text><text class="dg-t-a" x="204" y="68" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:15px">-></text><text class="dg-t-strong" x="395" y="20" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">s1</text><rect class="dg-cell-c" x="270" y="62" width="70" height="42" rx="0"/><text class="dg-t-c" x="305" y="83" text-anchor="middle" style="font-size:14px">101</text><text class="dg-t-muted" x="305.0" y="47" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">id</text><rect class="dg-cell" x="340" y="62" width="100" height="42" rx="0"/><text x="390" y="83" text-anchor="middle" style="font-size:14px">Rina</text><text class="dg-t-muted" x="390.0" y="47" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">name</text><rect class="dg-cell" x="440" y="62" width="80" height="42" rx="0"/><text x="480" y="83" text-anchor="middle" style="font-size:14px">3.75</text><text class="dg-t-muted" x="480.0" y="47" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">cgpa</text><text class="dg-t-c" x="280" y="148" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:14px">ptr->id  is  (*ptr).id  is  s1.id</text></svg><figcaption>The arrow operator does two things at once: it follows the pointer to the structure and then picks a member.</figcaption></figure>

`ptr->member` is shorthand for `(*ptr).member`. To choose between them, look at what is on the **left**: a structure takes `.`, a pointer takes `->`. Pointers to structures are how linked lists, trees and other [data structures](/data-structures/linked-lists/) are built in C.

### Passing structures to functions

- **By value:** the whole structure is copied. Safe, but slow for large structures.
- **By pointer:** only an address is copied, and the function can modify the original. Use `const struct Student *s` if it shouldn't.

```c
void raise_cgpa(struct Student *s, float bonus) {
    s->cgpa += bonus;
}
raise_cgpa(&s1, 0.1);
```

## 4. Padding and sizeof

Compilers insert **padding** so each member starts at an address that suits its type (its **alignment**), which makes memory access faster.

```c
struct A { char c; int i; char d; };   // typically 12 bytes
struct B { int i; char c; char d; };   // typically 8 bytes
```

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,694px)" class="dg" viewBox="0 0 620 200" role="img" aria-labelledby="spl-padding-t"><title id="spl-padding-t">struct A takes 12 bytes with 6 bytes of padding; struct B takes 8 bytes with 2.</title><defs><marker id="ah-spl-padding" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-spl-padding-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-spl-padding-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><text class="dg-t-strong" x="10" y="47" style="font-size:14px">struct A</text><rect class="dg-cell-b" x="90" y="28" width="42" height="38" rx="0"/><text class="dg-t-b" x="111" y="47" text-anchor="middle">c</text><text class="dg-t-muted" x="111" y="78" text-anchor="middle" style="font-size:12px">0</text><rect class="dg-cell-dim" x="132" y="28" width="42" height="38" rx="0"/><text class="dg-t-muted" x="153" y="78" text-anchor="middle" style="font-size:12px">1</text><rect class="dg-cell-dim" x="174" y="28" width="42" height="38" rx="0"/><text class="dg-t-muted" x="195" y="78" text-anchor="middle" style="font-size:12px">2</text><rect class="dg-cell-dim" x="216" y="28" width="42" height="38" rx="0"/><text class="dg-t-muted" x="237" y="78" text-anchor="middle" style="font-size:12px">3</text><rect class="dg-cell-a" x="258" y="28" width="42" height="38" rx="0"/><text class="dg-t-a" x="279" y="47" text-anchor="middle">i</text><text class="dg-t-muted" x="279" y="78" text-anchor="middle" style="font-size:12px">4</text><rect class="dg-cell-a" x="300" y="28" width="42" height="38" rx="0"/><text class="dg-t-a" x="321" y="47" text-anchor="middle">i</text><text class="dg-t-muted" x="321" y="78" text-anchor="middle" style="font-size:12px">5</text><rect class="dg-cell-a" x="342" y="28" width="42" height="38" rx="0"/><text class="dg-t-a" x="363" y="47" text-anchor="middle">i</text><text class="dg-t-muted" x="363" y="78" text-anchor="middle" style="font-size:12px">6</text><rect class="dg-cell-a" x="384" y="28" width="42" height="38" rx="0"/><text class="dg-t-a" x="405" y="47" text-anchor="middle">i</text><text class="dg-t-muted" x="405" y="78" text-anchor="middle" style="font-size:12px">7</text><rect class="dg-cell-c" x="426" y="28" width="42" height="38" rx="0"/><text class="dg-t-c" x="447" y="47" text-anchor="middle">d</text><text class="dg-t-muted" x="447" y="78" text-anchor="middle" style="font-size:12px">8</text><rect class="dg-cell-dim" x="468" y="28" width="42" height="38" rx="0"/><text class="dg-t-muted" x="489" y="78" text-anchor="middle" style="font-size:12px">9</text><rect class="dg-cell-dim" x="510" y="28" width="42" height="38" rx="0"/><text class="dg-t-muted" x="531" y="78" text-anchor="middle" style="font-size:12px">10</text><rect class="dg-cell-dim" x="552" y="28" width="42" height="38" rx="0"/><text class="dg-t-muted" x="573" y="78" text-anchor="middle" style="font-size:12px">11</text><text class="dg-t-strong" x="10" y="131" style="font-size:14px">struct B</text><rect class="dg-cell-a" x="90" y="112" width="42" height="38" rx="0"/><text class="dg-t-a" x="111" y="131" text-anchor="middle">i</text><text class="dg-t-muted" x="111" y="162" text-anchor="middle" style="font-size:12px">0</text><rect class="dg-cell-a" x="132" y="112" width="42" height="38" rx="0"/><text class="dg-t-a" x="153" y="131" text-anchor="middle">i</text><text class="dg-t-muted" x="153" y="162" text-anchor="middle" style="font-size:12px">1</text><rect class="dg-cell-a" x="174" y="112" width="42" height="38" rx="0"/><text class="dg-t-a" x="195" y="131" text-anchor="middle">i</text><text class="dg-t-muted" x="195" y="162" text-anchor="middle" style="font-size:12px">2</text><rect class="dg-cell-a" x="216" y="112" width="42" height="38" rx="0"/><text class="dg-t-a" x="237" y="131" text-anchor="middle">i</text><text class="dg-t-muted" x="237" y="162" text-anchor="middle" style="font-size:12px">3</text><rect class="dg-cell-b" x="258" y="112" width="42" height="38" rx="0"/><text class="dg-t-b" x="279" y="131" text-anchor="middle">c</text><text class="dg-t-muted" x="279" y="162" text-anchor="middle" style="font-size:12px">4</text><rect class="dg-cell-c" x="300" y="112" width="42" height="38" rx="0"/><text class="dg-t-c" x="321" y="131" text-anchor="middle">d</text><text class="dg-t-muted" x="321" y="162" text-anchor="middle" style="font-size:12px">5</text><rect class="dg-cell-dim" x="342" y="112" width="42" height="38" rx="0"/><text class="dg-t-muted" x="363" y="162" text-anchor="middle" style="font-size:12px">6</text><rect class="dg-cell-dim" x="384" y="112" width="42" height="38" rx="0"/><text class="dg-t-muted" x="405" y="162" text-anchor="middle" style="font-size:12px">7</text><text class="dg-t-strong" x="440" y="131" style="font-size:13px">8 bytes: small members</text><text class="dg-t-muted" x="440" y="149" style="font-size:13px">share one gap</text><text class="dg-t-strong" x="342" y="13" text-anchor="middle" style="font-size:13px">12 bytes: 6 used, 6 wasted</text></svg><ul class="dg-legend"><li><span class="dg-swatch b"></span>char c</li><li><span class="dg-swatch a"></span>int i</li><li><span class="dg-swatch c"></span>char d</li><li><span class="dg-swatch dim"></span>padding</li></ul><figcaption>Each square is one byte, with its offset below. The int must start at a multiple of 4, so in struct A the lone char before it forces 3 empty bytes.</figcaption></figure>

In `struct A`, `c` takes 1 byte, then 3 bytes of padding so `i` starts at a multiple of 4, then `i` (4), then `d` (1) and 3 more bytes so the whole structure's size is a multiple of 4. **Ordering members from largest to smallest** usually reduces padding. Exact sizes depend on the compiler and machine.

**To work out any size by hand:** place the members in order. Before each one, add padding until the offset is a multiple of that member's size. At the end, pad the total to a multiple of the largest member's size. (Arrays count as their element type.)

## 5. Unions

All members of a union share the **same memory**:

```c
union Value {
    int   i;
    float f;
    char  c;
};

union Value v;
v.i = 65;
printf("%c\n", v.c);       // 'A' on a little-endian machine: the same bytes read as a char
v.f = 3.14;                // overwrites i and c
```

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,672px)" class="dg" viewBox="0 0 600 205" role="img" aria-labelledby="spl-union-t"><title id="spl-union-t">In a structure i, f and c sit side by side; in a union they overlap.</title><defs><marker id="ah-spl-union" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-spl-union-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-spl-union-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line" x1="405" y1="26" x2="405" y2="166" stroke-dasharray="5 4"/><line class="dg-line" x1="525" y1="26" x2="525" y2="166" stroke-dasharray="5 4"/><text class="dg-t-strong" x="160" y="14" text-anchor="middle" style="font-size:14px">structure: side by side</text><text class="dg-t-strong" x="465" y="14" text-anchor="middle" style="font-size:14px">union: on top of each other</text><rect class="dg-cell-a" x="15" y="72" width="112" height="42" rx="0"/><text class="dg-t-a" x="71" y="93" text-anchor="middle">i</text><rect class="dg-cell-b" x="127" y="72" width="112" height="42" rx="0"/><text class="dg-t-b" x="183" y="93" text-anchor="middle">f</text><rect class="dg-cell-c" x="239" y="72" width="28" height="42" rx="0"/><text class="dg-t-c" x="253" y="93" text-anchor="middle">c</text><rect class="dg-cell-dim" x="267" y="72" width="28" height="42" rx="0"/><rect class="dg-cell-dim" x="295" y="72" width="28" height="42" rx="0"/><rect class="dg-cell-dim" x="323" y="72" width="28" height="42" rx="0"/><rect class="dg-cell-a" x="405" y="34" width="120" height="36" rx="0"/><text class="dg-t-a" x="465" y="52" text-anchor="middle">i</text><rect class="dg-cell-b" x="405" y="76" width="120" height="36" rx="0"/><text class="dg-t-b" x="465" y="94" text-anchor="middle">f</text><rect class="dg-cell-c" x="405" y="118" width="30" height="36" rx="0"/><text class="dg-t-c" x="420" y="136" text-anchor="middle">c</text><text class="dg-t-muted" x="182" y="135" text-anchor="middle">12 bytes, 3 separate values</text><text class="dg-t-muted" x="465" y="180" text-anchor="middle">the same 4 bytes, 1 value</text></svg><figcaption>In the union all three members begin at the same address. Writing v.f therefore destroys whatever v.i held.</figcaption></figure>

| | Structure | Union |
|---|---|---|
| Memory | Each member has its own space | All members share one space |
| Size | At least the sum of the members (plus padding) | The size of the **largest** member (plus padding) |
| Values held at once | All members | Only the last member written |
| Use | Grouping related data | Saving memory when only one of several types is needed at a time; viewing the same bytes in different ways |

Unions are often combined with a **tag** field recording which member is currently valid.

```c
struct Item {
    enum { INT, FLOAT } tag;       // which member is valid?
    union { int i; float f; } u;
};

if (item.tag == INT) printf("%d", item.u.i);
else                 printf("%f", item.u.f);
```

The union cannot tell you what was stored last, so the program has to remember it.

## 6. Enumerations

An **enum** gives names to integer constants:

```c
enum Day { MON, TUE, WED, THU, FRI, SAT, SUN };   // 0, 1, 2, ... 6
enum Level { LOW = 1, MEDIUM = 5, HIGH };         // HIGH = 6

enum Day today = WED;
if (today == WED) printf("Midweek\n");
printf("%d\n", today);                            // 2
```

Enums make code readable and work naturally in `switch` statements.

<details class="go-deeper">
<summary>Go deeper: bit fields</summary>

Members can be given a width in bits, packing several small values into one word:

```c
struct Flags {
    unsigned int is_ready : 1;
    unsigned int mode     : 3;   // values 0-7
};
```

Bit fields save memory in embedded systems and match hardware register layouts, but their exact layout is implementation-defined, and you can't take a bit field's address.
</details>

## Summary

- A structure groups different types; access members with `.`, or with `->` through a pointer.
- Structures can be assigned as a whole but not compared with `==`.
- Pass large structures by pointer for speed, using `const` when they shouldn't change.
- Padding aligns members, so `sizeof` can exceed the sum of the member sizes; order members largest first.
- A union's members share memory; its size is that of the largest member, and only one member is valid at a time.
- `enum` names integer constants, starting from 0 unless given values.

## Check yourself

<details>
<summary>What is the size of union { int i; double d; char c[3]; } on a typical machine?</summary>

8 bytes, the size of its largest member, `double` (already a multiple of its alignment).
</details>

<details>
<summary>What is the difference between ptr->x and *ptr.x?</summary>

`ptr->x` means `(*ptr).x`. `*ptr.x` parses as `*(ptr.x)`, which is an error when `ptr` is a pointer, because `.` binds tighter than `*`.
</details>

<details>
<summary>enum Color { RED = 3, GREEN, BLUE = 10, YELLOW }; What are GREEN and YELLOW?</summary>

GREEN = 4 (one more than RED), YELLOW = 11 (one more than BLUE).
</details>
