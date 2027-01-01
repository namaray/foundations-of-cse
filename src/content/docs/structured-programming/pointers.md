---
title: Pointers
description: Addresses and pointer variables, dereferencing, pointer arithmetic, the relationship between pointers and arrays, pointers and strings, pointers to pointers, const with pointers, function pointers, and NULL, dangling and wild pointers.
sidebar:
  label: "5. Pointers"
  order: 5
lesson:
  module: Data and memory
  prerequisites:
    - label: Arrays and strings
      link: /structured-programming/arrays-strings/
  outcomes:
    - Declare pointers and use & and * correctly
    - Predict the result of pointer arithmetic
    - Explain why a[i] and *(a + i) are the same
    - Avoid NULL, dangling and wild pointer bugs
  keyIdea: >-
    A pointer is a variable that holds an **address**. `&x` gives the address of `x`, and `*p` gives the value at the address in `p`. Adding 1 to a pointer moves it by **one element**, not one byte, which is why `a[i]` is exactly `*(a + i)`.
---

## 1. Addresses and pointers

```c
int x = 10;
int *p = &x;          // p holds the address of x

printf("%d\n", x);    // 10
printf("%p\n", &x);   // the address, e.g. 0x7ffd5c
printf("%p\n", p);    // the same address
printf("%d\n", *p);   // 10: the value at that address (dereferencing)

*p = 20;              // changes x through the pointer
printf("%d\n", x);    // 20
```

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,627px)" class="dg" viewBox="0 0 560 170" role="img" aria-labelledby="spl-ptr-t"><title id="spl-ptr-t">p holds 1000, the address of x, and x holds 10.</title><defs><marker id="ah-spl-ptr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-spl-ptr-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-spl-ptr-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line-a" x1="200" y1="73" x2="348" y2="73" marker-end="url(#ah-spl-ptr-a)"/><rect class="dg-cell-a" x="110" y="50" width="90" height="46" rx="3"/><text class="dg-t-a" x="155" y="73" text-anchor="middle">1000</text><text class="dg-t-strong" x="155.0" y="38" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">p</text><text class="dg-t-muted" x="155" y="109" text-anchor="middle" style="font-size:12px">address 2000</text><rect class="dg-cell-c" x="350" y="50" width="90" height="46" rx="3"/><text class="dg-t-c" x="395" y="73" text-anchor="middle">10</text><text class="dg-t-strong" x="395.0" y="38" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">x</text><text class="dg-t-muted" x="395" y="109" text-anchor="middle" style="font-size:12px">address 1000</text><text class="dg-t-muted" x="274" y="58" text-anchor="middle" style="font-size:13px">points to</text><text class="dg-t-a" x="155" y="138" text-anchor="middle" style="font-size:13px">p is 1000, &amp;p is 2000</text><text class="dg-t-c" x="395" y="138" text-anchor="middle" style="font-size:13px">*p and x are both 10, &amp;x is 1000</text></svg><figcaption>A pointer is an ordinary variable whose value happens to be an address. Following the arrow is what *p does. The addresses here are made up.</figcaption></figure>

**An everyday picture:** `x` is a house, `&x` is its address, and `p` is a piece of paper with that address written on it. `*p` means "go to the address on the paper". Copying the paper does not copy the house.

| Expression | Meaning |
|---|---|
| `&x` | address of `x` |
| `p` | the address stored in `p` |
| `*p` | the value at that address |
| `&p` | the address of the pointer itself |

In a declaration, `*` means "pointer to": `int *p, q;` declares `p` as a pointer but `q` as a plain `int`.

**Why do pointers have types if every address is just a number?** The type says how many bytes to read at that address and how far `p + 1` should move.

## 2. Pointer arithmetic

Arithmetic on a pointer moves in units of the **pointed-to type**:

```c
int a[5] = {10, 20, 30, 40, 50};
int *p = a;            // same as &a[0]

printf("%d\n", *(p + 2));   // 30
p++;                         // now points to a[1]
printf("%d\n", *p);          // 20
```

If `p` holds address 1000 and `int` is 4 bytes, `p + 1` is **1004**. For a `char *` it would be 1001, for a `double *` 1008.

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,672px)" class="dg" viewBox="0 0 600 185" role="img" aria-labelledby="spl-arith-t"><title id="spl-arith-t">p, p + 1 and p + 2 point to consecutive ints, 4 bytes apart.</title><defs><marker id="ah-spl-arith" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-spl-arith-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-spl-arith-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line-a" x1="124" y1="34" x2="124" y2="75" marker-end="url(#ah-spl-arith-a)"/><line class="dg-line-a" x1="212" y1="34" x2="212" y2="75" marker-end="url(#ah-spl-arith-a)"/><line class="dg-line-a" x1="300" y1="34" x2="300" y2="75" marker-end="url(#ah-spl-arith-a)"/><rect class="dg-cell-a" x="80" y="78" width="88" height="42" rx="0"/><text class="dg-t-a" x="124" y="99" text-anchor="middle">10</text><text class="dg-t-muted" x="124" y="136" text-anchor="middle" style="font-size:12.5px">1000</text><text class="dg-t-a" x="124" y="22" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:14px">p</text><rect class="dg-cell-a" x="168" y="78" width="88" height="42" rx="0"/><text class="dg-t-a" x="212" y="99" text-anchor="middle">20</text><text class="dg-t-muted" x="212" y="136" text-anchor="middle" style="font-size:12.5px">1004</text><text class="dg-t-a" x="212" y="22" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:14px">p + 1</text><rect class="dg-cell-a" x="256" y="78" width="88" height="42" rx="0"/><text class="dg-t-a" x="300" y="99" text-anchor="middle">30</text><text class="dg-t-muted" x="300" y="136" text-anchor="middle" style="font-size:12.5px">1008</text><text class="dg-t-a" x="300" y="22" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:14px">p + 2</text><rect class="dg-cell" x="344" y="78" width="88" height="42" rx="0"/><text x="388" y="99" text-anchor="middle">40</text><text class="dg-t-muted" x="388" y="136" text-anchor="middle" style="font-size:12.5px">1012</text><rect class="dg-cell" x="432" y="78" width="88" height="42" rx="0"/><text x="476" y="99" text-anchor="middle">50</text><text class="dg-t-muted" x="476" y="136" text-anchor="middle" style="font-size:12.5px">1016</text><text class="dg-t-muted" x="12" y="136" style="font-size:12.5px">address</text><text class="dg-t-strong" x="300" y="168" text-anchor="middle" style="font-size:14px">*(p + 2) is 30, the same as a[2]</text></svg><figcaption>p + 1 means &quot;the next int&quot;, not &quot;the next byte&quot;, so the address grows by 4. The compiler does this multiplication for you.</figcaption></figure>

