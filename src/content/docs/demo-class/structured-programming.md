---
title: "Structured Programming (C): demo class prep"
description: "Demo classes and follow-up questions for Structured Programming in C."
sidebar:
  label: "Structured Programming (C)"
  order: 1
tableOfContents:
  maxHeadingLevel: 2
---

11 topics you could be asked to teach, with the basics first. Open a topic to see a short class, what to put on the whiteboard, and follow-up questions with answers.

To practise, read the steps once, close the page, and teach the topic aloud. [How to run the session](/demo-class/)

## 1. Variables and data types

**In one sentence:** A variable is a named place in memory, and its data type says what it can hold and how much space it takes.

<details class="demo-topic">
<summary>Class, whiteboard and questions<span class="sr-only">: Variables and data types</span></summary>

### Your class

| Step | Say | Write or draw |
|---|---|---|
| 1. Hook | To store your age, your grade and your CGPA, would you use the same kind of box for all three? | Title, then: age, grade, CGPA. Pause for an answer. |
| 2. Define | A variable is a labelled box in memory. The type decides the size of the box and what fits inside. | variable = name + type + value |
| 3. Show | Age is a whole number, so it is an int. A grade is one letter, so it is a char. CGPA has a decimal point, so it is a double. | The three declarations |
| 4. Explain | On most computers a char takes 1 byte, an int takes 4 and a double takes 8. A bigger box can hold a bigger range. | The size beside each line |
| 5. Warn | If I put 3.75 into an int, C does not round it. It cuts off the decimal part. | `int x = 3.75;` gives 3 |
| 6. Check | Which type would you use for a phone number that starts with zero? | Take answers. A string, because an int would drop the leading zero. |

### Your whiteboard

```c
int    age   = 20;      // whole number, usually 4 bytes
char   grade = 'A';     // one character, always 1 byte
double cgpa  = 3.75;    // decimal number, usually 8 bytes

int x = 3.75;           // x is 3: the .75 is lost

printf("%d %c %.2f\n", age, grade, cgpa);   // 20 A 3.75
```

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,672px)" class="dg" viewBox="0 0 600 170" role="img" aria-labelledby="spl-sizes-t"><title id="spl-sizes-t">char takes 1 byte, int 4 bytes and double 8 bytes.</title><defs><marker id="ah-spl-sizes" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-spl-sizes-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-spl-sizes-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><text class="dg-t-strong" x="15" y="32" text-anchor="start" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">char c = 'A'</text><rect class="dg-cell-a" x="175" y="15" width="38" height="34" rx="2"/><text class="dg-t-muted" x="225" y="32">1 byte</text><text class="dg-t-strong" x="15" y="82" text-anchor="start" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">int age = 20</text><rect class="dg-cell-b" x="175" y="65" width="38" height="34" rx="2"/><rect class="dg-cell-b" x="213" y="65" width="38" height="34" rx="2"/><rect class="dg-cell-b" x="251" y="65" width="38" height="34" rx="2"/><rect class="dg-cell-b" x="289" y="65" width="38" height="34" rx="2"/><text class="dg-t-muted" x="339" y="82">4 bytes</text><text class="dg-t-strong" x="15" y="132" text-anchor="start" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">double x = 3.75</text><rect class="dg-cell-c" x="175" y="115" width="38" height="34" rx="2"/><rect class="dg-cell-c" x="213" y="115" width="38" height="34" rx="2"/><rect class="dg-cell-c" x="251" y="115" width="38" height="34" rx="2"/><rect class="dg-cell-c" x="289" y="115" width="38" height="34" rx="2"/><rect class="dg-cell-c" x="327" y="115" width="38" height="34" rx="2"/><rect class="dg-cell-c" x="365" y="115" width="38" height="34" rx="2"/><rect class="dg-cell-c" x="403" y="115" width="38" height="34" rx="2"/><rect class="dg-cell-c" x="441" y="115" width="38" height="34" rx="2"/><text class="dg-t-muted" x="491" y="132">8 bytes</text></svg><figcaption>Draw each variable as a row of byte-sized boxes. This makes &quot;a bigger type takes more memory&quot; easy to see.</figcaption></figure>

### Follow-up questions

**The basics**

1. **What is the difference between float and double?** Both store decimals. A `float` is usually 4 bytes with about 6–7 correct digits, and a `double` is usually 8 bytes with about 15–16.
2. **What is the value of 5 / 2 in C?** It is 2, because dividing two integers drops the fraction. Write `5 / 2.0` to get 2.5.
3. **What does a variable hold before you give it a value?** A local variable holds garbage, meaning an unpredictable value. Global and static variables start at 0.
4. **What is the difference between declaring and initialising?** Declaring creates the variable: `int x;`. Initialising also gives it its first value: `int x = 5;`.

**Going deeper**

5. **What happens if an int gets too large?** That is overflow. For a signed `int` the result is undefined, so the program cannot be trusted. An `unsigned int` wraps around to 0.
6. **Is an int always 4 bytes?** No. C only promises at least 16 bits. Use `sizeof(int)` to find out on your machine.
7. **Why can you write `char c = 65`?** A `char` stores a small number. In ASCII, 65 is the code for `'A'`, so printing it with `%c` shows A.

**About teaching**

8. **How would you explain types to a beginner?** Use containers: you would not keep soup in an envelope. The container must suit what you put in it.

**Common mistake:** writing `float avg = total / count;` with two integers. The division happens first and loses the fraction. Write `(float) total / count`.

Full lesson: [C Basics](/structured-programming/c-basics/)

</details>

## 2. if–else and switch

**In one sentence:** Selection lets a program choose which statements to run, based on whether a condition is true.

<details class="demo-topic">
<summary>Class, whiteboard and questions<span class="sr-only">: if–else and switch</span></summary>

### Your class

| Step | Say | Write or draw |
|---|---|---|
| 1. Hook | You got 75 in an exam. How does a computer decide that your grade is A and not A+? | Title and marks = 75. Pause for an answer. |
| 2. Define | An if statement asks a yes-or-no question and runs its block only when the answer is yes. | `if (condition) { … }` |
| 3. Show | Is 75 at least 80? No, so move on. Is it at least 70? Yes, so print A and skip the rest. | The if–else ladder, then tick the line that runs |
| 4. Explain | The order matters. If I test 70 first, a student with 95 also gets A, and never reaches A+. | An arrow: test from top to bottom |
| 5. Compare | When you compare one variable with fixed values, such as menu choices, switch is easier to read. | The switch example |
| 6. Check | What happens if I forget break in case 1? | Take answers. It also runs case 2. This is called fall-through. |

### Your whiteboard

```c
if (marks >= 80) {
    printf("A+");
} else if (marks >= 70) {
    printf("A");             // runs when marks = 75
} else {
    printf("Below A");
}
```

```c
switch (choice) {
    case 1:
        printf("Deposit");
        break;               // leave the switch
    case 2:
        printf("Withdraw");
        break;
    default:
        printf("Invalid");   // nothing matched
}
```

### Follow-up questions

**The basics**

1. **When would you use switch instead of if–else?** When one integer or character is compared with fixed values. Use `if` for ranges and for conditions such as `x > 5 && y < 3`.
2. **What is the difference between `=` and `==`?** `=` stores a value and `==` compares two values. `if (x = 5)` stores 5 and is always true.
3. **What counts as true in C?** Any non-zero value is true, and zero is false.
4. **Is `default` compulsory in a switch?** No, but it is good practice, because it catches values you did not expect.

**Going deeper**

5. **Can switch test a string or a float?** No. It works only with integer types, including `char` and `enum`. Compare strings with `strcmp` and `if`.
6. **What is the dangling else problem?** In nested ifs without braces, an `else` belongs to the nearest unmatched `if`. Braces make your meaning clear.
7. **What is short-circuit evaluation?** In `a && b`, if `a` is false then `b` is never evaluated. This makes `if (n != 0 && 10 / n > 1)` safe.

**About teaching**

8. **How would you check that students understood?** Give them a mark of 80 and ask exactly which lines run. Boundary values show who is guessing.

**Common mistake:** putting a semicolon after the condition, as in `if (x > 0);`. The semicolon is an empty body, so the next block always runs.

Full lesson: [Control Flow](/structured-programming/control-flow/)

</details>

## 3. Loops

**In one sentence:** A loop repeats the same statements while a condition stays true.

<details class="demo-topic">
<summary>Class, whiteboard and questions<span class="sr-only">: Loops</span></summary>

### Your class

| Step | Say | Write or draw |
|---|---|---|
| 1. Hook | How would you print your name 100 times? Would you write 100 printf lines? | Title. Pause for an answer. |
| 2. Define | A loop repeats a block. Every loop needs a start, a condition to continue, and a change that moves it towards the end. | Start, Condition, Change |
| 3. Show | Let's add the numbers from 1 to 5. In a for loop, all three parts sit on one line. | The for loop |
| 4. Trace | Follow the values: i is 1 and sum is 1, then 2 and 3, then 3 and 6, then 4 and 10, then 5 and 15. | The trace table, one column at a time |
| 5. Compare | Use for when you know how many times. Use while when you don't. do–while always runs at least once. | The three names with one line each |
| 6. Check | What happens if I forget i++? | Take answers. i stays 1, so the loop never ends. |

### Your whiteboard

```c
int sum = 0;

for (int i = 1; i <= 5; i++) {   // start; condition; change
    sum = sum + i;
}

printf("%d", sum);               // 15
```

```text
i      1    2    3    4    5    6 → stop
sum    1    3    6   10   15

for         you know how many times
while       you stop when something happens
do–while    the body always runs at least once
```

### Follow-up questions

**The basics**

1. **What is the difference between `while` and `do–while`?** `while` tests before the body, so it may run zero times. `do–while` tests after the body, so it runs at least once.
2. **What is the difference between `break` and `continue`?** `break` leaves the loop completely. `continue` skips the rest of this round and goes to the next one.
3. **What is the difference between `i++` and `++i`?** Both add 1 to `i`. In an expression, `i++` gives the old value and `++i` gives the new one. As the last part of a `for` loop, they do the same job.
4. **Can every for loop be written as a while loop?** Yes. Put the start before the loop and the change at the end of the body. One difference: `continue` in the `while` version would skip the change.

**Going deeper**

5. **What is the time complexity of two nested loops?** If each runs n times, the body runs n × n times, so it is O(n²).
6. **What does `for (;;)` do?** It loops forever, because a missing condition counts as true. Servers and small devices use this on purpose, with `break` if they need to stop.
7. **How many times is the condition tested in the sum loop?** Six times: five times true, and once false when `i` is 6.

**About teaching**

8. **Students often get the count wrong by one. What would you do?** Trace a tiny case such as n = 3 by hand on the board. Counting real rounds works better than giving a rule.

**Common mistake:** writing `for (...);` with a semicolon at the end. The loop then repeats an empty body, and your block runs only once.

Full lesson: [Control Flow](/structured-programming/control-flow/)

</details>

## 4. Arrays

**In one sentence:** An array stores many values of the same type side by side in memory, and you reach each one by its index.