Allowed: pointer + integer, pointer − integer, pointer − pointer (within one array: gives the number of **elements** between them), and comparing pointers into the same array. Not allowed: adding two pointers, or multiplying them.

**Precedence traps:**

| Expression | Means |
|---|---|
| `*p++` | `*(p++)`: use the value, then move `p` |
| `(*p)++` | increment the value pointed to |
| `*++p` | move `p`, then use the new value |
| `++*p` | increment the value pointed to |

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,694px)" class="dg" viewBox="0 0 620 185" role="img" aria-labelledby="spl-starpp-t"><title id="spl-starpp-t">Starting point, then the effect of *p++ and of (*p)++.</title><defs><marker id="ah-spl-starpp" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-spl-starpp-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-spl-starpp-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line" x1="52" y1="120" x2="52" y2="83" marker-end="url(#ah-spl-starpp)"/><line class="dg-line-a" x1="342" y1="120" x2="342" y2="83" marker-end="url(#ah-spl-starpp-a)"/><line class="dg-line" x1="482" y1="120" x2="482" y2="83" marker-end="url(#ah-spl-starpp)"/><text class="dg-t-strong" x="90" y="16" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:15px">start</text><rect class="dg-cell" x="15" y="38" width="75" height="42" rx="0"/><text x="52.5" y="59" text-anchor="middle">10</text><rect class="dg-cell" x="90" y="38" width="75" height="42" rx="0"/><text x="127.5" y="59" text-anchor="middle">20</text><text class="dg-t-strong" x="52" y="132" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:15px">p</text><text class="dg-t-muted" x="90" y="165" text-anchor="middle" style="font-size:13px"></text><text class="dg-t-a" x="305" y="16" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:15px">*p++</text><rect class="dg-cell" x="230" y="38" width="75" height="42" rx="0"/><text x="267.5" y="59" text-anchor="middle">10</text><rect class="dg-cell" x="305" y="38" width="75" height="42" rx="0"/><text x="342.5" y="59" text-anchor="middle">20</text><text class="dg-t-a" x="342" y="132" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:15px">p</text><text class="dg-t-muted" x="305" y="165" text-anchor="middle" style="font-size:13px">gives 10, p moves</text><text class="dg-t-b" x="520" y="16" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:15px">(*p)++</text><rect class="dg-cell-b" x="445" y="38" width="75" height="42" rx="0"/><text class="dg-t-b" x="482.5" y="59" text-anchor="middle">11</text><rect class="dg-cell" x="520" y="38" width="75" height="42" rx="0"/><text x="557.5" y="59" text-anchor="middle">20</text><text class="dg-t-strong" x="482" y="132" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:15px">p</text><text class="dg-t-muted" x="520" y="165" text-anchor="middle" style="font-size:13px">gives 10, value grows</text></svg><figcaption>Without brackets, ++ belongs to the pointer, so p moves. With brackets, ++ belongs to the value, so the number in the array changes. Both expressions give the old value, 10.</figcaption></figure>