<details class="demo-topic">
<summary>Class, whiteboard and questions<span class="sr-only">: Arrays</span></summary>

### Your class

| Step | Say | Write or draw |
|---|---|---|
| 1. Hook | You need to store the marks of 60 students. Will you create 60 variables? | m1, m2, m3 … m60. Pause for an answer. |
| 2. Define | An array is one name for many values of the same type, stored side by side. | `int a[5];` |
| 3. Show | The first index is 0, not 1. So an array of 5 has indexes 0 to 4. | Five boxes with values and indexes |
| 4. Explain | Because the boxes are side by side, C can jump straight to any one. Start address plus index times size. | a[3] is at 1000 + 3 × 4 = 1012 |
| 5. Use | To visit every element, use a loop from 0 to less than n. | The for loop |
| 6. Check | In this array, is a[5] valid? | Take answers. No, the last one is a[4], and C will not warn you. |

### Your whiteboard

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,672px)" class="dg" viewBox="0 0 600 155" role="img" aria-labelledby="spl-array-t"><title id="spl-array-t">int a[5] in memory with indexes and addresses; a[5] is outside.</title><defs><marker id="ah-spl-array" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-spl-array-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-spl-array-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><rect class="dg-cell-a" x="70" y="45" width="82" height="44" rx="0"/><text class="dg-t-a" x="111" y="67" text-anchor="middle">10</text><text class="dg-t-strong" x="111" y="28" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">a[0]</text><text class="dg-t-muted" x="111" y="104" text-anchor="middle" style="font-size:12.5px">1000</text><rect class="dg-cell-a" x="152" y="45" width="82" height="44" rx="0"/><text class="dg-t-a" x="193" y="67" text-anchor="middle">20</text><text class="dg-t-strong" x="193" y="28" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">a[1]</text><text class="dg-t-muted" x="193" y="104" text-anchor="middle" style="font-size:12.5px">1004</text><rect class="dg-cell-a" x="234" y="45" width="82" height="44" rx="0"/><text class="dg-t-a" x="275" y="67" text-anchor="middle">30</text><text class="dg-t-strong" x="275" y="28" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">a[2]</text><text class="dg-t-muted" x="275" y="104" text-anchor="middle" style="font-size:12.5px">1008</text><rect class="dg-cell" x="316" y="45" width="82" height="44" rx="0"/><text x="357" y="67" text-anchor="middle">0</text><text class="dg-t-strong" x="357" y="28" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">a[3]</text><text class="dg-t-muted" x="357" y="104" text-anchor="middle" style="font-size:12.5px">1012</text><rect class="dg-cell" x="398" y="45" width="82" height="44" rx="0"/><text x="439" y="67" text-anchor="middle">0</text><text class="dg-t-strong" x="439" y="28" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">a[4]</text><text class="dg-t-muted" x="439" y="104" text-anchor="middle" style="font-size:12.5px">1016</text><rect class="dg-cell-b" x="480" y="45" width="82" height="44" rx="0"/><text class="dg-t-b" x="521" y="67" text-anchor="middle">?</text><text class="dg-t-b" x="521" y="28" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">a[5]</text><text class="dg-t-muted" x="521" y="104" text-anchor="middle" style="font-size:12.5px">1020</text><text class="dg-t-muted" x="10" y="104" style="font-size:12.5px">address</text><text class="dg-t-b" x="521" y="128" text-anchor="middle" style="font-size:13px">not yours</text><text class="dg-t-strong" x="275" y="138" text-anchor="middle" style="font-size:14px">a[3] is at 1000 + 3 × 4 = 1012</text></svg><figcaption>The array {10, 20, 30, 0, 0} starting at address 1000, with 4 bytes for each int. a[5] is outside the array.</figcaption></figure>

```c
int a[5] = {10, 20, 30};         // the rest become 0

for (int i = 0; i < 5; i++) {    // 0, 1, 2, 3, 4
    printf("%d ", a[i]);         // 10 20 30 0 0
}
```

### Follow-up questions

**The basics**

1. **Why does the index start at 0?** The index is the distance from the start. The first element is 0 steps away, so its address is the start address itself.
2. **What happens if you read `a[5]` in an array of size 5?** The behaviour is undefined. It may print garbage, crash, or seem to work, because C does not check the limits.
3. **Why is access by index O(1)?** The address is calculated in one step: start + index × size. The size of the array makes no difference.
4. **What is a 2-D array?** An array of arrays, like a table with rows and columns. `m[1][2]` means row 1, column 2. C stores it row by row.

**Going deeper**

5. **How is an array passed to a function?** The function receives the address of the first element, not a copy. So changes inside the function affect the original.
6. **Why must you also pass the size?** Inside the function the array is only a pointer, so `sizeof` gives the size of the pointer and not of the array.
7. **What are the weak points of an array?** The size is fixed once it is created, and inserting or deleting in the middle needs shifting, which is O(n).

**About teaching**

8. **How would you explain an index to a beginner?** Use seats in a row at a cinema. To reach seat 3, you walk 3 seats from the first one. The first seat is 0 steps away.

**Common mistake:** using `i <= n` instead of `i < n` in the loop. It reads one element past the end.

Full lesson: [Arrays and Strings](/structured-programming/arrays-strings/)

</details>

## 5. Strings

**In one sentence:** In C, a string is an array of characters that ends with a special character, `\0`.

<details class="demo-topic">
<summary>Class, whiteboard and questions<span class="sr-only">: Strings</span></summary>

### Your class

| Step | Say | Write or draw |
|---|---|---|
| 1. Hook | The word Hello has 5 letters. How many boxes does C need to store it? | Hello. Pause for an answer. Most will say 5. |
| 2. Define | It needs 6. A string is an array of characters with a marker at the end, called the null character. | H e l l o \0 |
| 3. Explain | The marker matters because C does not store the length. Functions read letter by letter until they meet \0. | Circle the \0 |
| 4. Show | strlen counts 5, the letters only. sizeof counts 6, the whole array. | strlen = 5, sizeof = 6 |
| 5. Warn | You cannot compare two strings with ==. That compares addresses. Use strcmp, which gives 0 when they are equal. | `strcmp(a, b) == 0` |
| 6. Check | Can I store Hello in char s[5]? | Take answers. The letters fit, but the \0 does not, so it is not a proper string. |

### Your whiteboard

```text
index     0    1    2    3    4    5
value     H    e    l    l    o    \0    ← end marker

strlen(s) = 5      letters only
sizeof(s) = 6      the whole array
```

```c
char s[] = "Hello";

// Walk along until the end marker.
int length = 0;
while (s[length] != '\0') {
    length++;
}

printf("%d", length);             // 5
```

### Follow-up questions

**The basics**

1. **What is the difference between `'A'` and `"A"`?** `'A'` is one character. `"A"` is a string of two characters, `A` and `\0`.
2. **How do you copy a string?** Use `strcpy(dest, src)`. You cannot write `dest = src` for arrays, and `dest` must be large enough.
3. **How do you check if two strings are equal?** `strcmp(a, b) == 0`. A result below or above 0 tells you which one comes first in order.
4. **Why does `scanf("%s", s)` not need `&`?** The name of an array already gives the address of its first element.

**Going deeper**

5. **Why is `gets()` dangerous?** It cannot know the size of the array, so long input writes past the end. It was removed from C in 2011. Use `fgets(s, sizeof s, stdin)`.
6. **What is the difference between `char s[] = "Hi"` and `char *p = "Hi"`?** `s` is your own array, which you can change. `p` points to a string literal, and changing that is undefined behaviour.
7. **What is the time complexity of `strlen`?** O(n), because it walks to the end every time. Avoid calling it again and again in a loop condition.

**About teaching**

8. **How would you show why \0 is needed?** Ask a student to read letters aloud from a long row with no end marked. They won't know where to stop, and neither does C.

**Common mistake:** forgetting the extra space for `\0`. A word of n letters needs n + 1 characters.

Full lesson: [Arrays and Strings](/structured-programming/arrays-strings/)

</details>

## 6. Functions: call by value and by address

**In one sentence:** A function is a named block of code for one job; C gives it copies of the values, so changing the originals needs their addresses.

<details class="demo-topic">
<summary>Class, whiteboard and questions<span class="sr-only">: Functions: call by value and by address</span></summary>

### Your class

| Step | Say | Write or draw |
|---|---|---|
| 1. Hook | I write a swap function, call it, and the two numbers don't change. Why not? | Title and x = 1, y = 2. Pause for an answer. |
| 2. Define | A function is a named block that does one job. It takes inputs, called parameters, and can return a result. | return type, name, parameters |
| 3. Show | When I call swap(x, y), C copies 1 and 2 into a and b. The swap happens only to the copies. | Two pairs of boxes: main and swap |
| 4. Fix | So send the addresses. Now the function can go to the original boxes and change them. | `swap(&x, &y)` and `int *a, int *b` |
| 5. Explain | Think of homework. If I give you a photocopy, my page stays clean. If I give you my address, you can come and write on the original. | value = copy, address = original |
| 6. Check | Why does scanf need the & sign? | Take answers. It must change your variable, so it needs the address. |