With `int a[] = {10, 20}; int *p = a;`, `*p++` gives 10 and leaves `p` at 20, while `(*p)++` turns the 10 into 11 and leaves `p` where it was.

## 3. Pointers and arrays

An array name in an expression **decays** to a pointer to its first element. So:

$$
a[i] \equiv *(a + i) \qquad \&a[i] \equiv a + i
$$

(Indexing is defined this way, which is why even `i[a]` works, though no one should write it.)

Differences remain: an array name is not a variable, so `a++` or `a = p` is an error, and `sizeof(a)` gives the whole array's size, while `sizeof(p)` gives a pointer's size.

**Traversing with a pointer:**

```c
int sum = 0;
for (int *q = a; q < a + 5; q++)
    sum += *q;
```

## 4. Pointers and strings

```c
char s[] = "Hello";     // an array: its contents can be changed
char *t = "Hello";      // a pointer to a string literal: do not modify it

s[0] = 'J';             // fine: "Jello"
t[0] = 'J';             // undefined behaviour: literals may be read-only
```

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,672px)" class="dg" viewBox="0 0 600 205" role="img" aria-labelledby="spl-strptr-t"><title id="spl-strptr-t">s is an array holding its own letters; t is a pointer to a read-only literal.</title><defs><marker id="ah-spl-strptr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-spl-strptr-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-spl-strptr-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line-a" x1="160" y1="140" x2="248" y2="140" marker-end="url(#ah-spl-strptr-a)"/><text class="dg-t-strong" x="40" y="48" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:15px">s</text><text class="dg-t-strong" x="40" y="140" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:15px">t</text><rect class="dg-cell-c" x="70" y="30" width="46" height="36" rx="0"/><text class="dg-t-c" x="93" y="48" text-anchor="middle">H</text><rect class="dg-cell-dim" x="250" y="122" width="46" height="36" rx="0"/><text x="273" y="140" text-anchor="middle">H</text><rect class="dg-cell-c" x="116" y="30" width="46" height="36" rx="0"/><text class="dg-t-c" x="139" y="48" text-anchor="middle">e</text><rect class="dg-cell-dim" x="296" y="122" width="46" height="36" rx="0"/><text x="319" y="140" text-anchor="middle">e</text><rect class="dg-cell-c" x="162" y="30" width="46" height="36" rx="0"/><text class="dg-t-c" x="185" y="48" text-anchor="middle">l</text><rect class="dg-cell-dim" x="342" y="122" width="46" height="36" rx="0"/><text x="365" y="140" text-anchor="middle">l</text><rect class="dg-cell-c" x="208" y="30" width="46" height="36" rx="0"/><text class="dg-t-c" x="231" y="48" text-anchor="middle">l</text><rect class="dg-cell-dim" x="388" y="122" width="46" height="36" rx="0"/><text x="411" y="140" text-anchor="middle">l</text><rect class="dg-cell-c" x="254" y="30" width="46" height="36" rx="0"/><text class="dg-t-c" x="277" y="48" text-anchor="middle">o</text><rect class="dg-cell-dim" x="434" y="122" width="46" height="36" rx="0"/><text x="457" y="140" text-anchor="middle">o</text><rect class="dg-cell-c" x="300" y="30" width="46" height="36" rx="0"/><text class="dg-t-c" x="323" y="48" text-anchor="middle">\0</text><rect class="dg-cell-dim" x="480" y="122" width="46" height="36" rx="0"/><text x="503" y="140" text-anchor="middle">\0</text><text class="dg-t-c" x="360" y="48" style="font-size:13px">your own copy: you may change it</text><rect class="dg-cell-a" x="70" y="122" width="90" height="36" rx="3"/><text class="dg-t-a" x="115" y="140" text-anchor="middle" style="font-size:14px">address</text><text class="dg-t-muted" x="388" y="180" text-anchor="middle" style="font-size:13px">read-only text inside the program</text><text class="dg-t-a" x="115" y="180" text-anchor="middle" style="font-size:13px">you may change t</text></svg><figcaption>s is six bytes that belong to you. t is only an arrow: you can point it at another string, but you must not write to the letters it points to.</figcaption></figure>

**Counting length with pointers:**

```c
int length(const char *s) {
    const char *start = s;
    while (*s) s++;      // stop at '\0' (which is 0, i.e. false)
    return s - start;
}
```

## 5. Pointers to pointers and arrays of pointers

```c
int x = 5;
int *p = &x;
int **pp = &p;           // pointer to a pointer
printf("%d", **pp);      // 5
```

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,672px)" class="dg" viewBox="0 0 600 130" role="img" aria-labelledby="spl-pp-t"><title id="spl-pp-t">pp points to p, which points to x.</title><defs><marker id="ah-spl-pp" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-spl-pp-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-spl-pp-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line-b" x1="130" y1="63" x2="248" y2="63" marker-end="url(#ah-spl-pp-b)"/><line class="dg-line-a" x1="340" y1="63" x2="458" y2="63" marker-end="url(#ah-spl-pp-a)"/><rect class="dg-cell-b" x="40" y="42" width="90" height="42" rx="3"/><text class="dg-t-b" x="85" y="63" text-anchor="middle">2000</text><text class="dg-t-strong" x="85.0" y="30" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">pp</text><text class="dg-t-muted" x="85" y="97" text-anchor="middle" style="font-size:12px">address 3000</text><rect class="dg-cell-a" x="250" y="42" width="90" height="42" rx="3"/><text class="dg-t-a" x="295" y="63" text-anchor="middle">1000</text><text class="dg-t-strong" x="295.0" y="30" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">p</text><text class="dg-t-muted" x="295" y="97" text-anchor="middle" style="font-size:12px">address 2000</text><rect class="dg-cell-c" x="460" y="42" width="90" height="42" rx="3"/><text class="dg-t-c" x="505" y="63" text-anchor="middle">5</text><text class="dg-t-strong" x="505.0" y="30" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">x</text><text class="dg-t-muted" x="505" y="97" text-anchor="middle" style="font-size:12px">address 1000</text><text class="dg-t-b" x="190" y="48" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">*pp</text><text class="dg-t-a" x="400" y="48" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">**pp</text></svg><figcaption>Each star follows one arrow. *pp takes you to p, and **pp takes you one step further, to x.</figcaption></figure>