### Your whiteboard

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,717px)" class="dg" viewBox="0 0 640 290" role="img" aria-labelledby="spl-swap-t"><title id="spl-swap-t">swap by value changes only the copies; swap by pointer changes x and y in main.</title><defs><marker id="ah-spl-swap" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-spl-swap-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-spl-swap-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><rect class="dg-cell" x="10" y="32" width="300" height="100" rx="10"/><rect class="dg-cell-dim" x="10" y="155" width="300" height="100" rx="10"/><rect class="dg-cell" x="330" y="32" width="300" height="100" rx="10"/><rect class="dg-cell-dim" x="330" y="155" width="300" height="100" rx="10"/><line class="dg-line" x1="117" y1="110" x2="117" y2="166" marker-end="url(#ah-spl-swap)"/><line class="dg-line" x1="227" y1="110" x2="227" y2="166" marker-end="url(#ah-spl-swap)"/><path class="dg-line-a" d="M405,211 H380 V91 H403" marker-end="url(#ah-spl-swap-a)"/><path class="dg-line-a" d="M579,211 H604 V91 H581" marker-end="url(#ah-spl-swap-a)"/><text class="dg-t-strong" x="160" y="14" text-anchor="middle">swap(x, y): copies</text><text class="dg-t-muted" x="22" y="48" style="font-size:13px">main</text><text class="dg-t-muted" x="22" y="240" style="font-size:13px">swap</text><text class="dg-t-strong" x="480" y="14" text-anchor="middle">swap(&amp;x, &amp;y): addresses</text><text class="dg-t-muted" x="342" y="48" style="font-size:13px">main</text><text class="dg-t-muted" x="342" y="240" style="font-size:13px">swap</text><rect class="dg-cell" x="85" y="72" width="64" height="38" rx="3"/><text x="117" y="91" text-anchor="middle">1</text><text class="dg-t-strong" x="117.0" y="60" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">x</text><rect class="dg-cell" x="195" y="72" width="64" height="38" rx="3"/><text x="227" y="91" text-anchor="middle">2</text><text class="dg-t-strong" x="227.0" y="60" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">y</text><rect class="dg-cell-b" x="85" y="192" width="64" height="38" rx="3"/><text class="dg-t-b" x="117" y="211" text-anchor="middle">1 → 2</text><text class="dg-t-strong" x="117.0" y="180" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">a</text><rect class="dg-cell-b" x="195" y="192" width="64" height="38" rx="3"/><text class="dg-t-b" x="227" y="211" text-anchor="middle">2 → 1</text><text class="dg-t-strong" x="227.0" y="180" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">b</text><text class="dg-t-muted" x="172" y="143" text-anchor="middle" style="font-size:12.5px">copied</text><rect class="dg-cell-c" x="405" y="72" width="64" height="38" rx="3"/><text class="dg-t-c" x="437" y="91" text-anchor="middle">1 → 2</text><text class="dg-t-strong" x="437.0" y="60" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">x</text><rect class="dg-cell-c" x="515" y="72" width="64" height="38" rx="3"/><text class="dg-t-c" x="547" y="91" text-anchor="middle">2 → 1</text><text class="dg-t-strong" x="547.0" y="60" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">y</text><rect class="dg-cell-a" x="405" y="192" width="64" height="38" rx="3"/><text class="dg-t-a" x="437" y="211" text-anchor="middle">&amp;x</text><text class="dg-t-strong" x="437.0" y="180" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">a</text><rect class="dg-cell-a" x="515" y="192" width="64" height="38" rx="3"/><text class="dg-t-a" x="547" y="211" text-anchor="middle">&amp;y</text><text class="dg-t-strong" x="547.0" y="180" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">b</text><text class="dg-t-b" x="160" y="275" text-anchor="middle" style="font-size:14px">main still has 1 and 2</text><text class="dg-t-c" x="480" y="275" text-anchor="middle" style="font-size:14px">main now has 2 and 1</text></svg><figcaption>Left: swap works on copies, so main does not change. Right: swap has the addresses, so it changes x and y themselves.</figcaption></figure>

```c
void swap(int *a, int *b) {   // receives two addresses
    int temp = *a;            // keep the first value
    *a = *b;
    *b = temp;
}

int main(void) {
    int x = 1, y = 2;
    swap(&x, &y);             // x is 2, y is 1
    return 0;
}
```

### Follow-up questions

**The basics**

1. **Why do we use functions?** To avoid repeating code, to split a big problem into small ones, and to test each part alone.
2. **What is the difference between a parameter and an argument?** A parameter is the variable in the function definition. An argument is the actual value you pass when you call it.
3. **Does C have call by reference?** Strictly, no. C always passes by value. We get the same effect by passing an address, which is itself copied.
4. **What is a function prototype?** A line such as `int add(int, int);` before the function is used. It tells the compiler the types, so it can check the call.

**Going deeper**

5. **What is the difference between a local and a global variable?** A local variable exists only inside its block. A global one is visible in the whole file and lasts for the whole program.
6. **What does `static` do to a local variable?** It keeps its value between calls. It is created once, and only that function can see it.
7. **Can a function return two values?** Not directly with `return`. You can return a structure, or pass addresses for the results.

**About teaching**

8. **How would you make this clear without code?** Give a student a photocopy to write on, then the original page. Ask which one changed mine.

**Common mistake:** returning the address of a local variable. The variable disappears when the function ends, so the address is no longer valid.

Full lesson: [Functions](/structured-programming/functions/)

</details>

## 7. Recursion

**In one sentence:** Recursion is when a function solves a problem by calling itself on a smaller version, until it reaches a case it can answer directly.

<details class="demo-topic">
<summary>Class, whiteboard and questions<span class="sr-only">: Recursion</span></summary>

### Your class

| Step | Say | Write or draw |
|---|---|---|
| 1. Hook | You are in a queue and want to know your position. You can only talk to the person in front. What do you ask? | Title. Pause for an answer. |
| 2. Define | You ask for their position and add 1. They do the same. The first person just says 1. That is recursion. | 1. Base case   2. Smaller problem |
| 3. Show | Factorial works the same way. 4 factorial is 4 times 3 factorial. | 4! = 4 × 3! |
| 4. Trace | The calls pile up: 4, 3, 2, 1. Then 1 answers, and the results come back: 1, 2, 6, 24. | The stack of calls, down and then up |
| 5. Explain | The base case stops the process. Without it, the calls never end and the stack runs out of space. | Circle the base case in the code |
| 6. Check | In this code, what would factorial(0) give? | Take answers. 1, because the base case is `n <= 1`. |

### Your whiteboard

```c
int factorial(int n) {
    if (n <= 1) {
        return 1;                    // base case: stop here
    }
    return n * factorial(n - 1);     // smaller problem
}
```

```text
going down                 coming back up

factorial(4)               4 × 6 = 24   answer
  factorial(3)             3 × 2 = 6
    factorial(2)           2 × 1 = 2
      factorial(1)   →     1            base case
```

### Follow-up questions

**The basics**

1. **What two things does every recursive function need?** A base case that stops it, and a recursive call that moves closer to the base case.
2. **What happens without a base case?** The function keeps calling itself until the stack is full. This is a stack overflow, and the program crashes.
3. **What is the time and space complexity of factorial(n)?** O(n) time and O(n) space, because n calls wait on the stack at the same time.
4. **Recursion or a loop: which is better?** A loop usually uses less memory. Recursion is clearer for problems that contain smaller copies of themselves, such as trees.

**Going deeper**

5. **Why is recursive Fibonacci slow?** It solves the same subproblems again and again, so the time grows exponentially. Storing the answers makes it O(n).
6. **What is tail recursion?** The recursive call is the very last action, with nothing left to do after it. A compiler may then turn it into a loop.
7. **What is stored on the stack for each call?** Its parameters, its local variables and the return address.

**About teaching**

8. **A student cannot follow recursion. What do you do?** Act it out. Four students stand in a line, each holding one call, and pass the answers back.

**Common mistake:** forgetting to return the recursive result. Writing `factorial(n - 1);` alone calculates the answer and throws it away.

Full lesson: [Functions](/structured-programming/functions/)

</details>

## 8. Pointers

**In one sentence:** A pointer is a variable that stores the address of another variable.

<details class="demo-topic">
<summary>Class, whiteboard and questions<span class="sr-only">: Pointers</span></summary>

### Your class

| Step | Say | Write or draw |
|---|---|---|
| 1. Hook | I can give you a book, or I can tell you which shelf it is on. What is the difference? | Title. Pause for an answer. |
| 2. Define | A pointer is the shelf number. It does not hold the value. It holds the address where the value lives. | pointer = stores an address |
| 3. Show | x holds 10 and lives at address 1000. p holds 1000. So p points to x. | Two boxes and an arrow |
| 4. Explain | Two symbols matter. `&` means "address of". `*` means "go to that address". | `&x` is 1000, `*p` is 10 |
| 5. Use | If I write `*p = 20`, I go to address 1000 and change what is there. So x becomes 20. | `*p = 20`, then cross out 10 in x |
| 6. Check | After this, what does printf of x show? | Take answers. 20, even though we never wrote x = 20. |

### Your whiteboard

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,627px)" class="dg" viewBox="0 0 560 170" role="img" aria-labelledby="spl-ptr-t"><title id="spl-ptr-t">p holds 1000, the address of x, and x holds 10.</title><defs><marker id="ah-spl-ptr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-spl-ptr-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-spl-ptr-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line-a" x1="200" y1="73" x2="348" y2="73" marker-end="url(#ah-spl-ptr-a)"/><rect class="dg-cell-a" x="110" y="50" width="90" height="46" rx="3"/><text class="dg-t-a" x="155" y="73" text-anchor="middle">1000</text><text class="dg-t-strong" x="155.0" y="38" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">p</text><text class="dg-t-muted" x="155" y="109" text-anchor="middle" style="font-size:12px">address 2000</text><rect class="dg-cell-c" x="350" y="50" width="90" height="46" rx="3"/><text class="dg-t-c" x="395" y="73" text-anchor="middle">10</text><text class="dg-t-strong" x="395.0" y="38" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">x</text><text class="dg-t-muted" x="395" y="109" text-anchor="middle" style="font-size:12px">address 1000</text><text class="dg-t-muted" x="274" y="58" text-anchor="middle" style="font-size:13px">points to</text><text class="dg-t-a" x="155" y="138" text-anchor="middle" style="font-size:13px">p is 1000, &amp;p is 2000</text><text class="dg-t-c" x="395" y="138" text-anchor="middle" style="font-size:13px">*p and x are both 10, &amp;x is 1000</text></svg><figcaption>x lives at address 1000, and p stores that address. The addresses are made up for the example.</figcaption></figure>

```c
int  x = 10;
int *p = &x;        // p stores the address of x

printf("%d", *p);   // 10: go to the address and read

*p = 20;            // go to the address and write
printf("%d", x);    // 20: x has changed
```

### Follow-up questions

**The basics**

1. **What do `&` and `*` do?** `&x` gives the address of `x`. `*p` goes to the address stored in `p` and uses the value there.
2. **Why do we need pointers?** To let a function change a caller's variable, to use dynamic memory, to pass large data without copying, and to build linked structures.
3. **What is a NULL pointer?** A pointer that points to nothing. Check for it before using `*p`, because reading through NULL is undefined and usually crashes.
4. **If p points to an int at 1000, what is p + 1?** 1004 when an int is 4 bytes. Pointer arithmetic moves by whole elements, not by single bytes.

**Going deeper**

5. **How are arrays and pointers related?** In most expressions an array name becomes the address of its first element, so `a[i]` means `*(a + i)`. But an array is not a pointer: `sizeof` shows the difference.
6. **What is a dangling pointer?** A pointer to memory that is no longer valid, for example after `free(p)`. Set it to NULL after freeing.
7. **What is a void pointer?** A pointer with no type. It can hold any object's address, but you must convert it to a typed pointer before using `*`.

**About teaching**

8. **How would you teach pointers to someone who is afraid of them?** Use house addresses. Writing down an address doesn't move the house, and two people can hold the same address.

**Common mistake:** using a pointer before giving it an address. `int *p; *p = 5;` writes to an unknown place.

Full lesson: [Pointers](/structured-programming/pointers/)

</details>

## 9. Structures

**In one sentence:** A structure groups related values of different types under one name.

<details class="demo-topic">
<summary>Class, whiteboard and questions<span class="sr-only">: Structures</span></summary>

### Your class

| Step | Say | Write or draw |
|---|---|---|
| 1. Hook | A student has an ID, a name and a CGPA. Can one array store all three? | Title. Pause for an answer. |
| 2. Define | No, an array needs one type. A structure lets us group different types into one unit. | struct = one record, many types |
| 3. Show | First I describe the form. Then I fill in one copy of it for Rina. | The struct and one variable |
| 4. Use | To reach a member, use the dot. If you have a pointer to the structure, use the arrow. | `s1.cgpa` and `p->cgpa` |
| 5. Extend | For a whole class, make an array of structures. Each element is a complete student. | `struct Student class[60];` |
| 6. Check | How do I get the CGPA of the third student? | Take answers. `class[2].cgpa`, because we count from 0. |

### Your whiteboard

```c
struct Student {
    int   id;
    char  name[20];
    float cgpa;
};                                       // note the semicolon

struct Student s1 = {101, "Rina", 3.75};
struct Student *p = &s1;

printf("%s %.2f\n", s1.name, s1.cgpa);   // Rina 3.75
printf("%.2f\n", p->cgpa);               // same as (*p).cgpa
```

```text
              s1
      ┌───────────────┐
id    │ 101           │
name  │ "Rina"        │
cgpa  │ 3.75          │
      └───────────────┘
```

### Follow-up questions

**The basics**

1. **What is the difference between an array and a structure?** An array holds many values of one type and uses an index. A structure holds values of different types and uses member names.
2. **When do you use `.` and when `->`?** Use `.` with a structure variable and `->` with a pointer to a structure. `p->id` means `(*p).id`.
3. **What is the difference between a structure and a union?** In a structure every member has its own space. In a union all members share the same space, so only one holds a useful value at a time.
4. **Can you copy one structure into another with `=`?** Yes. `s2 = s1;` copies every member. But you cannot compare two structures with `==`.

**Going deeper**

5. **Why can sizeof a structure be larger than the sum of its members?** The compiler may add empty bytes, called padding, so that each member sits at an address the processor can read efficiently.
6. **Should you pass a structure by value or by pointer?** By pointer if it is large, because passing by value copies everything. Add `const` if the function should not change it.
7. **What is a self-referential structure?** One that contains a pointer to its own type, such as a linked list node with `struct Node *next;`.

**About teaching**

8. **What everyday example would you use?** A printed admission form. The blank form is the structure, and each filled form is a variable.

**Common mistake:** forgetting the semicolon after the closing brace of the structure.

Full lesson: [Structures and Unions](/structured-programming/structures-unions/)

</details>

## 10. Dynamic memory: malloc and free

**In one sentence:** Dynamic memory lets a program ask for memory while it is running, when the size is not known in advance.

<details class="demo-topic">
<summary>Class, whiteboard and questions<span class="sr-only">: Dynamic memory: malloc and free</span></summary>

### Your class

| Step | Say | Write or draw |
|---|---|---|
| 1. Hook | You write a program for marks, but you don't know how many students will come. What size do you give the array? | `int marks[ ? ];` Pause for an answer. |
| 2. Define | If you guess 1000, you waste space or run out. Instead, ask for the exact amount while the program runs. | Ask, Check, Use, Free |
| 3. Show | malloc finds a block on the heap and returns its address. We keep that address in a pointer. | The stack, the heap and an arrow |
| 4. Code | Ask with malloc. Check for NULL. Use it like a normal array. | The code, one step at a time |
| 5. Warn | When you finish, give it back with free. If you forget, the memory stays taken. That is a memory leak. | Underline `free(a)` |
| 6. Check | After free(a), is a NULL? | Take answers. No, it still holds the old address. That is why we set it to NULL. |

### Your whiteboard

```c
int n = 4;

// 1. Ask for space for n ints.
int *a = malloc(n * sizeof(int));

// 2. Check that we got it.
if (a == NULL) {
    return 1;
}

// 3. Use it like an array.
for (int i = 0; i < n; i++) {
    a[i] = i * i;
}

// 4. Give it back.
free(a);
a = NULL;
```

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,694px)" class="dg" viewBox="0 0 620 245" role="img" aria-labelledby="spl-malloc-t"><title id="spl-malloc-t">arr on the stack points to a block on the heap; after free the block is gone but arr still holds the address.</title><defs><marker id="ah-spl-malloc" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-spl-malloc-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-spl-malloc-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line-a" x1="140" y1="53" x2="278" y2="53" marker-end="url(#ah-spl-malloc-a)"/><line class="dg-line-a" x1="140" y1="123" x2="278" y2="123" marker-end="url(#ah-spl-malloc-a)"/><line class="dg-line-b" x1="140" y1="193" x2="278" y2="193" marker-end="url(#ah-spl-malloc-b)" stroke-dasharray="5 4"/><text class="dg-t-a" x="100" y="14" text-anchor="middle" style="font-size:14px">stack</text><text class="dg-t-b" x="400" y="14" text-anchor="middle" style="font-size:14px">heap</text><rect class="dg-cell-a" x="60" y="34" width="80" height="38" rx="3"/><text class="dg-t-a" x="100" y="53" text-anchor="middle">5000</text><text class="dg-t-strong" x="48" y="53" text-anchor="end" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">arr</text><rect class="dg-cell" x="280" y="34" width="58" height="38" rx="0"/><text x="309" y="53" text-anchor="middle">?</text><rect class="dg-cell" x="338" y="34" width="58" height="38" rx="0"/><text x="367" y="53" text-anchor="middle">?</text><rect class="dg-cell" x="396" y="34" width="58" height="38" rx="0"/><text x="425" y="53" text-anchor="middle">?</text><rect class="dg-cell" x="454" y="34" width="58" height="38" rx="0"/><text x="483" y="53" text-anchor="middle">?</text><text class="dg-t-muted" x="524" y="53" style="font-size:13px">after malloc</text><rect class="dg-cell-a" x="60" y="104" width="80" height="38" rx="3"/><text class="dg-t-a" x="100" y="123" text-anchor="middle">5000</text><text class="dg-t-strong" x="48" y="123" text-anchor="end" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">arr</text><rect class="dg-cell-c" x="280" y="104" width="58" height="38" rx="0"/><text class="dg-t-c" x="309" y="123" text-anchor="middle">0</text><rect class="dg-cell-c" x="338" y="104" width="58" height="38" rx="0"/><text class="dg-t-c" x="367" y="123" text-anchor="middle">1</text><rect class="dg-cell-c" x="396" y="104" width="58" height="38" rx="0"/><text class="dg-t-c" x="425" y="123" text-anchor="middle">4</text><rect class="dg-cell-c" x="454" y="104" width="58" height="38" rx="0"/><text class="dg-t-c" x="483" y="123" text-anchor="middle">9</text><text class="dg-t-muted" x="524" y="123" style="font-size:13px">after the loop</text><rect class="dg-cell-b" x="60" y="174" width="80" height="38" rx="3"/><text class="dg-t-b" x="100" y="193" text-anchor="middle">5000</text><text class="dg-t-strong" x="48" y="193" text-anchor="end" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">arr</text><rect class="dg-cell-dim" x="280" y="174" width="58" height="38" rx="0"/><rect class="dg-cell-dim" x="338" y="174" width="58" height="38" rx="0"/><rect class="dg-cell-dim" x="396" y="174" width="58" height="38" rx="0"/><rect class="dg-cell-dim" x="454" y="174" width="58" height="38" rx="0"/><text class="dg-t-muted" x="524" y="193" style="font-size:13px">after free</text><text class="dg-t-b" x="209" y="182" text-anchor="middle" style="font-size:12.5px">dangling</text></svg><figcaption>The pointer lives on the stack and the block lives on the heap. After free, the pointer still holds the old address.</figcaption></figure>

### Follow-up questions

**The basics**

1. **What is the difference between `malloc` and `calloc`?** `malloc(bytes)` leaves garbage in the block. `calloc(count, size)` takes two arguments and sets every byte to 0.
2. **What is a memory leak?** Memory that was allocated but never freed, when no pointer to it remains. A long-running program may slowly run out of memory.
3. **What is the difference between the stack and the heap?** The stack holds local variables and is cleaned automatically. The heap holds memory you ask for, and you must free it.
4. **What does `malloc` return if it fails?** NULL. Always check before using the memory.

**Going deeper**

5. **What does `realloc` do?** It changes the size of a block. It may move the data to a new place, so store the result in a temporary pointer first in case it fails.
6. **What happens if you free the same block twice?** The behaviour is undefined, and it often crashes. Setting the pointer to NULL helps, because `free(NULL)` does nothing.
7. **Do you need to cast the result of `malloc`?** Not in C, because `void *` converts automatically. In C++ you must cast.

**About teaching**

8. **How would you explain free?** It is like a library book. If nobody returns books, the shelves become empty even though nobody is reading.

**Common mistake:** writing `malloc(n)` instead of `malloc(n * sizeof(int))`. That asks for n bytes, not n integers.

Full lesson: [Dynamic Memory](/structured-programming/dynamic-memory/)