They are used for 2-D dynamic arrays, for functions that must change a caller's pointer, and for `char *argv[]` (an array of strings).

**When do you need `**`?** It is the same rule as `swap`: to change a caller's variable, pass its address. If that variable is itself an `int *`, its address is an `int **`.

```c
void make(int **out) { *out = malloc(sizeof(int)); }

int *p;
make(&p);                // now p points to the new int
```

```c
char *days[] = {"Mon", "Tue", "Wed"};   // array of 3 pointers
printf("%s %c", days[1], days[1][0]);   // Tue T
```

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,627px)" class="dg" viewBox="0 0 560 190" role="img" aria-labelledby="spl-days-t"><title id="spl-days-t">An array of three pointers, each pointing to a string.</title><defs><marker id="ah-spl-days" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-spl-days-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-spl-days-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line-a" x1="160" y1="38" x2="298" y2="38" marker-end="url(#ah-spl-days-a)"/><line class="dg-line-a" x1="160" y1="92" x2="298" y2="92" marker-end="url(#ah-spl-days-a)"/><line class="dg-line-a" x1="160" y1="146" x2="298" y2="146" marker-end="url(#ah-spl-days-a)"/><text class="dg-t-strong" x="40" y="38" text-anchor="start" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">days[0]</text><rect class="dg-cell-a" x="125" y="18" width="70" height="40" rx="0"/><circle class="dg-head-a" cx="160" cy="38" r="4.5"/><rect class="dg-cell" x="300" y="20" width="48" height="36" rx="0"/><text x="324" y="38" text-anchor="middle">M</text><rect class="dg-cell" x="348" y="20" width="48" height="36" rx="0"/><text x="372" y="38" text-anchor="middle">o</text><rect class="dg-cell" x="396" y="20" width="48" height="36" rx="0"/><text x="420" y="38" text-anchor="middle">n</text><rect class="dg-cell-dim" x="444" y="20" width="48" height="36" rx="0"/><text x="468" y="38" text-anchor="middle">\0</text><text class="dg-t-strong" x="40" y="92" text-anchor="start" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">days[1]</text><rect class="dg-cell-a" x="125" y="72" width="70" height="40" rx="0"/><circle class="dg-head-a" cx="160" cy="92" r="4.5"/><rect class="dg-cell-c" x="300" y="74" width="48" height="36" rx="0"/><text class="dg-t-c" x="324" y="92" text-anchor="middle">T</text><rect class="dg-cell" x="348" y="74" width="48" height="36" rx="0"/><text x="372" y="92" text-anchor="middle">u</text><rect class="dg-cell" x="396" y="74" width="48" height="36" rx="0"/><text x="420" y="92" text-anchor="middle">e</text><rect class="dg-cell-dim" x="444" y="74" width="48" height="36" rx="0"/><text x="468" y="92" text-anchor="middle">\0</text><text class="dg-t-strong" x="40" y="146" text-anchor="start" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">days[2]</text><rect class="dg-cell-a" x="125" y="126" width="70" height="40" rx="0"/><circle class="dg-head-a" cx="160" cy="146" r="4.5"/><rect class="dg-cell" x="300" y="128" width="48" height="36" rx="0"/><text x="324" y="146" text-anchor="middle">W</text><rect class="dg-cell" x="348" y="128" width="48" height="36" rx="0"/><text x="372" y="146" text-anchor="middle">e</text><rect class="dg-cell" x="396" y="128" width="48" height="36" rx="0"/><text x="420" y="146" text-anchor="middle">d</text><rect class="dg-cell-dim" x="444" y="128" width="48" height="36" rx="0"/><text x="468" y="146" text-anchor="middle">\0</text><text class="dg-t-c" x="328" y="181" text-anchor="middle" style="font-size:13px">days[1][0] is T</text></svg><figcaption>The array holds three addresses, not three words. The first index picks a string and the second picks a letter in it. argv has exactly this shape.</figcaption></figure>