</details>

## 11. File handling

**In one sentence:** File handling lets a program save data on disk, so the data is still there after the program ends.

<details class="demo-topic">
<summary>Class, whiteboard and questions<span class="sr-only">: File handling</span></summary>

### Your class

| Step | Say | Write or draw |
|---|---|---|
| 1. Hook | You type 50 marks into a program and close it. Where did the marks go? | Title. Pause for an answer. |
| 2. Define | Variables live in memory and disappear. A file lives on the disk and stays. | memory = temporary, file = permanent |
| 3. Steps | Every file program has the same steps: open, check, read or write, and close. | Open → Check → Use → Close |
| 4. Show | fopen takes a name and a mode. Here "w" means write. | The code |
| 5. Warn | Be careful: "w" erases the old file. To add at the end, use "a". | The three modes |
| 6. Check | I want to keep yesterday's marks and add today's. Which mode? | Take answers. "a", for append. |

### Your whiteboard

```c
FILE *fp = fopen("marks.txt", "w");   // 1. open

if (fp == NULL) {                     // 2. check
    printf("Cannot open the file");
    return 1;
}

fprintf(fp, "%d %s\n", 75, "Rina");   // 3. write

fclose(fp);                           // 4. close
```

```text
mode    if the file exists        if it does not
"r"     read from the start       fails, returns NULL
"w"     ERASE, then write         creates it
"a"     keep, write at the end    creates it
```