## 6. const and pointers

Read the declaration from right to left:

| Declaration | Can change the value pointed to? | Can change the pointer? |
|---|---|---|
| `const int *p` (or `int const *p`) | No | Yes |
| `int *const p` | Yes | No |
| `const int *const p` | No | No |

Use `const` parameters (`const char *s`) to promise a function won't modify the data.

## 7. Function pointers

A pointer can hold the address of a function, so functions can be passed to other functions:

```c
int add(int a, int b) { return a + b; }
int (*op)(int, int) = add;     // pointer to a function taking (int, int) returning int
printf("%d", op(2, 3));        // 5
```

The standard library's `qsort` takes a comparison function this way.

```c
int cmp(const void *a, const void *b) {
    int x = *(const int *)a, y = *(const int *)b;
    return (x > y) - (x < y);      // negative, 0 or positive
}

qsort(arr, n, sizeof(int), cmp);   // sorts arr in ascending order
```

`qsort` knows how to sort but not how to compare your data, so you hand it a function that does. The brackets in `(*op)` matter: `int *op(int, int)` would declare a function returning an `int *`.

## 8. Dangerous pointers

| Kind | What it is | Fix |
|---|---|---|
| **NULL pointer** | Holds `NULL` (address 0); dereferencing it crashes | Check `if (p != NULL)` before use |
| **Wild pointer** | Declared but never initialised: points anywhere | Always initialise, at least to `NULL` |
| **Dangling pointer** | Points to memory that has been freed, or to a local variable whose function has returned | Set pointers to `NULL` after `free`; never return the address of a local variable |
| **void pointer** | `void *` can hold any address but can't be dereferenced directly | Cast it to the right type first |

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,694px)" class="dg" viewBox="0 0 620 185" role="img" aria-labelledby="spl-bad-t"><title id="spl-bad-t">Null, wild and dangling pointers.</title><defs><marker id="ah-spl-bad" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-spl-bad-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-spl-bad-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line" x1="82" y1="69" x2="120" y2="69"/><line class="dg-line" x1="120" y1="57" x2="120" y2="81"/><line class="dg-line" x1="126" y1="62" x2="126" y2="76"/><line class="dg-line-b" x1="287" y1="69" x2="333" y2="69" marker-end="url(#ah-spl-bad-b)" stroke-dasharray="5 4"/><line class="dg-line-b" x1="492" y1="69" x2="538" y2="69" marker-end="url(#ah-spl-bad-b)" stroke-dasharray="5 4"/><text class="dg-t-strong" x="105" y="14" text-anchor="middle" style="font-size:14px">NULL pointer</text><rect class="dg-cell" x="20" y="50" width="62" height="38" rx="3"/><text x="51" y="69" text-anchor="middle" style="font-size:14px">NULL</text><text class="dg-t-strong" x="51" y="38" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">p</text><text class="dg-t-muted" x="105" y="120" text-anchor="middle" style="font-size:13px">points nowhere,</text><text class="dg-t-muted" x="105" y="138" text-anchor="middle" style="font-size:13px">on purpose</text><text class="dg-t-c" x="105" y="165" text-anchor="middle" style="font-size:13px">easy to test for</text><text class="dg-t-strong" x="310" y="14" text-anchor="middle" style="font-size:14px">wild pointer</text><rect class="dg-cell-b" x="225" y="50" width="62" height="38" rx="3"/><text class="dg-t-b" x="256" y="69" text-anchor="middle" style="font-size:14px">???</text><text class="dg-t-strong" x="256" y="38" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">p</text><rect class="dg-cell-dim" x="335" y="50" width="62" height="38" rx="3"/><text x="366" y="69" text-anchor="middle" style="font-size:14px">?</text><text class="dg-t-muted" x="310" y="120" text-anchor="middle" style="font-size:13px">never set:</text><text class="dg-t-muted" x="310" y="138" text-anchor="middle" style="font-size:13px">points anywhere</text><text class="dg-t-b" x="310" y="165" text-anchor="middle" style="font-size:13px">cannot be tested</text><text class="dg-t-strong" x="515" y="14" text-anchor="middle" style="font-size:14px">dangling pointer</text><rect class="dg-cell-b" x="430" y="50" width="62" height="38" rx="3"/><text class="dg-t-b" x="461" y="69" text-anchor="middle" style="font-size:14px">1000</text><text class="dg-t-strong" x="461" y="38" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">p</text><rect class="dg-cell-dim" x="540" y="50" width="62" height="38" rx="3"/><text x="571" y="69" text-anchor="middle" style="font-size:14px">freed</text><text class="dg-t-muted" x="515" y="120" text-anchor="middle" style="font-size:13px">the memory there</text><text class="dg-t-muted" x="515" y="138" text-anchor="middle" style="font-size:13px">is no longer yours</text><text class="dg-t-b" x="515" y="165" text-anchor="middle" style="font-size:13px">cannot be tested</text></svg><figcaption>Only the NULL pointer can be recognised with an if. The other two look like normal addresses, which is why setting unused pointers to NULL is such a good habit.</figcaption></figure>

```c
int *bad(void) {
    int local = 5;
    return &local;      // dangling: local disappears when bad() returns
}
```

## Summary

- `&x` is the address of `x`; `*p` is the value at the address in `p`.
- `p + 1` moves by `sizeof(*p)` bytes; subtracting pointers gives a number of elements.
- `a[i]` is `*(a + i)`; an array name decays to a pointer but is not itself assignable.
- Don't modify string literals through `char *`; use a `char` array if you need to change it.
- `const int *p` protects the data, `int *const p` protects the pointer.
- Initialise pointers, check for NULL, and never use memory after it is freed or out of scope.

## Check yourself

<details>
<summary>int a[] = {5, 10, 15}; int *p = a; printf("%d", *p + 1); What is printed?</summary>

`6`. `*p` is 5 (dereference binds tighter than `+`), then 1 is added. `*(p + 1)` would give 10.
</details>

<details>
<summary>If p is an int pointer holding 2000 and int is 4 bytes, what does p + 3 hold?</summary>

$2000 + 3 \times 4 = 2012$.
</details>

<details>
<summary>What is a dangling pointer?</summary>

A pointer that still holds the address of memory that is no longer valid, because it was freed or because it belonged to a function that has returned.
</details>