### Follow-up questions

**The basics**

1. **Why must you check if `fopen` returned NULL?** The file may not exist, or you may not have permission. Using a NULL file pointer is undefined and usually crashes.
2. **Why should you close a file?** Output first waits in a buffer in memory. `fclose` writes what is left to the disk and releases the file.
3. **What is the difference between "w" and "a"?** `"w"` erases the old contents. `"a"` keeps them and writes at the end.
4. **What is the difference between `fprintf` and `printf`?** They format text the same way. `printf` writes to the screen, and `fprintf` writes to the file you name.

**Going deeper**

5. **What is the difference between a text file and a binary file?** A text file stores characters that people can read. A binary file stores the bytes as they are in memory, using `fwrite` and `fread`.
6. **Why is `while (!feof(fp))` a mistake?** `feof` becomes true only after a read has failed, so the last line is often processed twice. Test the read itself: `while (fgets(...) != NULL)`.
7. **How do you jump to a certain place in a file?** `fseek` moves the position, `ftell` tells you where you are, and `rewind` goes back to the start.

**About teaching**

8. **How would you make this practical in class?** Write a file, close the program, and open the file in a text editor. Seeing the data outside the program makes the point.

**Common mistake:** opening an important file with `"w"` just to look at it. Its contents are lost immediately.

Full lesson: [File Handling](/structured-programming/file-handling/)

</details>
