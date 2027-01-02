---
title: "Data Structures: demo class prep"
description: "Demo classes and follow-up questions for Data Structures."
sidebar:
  label: "Data Structures"
  order: 4
tableOfContents:
  maxHeadingLevel: 2
---

11 topics you could be asked to teach, with the basics first. Open a topic to see a short class, what to put on the whiteboard, and follow-up questions with answers.

To practise, read the steps once, close the page, and teach the topic aloud. [How to run the session](/demo-class/)

## 1. Arrays: access, insert and delete

**In one sentence:** An array keeps items side by side in memory, so reaching any item is instant but inserting in the middle is slow.

<details class="demo-topic">
<summary>Class, whiteboard and questions<span class="sr-only">: Arrays: access, insert and delete</span></summary>

### Your class

| Step | Say | Write or draw |
|---|---|---|
| 1. Hook | Everyone in the front row is sitting side by side. A new person wants the second seat. What must happen? | A row of seats. Pause for an answer. |
| 2. Define | Everyone after them must move one seat. That is exactly how an array works. | Array: same type, side by side |
| 3. Access | To read index 3, the computer calculates the address in one step. It does not walk there. | address = start + index × size → O(1) |
| 4. Insert | To insert 15 at index 1, move the last item first, then the one before it, and so on. | The shifting, right to left |
| 5. Cost | If there are n items, we may have to move all of them. So insertion is O(n). | insert and delete: O(n) |
| 6. Check | Which is the cheapest place to insert? | Take answers. At the end, when there is free space: nothing moves. |

### Your whiteboard

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,538px)" class="dg" viewBox="0 0 480 185" role="img" aria-labelledby="demo-arrins-t"><title id="demo-arrins-t">Inserting 15 at index 1: 30 and 20 move right, then 15 goes in.</title><defs><marker id="ah-demo-arrins" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-demo-arrins-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-demo-arrins-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line-a" x1="195" y1="64" x2="262" y2="119" marker-end="url(#ah-demo-arrins-a)"/><line class="dg-line-a" x1="265" y1="64" x2="332" y2="119" marker-end="url(#ah-demo-arrins-a)"/><text class="dg-t-muted" x="8" y="42">before</text><rect class="dg-cell" x="90" y="22" width="70" height="40" rx="4"/><text x="125" y="42" text-anchor="middle">10</text><rect class="dg-cell" x="160" y="22" width="70" height="40" rx="4"/><text x="195" y="42" text-anchor="middle">20</text><rect class="dg-cell" x="230" y="22" width="70" height="40" rx="4"/><text x="265" y="42" text-anchor="middle">30</text><rect class="dg-cell-dim" x="300" y="22" width="70" height="40" rx="4"/><text class="dg-t-muted" x="8" y="142">after</text><rect class="dg-cell" x="90" y="122" width="70" height="40" rx="4"/><text x="125" y="142" text-anchor="middle">10</text><text class="dg-t-muted" x="125" y="176" text-anchor="middle">0</text><rect class="dg-cell-b" x="160" y="122" width="70" height="40" rx="4"/><text class="dg-t-b" x="195" y="142" text-anchor="middle">15</text><text class="dg-t-muted" x="195" y="176" text-anchor="middle">1</text><rect class="dg-cell" x="230" y="122" width="70" height="40" rx="4"/><text x="265" y="142" text-anchor="middle">20</text><text class="dg-t-muted" x="265" y="176" text-anchor="middle">2</text><rect class="dg-cell" x="300" y="122" width="70" height="40" rx="4"/><text x="335" y="142" text-anchor="middle">30</text><text class="dg-t-muted" x="335" y="176" text-anchor="middle">3</text><text class="dg-t-a" x="330" y="82" style="font-size:13px">① 30 moves first</text><text class="dg-t-a" x="205" y="102" text-anchor="middle" style="font-size:13px">②</text><text class="dg-t-b" x="128" y="102" text-anchor="middle" style="font-size:13px">③ put 15</text></svg><figcaption>Insert 15 at index 1. Move the last item first, so nothing is overwritten.</figcaption></figure>

```c
// Insert x at position pos. The array must have a free place.
for (int i = n; i > pos; i--) {
    a[i] = a[i - 1];        // move right, starting from the end
}
a[pos] = x;
n++;
```

```text
access a[i]           O(1)
search (unsorted)     O(n)
insert / delete       O(n)    because items shift
```

### Follow-up questions

**The basics**

1. **Why is access O(1)?** All items have the same size and sit side by side, so the address comes from one calculation.
2. **Why do we shift from the end when inserting?** If you start from the front, you overwrite the next item before you have saved it.
3. **What is the difference between an array and a linked list?** An array has instant access but slow insertion. A linked list has slow access but fast insertion once you are at the right place.
4. **How do you search an array?** Linear search in O(n). If it is sorted, binary search in O(log n).

**Going deeper**

5. **What is a dynamic array?** One that grows, such as `vector` in C++ or `ArrayList` in Java. When full, it copies everything to a larger array.
6. **If copying costs O(n), why is adding at the end called O(1)?** It is O(1) on average over many additions, which is called amortised. Doubling the size makes copying rare.
7. **How is a 2-D array stored?** In C, row by row. The address of `a[i][j]` is start + (i × columns + j) × size.

**About teaching**

8. **How would you show shifting to the class?** Let students stand in a row and insert one person. They feel why the last person must move first.

**Common mistake:** shifting from left to right. That copies the same value into every later place.

Full lesson: [Arrays](/data-structures/arrays/)

</details>

## 2. Linked list

**In one sentence:** A linked list is a chain of nodes, where each node holds a value and the address of the next node.

<details class="demo-topic">
<summary>Class, whiteboard and questions<span class="sr-only">: Linked list</span></summary>

### Your class

| Step | Say | Write or draw |
|---|---|---|
| 1. Hook | In a treasure hunt, each clue tells you where the next clue is. Can you jump straight to clue 5? | Title. Pause for an answer. |
| 2. Define | No, you must follow them one by one. A linked list is the same: each node knows only the next node. | node = value + next |
| 3. Draw | The first pointer is called head. The last node points to NULL, which means the end. | head → 10 → 20 → 30 → NULL |
| 4. Insert | To add 25 after 20: first, 25 points to 30. Then 20 points to 25. Nothing has to move. | Two new arrows, numbered 1 and 2 |
| 5. Warn | The order matters. If I change 20 first, I lose the address of 30 and the rest of the list. | Circle step 1 |
| 6. Check | How many steps to reach the last of n nodes? | Take answers. n, so access is O(n). |

### Your whiteboard

<figure class="diagram"><svg style="--dg-min:460px" class="dg" viewBox="0 0 520 220" role="img" aria-labelledby="llins-t"><title id="llins-t">Inserting 25 after 20 in the list 10, 20, 30: first point the new node at 30, then point 20 at the new node.</title><defs><marker id="ah-llins" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-llins-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-llins-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line" x1="30" y1="46" x2="30" y2="72" marker-end="url(#ah-llins)"/><line class="dg-line" x1="70" y1="95" x2="140" y2="95" marker-end="url(#ah-llins)"/><line class="dg-line" x1="200" y1="95" x2="270" y2="95" marker-end="url(#ah-llins)" stroke-dasharray="5 4"/><line class="dg-line" x1="330" y1="95" x2="352" y2="95"/><path class="dg-line-b" d="M248,179 Q300,190 300,118" marker-end="url(#ah-llins-b)"/><path class="dg-line-a" d="M200,95 Q190,140 200,156" marker-end="url(#ah-llins-a)"/><text class="dg-t-muted" x="30" y="36" text-anchor="middle">head</text><rect class="dg-cell" x="12" y="76" width="46" height="38" rx="4"/><text x="35" y="95" text-anchor="middle">10</text><rect class="dg-cell" x="58" y="76" width="24" height="38" rx="4"/><circle class="dg-cell" cx="70" cy="95" r="3"/><rect class="dg-cell-a" x="142" y="76" width="46" height="38" rx="4"/><text class="dg-t-a" x="165" y="95" text-anchor="middle">20</text><rect class="dg-cell-a" x="188" y="76" width="24" height="38" rx="4"/><circle class="dg-cell" cx="200" cy="95" r="3"/><rect class="dg-cell" x="272" y="76" width="46" height="38" rx="4"/><text x="295" y="95" text-anchor="middle">30</text><rect class="dg-cell" x="318" y="76" width="24" height="38" rx="4"/><circle class="dg-cell" cx="330" cy="95" r="3"/><rect class="dg-cell" x="272" y="76" width="46" height="38" rx="4"/><text x="295" y="95" text-anchor="middle">30</text><rect class="dg-cell" x="318" y="76" width="24" height="38" rx="4"/><circle class="dg-cell" cx="330" cy="95" r="3"/><text class="dg-t-muted" x="356" y="95" style="font-size:13px">NULL</text><rect class="dg-cell-b" x="190" y="160" width="46" height="38" rx="4"/><text class="dg-t-b" x="213" y="179" text-anchor="middle">25</text><rect class="dg-cell-b" x="236" y="160" width="24" height="38" rx="4"/><circle class="dg-cell-b" cx="248" cy="179" r="3"/><text class="dg-t-b" x="318" y="176" style="font-size:13px">① new-&gt;next = prev-&gt;next</text><text class="dg-t-a" x="18" y="150" style="font-size:13px">② prev-&gt;next = new</text><text class="dg-t-a" x="165" y="60" text-anchor="middle" style="font-size:13px">prev</text></svg><ul class="dg-legend"><li><span class="dg-swatch a"></span>prev</li><li><span class="dg-swatch b"></span>new node</li></ul><figcaption>Insert 25 after 20. Step 1 links the new node to the rest. Only then does step 2 replace the old link.</figcaption></figure>

```c
struct Node {
    int data;
    struct Node *next;            // address of the next node
};

// Insert newNode after prev
newNode->next = prev->next;       // 1. hold on to the rest
prev->next = newNode;             // 2. then join it in
```

### Follow-up questions

**The basics**

1. **What are the types of linked list?** Singly (next only), doubly (next and previous), and circular (the last node points back to the first).
2. **When is a linked list better than an array?** When you insert and delete often, especially at the front, and you don't need to jump to a position.
3. **What is the cost of inserting at the head?** O(1). Point the new node to the old head, then move head to the new node.
4. **What is the extra cost of a linked list?** Each node also stores a pointer, and the nodes are scattered in memory, which makes reading slower in practice.

**Going deeper**

5. **How do you reverse a linked list?** Walk through it once with three pointers: previous, current and next. Turn each arrow backwards. It takes O(n) time and O(1) space.
6. **How do you detect a loop?** Use two pointers, one moving 1 step and one moving 2. If there is a loop, they meet. This is Floyd's algorithm.
7. **How do you find the middle in one pass?** Move one pointer by 1 and another by 2. When the fast one reaches the end, the slow one is in the middle.

**About teaching**

8. **How would you act it out?** Students stand around the room, each pointing at the next person. To insert someone, only two arms move.

**Common mistake:** saying insertion is always O(1). Changing the links is O(1), but finding the place may take O(n).

Full lesson: [Linked Lists](/data-structures/linked-lists/)

</details>

## 3. Stack

**In one sentence:** A stack is a list where you add and remove only at the top, so the last item in is the first item out.

<details class="demo-topic">
<summary>Class, whiteboard and questions<span class="sr-only">: Stack</span></summary>

### Your class

| Step | Say | Write or draw |
|---|---|---|
| 1. Hook | Think of a pile of plates. Which plate do you take first: the first one placed or the last? | A pile of plates. Pause for an answer. |
| 2. Define | The last one. We call this LIFO: last in, first out. | LIFO |
| 3. Operations | push puts an item on top. pop removes the top one. peek only looks at it. | push, pop, peek: all O(1) |
| 4. Show | Push 8, and it goes on top. Pop, and 8 comes out first. | The three pictures |
| 5. Use | Your browser's Back button is a stack. So is Undo. So are function calls in a program. | Back, Undo, function calls |
| 6. Check | I push 1, 2, 3 and then pop twice. What is left? | Take answers. Only 1. |

### Your whiteboard

<figure class="diagram"><svg style="--dg-min:460px" class="dg" viewBox="0 0 560 250" role="img" aria-labelledby="stack-t"><title id="stack-t">A stack holding 5 and 3: pushing 8 puts it on top, and popping removes 8 again.</title><defs><marker id="ah-stack" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-stack-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-stack-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line" x1="12" y1="202" x2="98" y2="202"/><line class="dg-line-b" x1="150" y1="120" x2="214" y2="120" marker-end="url(#ah-stack-b)"/><line class="dg-line" x1="214" y1="202" x2="300" y2="202"/><line class="dg-line-a" x1="352" y1="120" x2="416" y2="120" marker-end="url(#ah-stack-a)"/><line class="dg-line" x1="416" y1="202" x2="502" y2="202"/><rect class="dg-cell" x="20" y="160" width="70" height="38" rx="4"/><text x="55" y="179" text-anchor="middle">5</text><rect class="dg-cell" x="20" y="120" width="70" height="38" rx="4"/><text x="55" y="139" text-anchor="middle">3</text><text class="dg-t-muted" x="104" y="139" style="font-size:13px">← top</text><text class="dg-t-muted" x="55" y="224" text-anchor="middle">start</text><text class="dg-t-b" x="184" y="104" text-anchor="middle">push(8)</text><rect class="dg-cell" x="222" y="160" width="70" height="38" rx="4"/><text x="257" y="179" text-anchor="middle">5</text><rect class="dg-cell" x="222" y="120" width="70" height="38" rx="4"/><text x="257" y="139" text-anchor="middle">3</text><rect class="dg-cell-b" x="222" y="80" width="70" height="38" rx="4"/><text class="dg-t-b" x="257" y="99" text-anchor="middle">8</text><text class="dg-t-muted" x="306" y="99" style="font-size:13px">← top</text><text class="dg-t-muted" x="257" y="224" text-anchor="middle">after push</text><text class="dg-t-a" x="386" y="104" text-anchor="middle">pop() → 8</text><rect class="dg-cell" x="424" y="160" width="70" height="38" rx="4"/><text x="459" y="179" text-anchor="middle">5</text><rect class="dg-cell" x="424" y="120" width="70" height="38" rx="4"/><text x="459" y="139" text-anchor="middle">3</text><text class="dg-t-muted" x="508" y="139" style="font-size:13px">← top</text><text class="dg-t-muted" x="459" y="224" text-anchor="middle">after pop</text></svg><ul class="dg-legend"><li><span class="dg-swatch b"></span>just pushed</li></ul><figcaption>Both operations happen at the top, so the last item in is the first one out.</figcaption></figure>

```c
int stack[100];
int top = -1;                   // -1 means empty

void push(int x) {
    if (top == 99) return;      // full: overflow
    top++;
    stack[top] = x;
}

int pop(void) {
    if (top == -1) return -1;   // empty: underflow
    int x = stack[top];
    top--;
    return x;
}
```

### Follow-up questions

**The basics**

1. **What are overflow and underflow?** Overflow is pushing onto a full stack. Underflow is popping from an empty one.
2. **What is the time complexity of push and pop?** O(1), because only the top changes.
3. **How can you implement a stack?** With an array and a `top` index, or with a linked list where the head is the top.
4. **How is a stack different from a queue?** A stack is last in, first out. A queue is first in, first out.

**Going deeper**

5. **How do you check balanced brackets?** Push every opening bracket. For a closing one, pop and check that they match. At the end the stack must be empty.
6. **How do function calls use a stack?** Each call pushes its local variables and return address. When it returns, they are popped.
7. **Can you build a queue from two stacks?** Yes. Push into the first. To remove, move everything to the second when it is empty, which reverses the order. Each item moves at most once, so the average cost is O(1).

**About teaching**

8. **What would you bring to class?** A few books. Stack them on the table and ask a student to take the bottom one. The rule becomes obvious.

**Common mistake:** reading the top before checking whether the stack is empty.

Full lesson: [Stacks](/data-structures/stacks/)

</details>

## 4. Infix to postfix

**In one sentence:** Postfix writes the operator after its operands, so a computer can evaluate an expression in one pass without brackets.

<details class="demo-topic">
<summary>Class, whiteboard and questions<span class="sr-only">: Infix to postfix</span></summary>

### Your class

| Step | Say | Write or draw |
|---|---|---|
| 1. Hook | What is 2 + 3 × 4? How did you know to multiply first? | 2 + 3 × 4. Pause for an answer. |
| 2. Define | We write operators in the middle: infix. A computer prefers them after the numbers: postfix. | infix A + B, postfix A B + |
| 3. Rule | Operands go straight to the output. Operators wait on a stack until no stronger one is coming. | The rules |
| 4. Trace | A goes out. Plus waits. B goes out. Times is stronger, so it waits on top. C goes out. Now pop: times, then plus. | The table, row by row |
| 5. Explain | So times comes out before plus. The order is now built in, and no brackets are needed. | `A B C * +` |
| 6. Check | What is the postfix of (A + B) * C? | Take answers. `A B + C *` |

### Your whiteboard

```text
A + B * C

read     stack      output
A                   A
+        +          A
B        +          A B
*        + *        A B            * is stronger than +
C        + *        A B C
end                 A B C * +      pop everything

RULES
operand      → output
(            → push
)            → pop until (
operator     → pop stronger or equal ones, then push
end          → pop everything
```

### Follow-up questions

**The basics**

1. **Why do computers use postfix?** It needs no brackets and no priority rules. It is evaluated in one pass from left to right.
2. **How do you evaluate a postfix expression?** Push numbers. For an operator, pop two values, calculate, and push the result. At the end one value is left.
3. **Evaluate `2 3 4 * +`.** 3 × 4 = 12, then 2 + 12 = 14.
4. **What is prefix notation?** The operator comes first: `+ A B`. It is also called Polish notation.

**Going deeper**

5. **For subtraction, which popped value is on the right?** The first one popped is the right operand. So `8 3 -` is 8 − 3 = 5.
6. **How do you treat the power operator ^?** It is right associative. So when you meet another `^`, do not pop the equal one on the stack.
7. **What is the time complexity?** O(n). Every symbol is pushed and popped at most once.

**About teaching**

8. **Where do students get lost?** In the middle of the stack. Keep three columns (read, stack, output) and write a new row for every symbol.

**Common mistake:** popping only the strictly stronger operators. For left-associative ones you must also pop equal ones, or A − B + C comes out wrong.

Full lesson: [Stacks](/data-structures/stacks/)

</details>

## 5. Queue and circular queue

**In one sentence:** A queue is a list where you add at the back and remove from the front, so the first item in is the first item out.

<details class="demo-topic">
<summary>Class, whiteboard and questions<span class="sr-only">: Queue and circular queue</span></summary>

### Your class

| Step | Say | Write or draw |
|---|---|---|
| 1. Hook | At a ticket counter, who is served first? | A line of people. Pause for an answer. |
| 2. Define | The first person who came. That is FIFO: first in, first out. | FIFO: enqueue at the rear, dequeue at the front |
| 3. Problem | In an array, when people leave from the front, those places stay empty. The rear reaches the end, and the queue looks full. | Cross out the first boxes |
| 4. Fix | So we bend the array into a circle. After the last index comes index 0 again. | `rear = (rear + 1) % size` |
| 5. Trace | The size is 5 and rear is 4. Then 4 plus 1 is 5, and 5 mod 5 is 0. We are back at the start. | (4 + 1) % 5 = 0 |
| 6. Check | Where do you see queues in a computer? | Take answers. Printer jobs, CPU scheduling, and breadth-first search. |

### Your whiteboard

<figure class="diagram"><svg style="--dg-min:460px" class="dg" viewBox="0 0 470 214" role="img" aria-labelledby="cq-t"><title id="cq-t">A circular queue of size 5 holding 30, 40 and 50 in slots 3, 4 and 0, with front at 3 and rear at 1.</title><defs><marker id="ah-cq" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-cq-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-cq-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line-a" x1="284" y1="44" x2="284" y2="66" marker-end="url(#ah-cq-a)"/><line class="dg-line-b" x1="156" y1="44" x2="156" y2="66" marker-end="url(#ah-cq-b)"/><path class="dg-line" d="M348.0,142 Q348.0,196 220.0,196 Q92.0,196 92.0,144" marker-end="url(#ah-cq)"/><rect class="dg-cell-a" x="60" y="70" width="64" height="44" rx="4"/><text class="dg-t-a" x="92" y="92" text-anchor="middle">50</text><text class="dg-t-muted" x="92" y="128" text-anchor="middle">0</text><rect class="dg-cell-dim" x="124" y="70" width="64" height="44" rx="4"/><text class="dg-t-muted" x="156" y="128" text-anchor="middle">1</text><rect class="dg-cell-dim" x="188" y="70" width="64" height="44" rx="4"/><text class="dg-t-muted" x="220" y="128" text-anchor="middle">2</text><rect class="dg-cell-a" x="252" y="70" width="64" height="44" rx="4"/><text class="dg-t-a" x="284" y="92" text-anchor="middle">30</text><text class="dg-t-muted" x="284" y="128" text-anchor="middle">3</text><rect class="dg-cell-a" x="316" y="70" width="64" height="44" rx="4"/><text class="dg-t-a" x="348" y="92" text-anchor="middle">40</text><text class="dg-t-muted" x="348" y="128" text-anchor="middle">4</text><text class="dg-t-a" x="284" y="34" text-anchor="middle">front = 3</text><text class="dg-t-b" x="156" y="34" text-anchor="middle">rear = 1</text><text class="dg-t-muted" x="220" y="182" text-anchor="middle">index 4 wraps round to 0</text></svg><ul class="dg-legend"><li><span class="dg-swatch a"></span>in the queue</li><li><span class="dg-swatch dim"></span>free</li></ul><figcaption>30, 40 and 50 sit in slots 3, 4 and 0. After index 4, the next index is 0.</figcaption></figure>

```c
#define SIZE 5
int q[SIZE];
int front = 0, rear = 0;            // equal means empty

int isFull(void)  { return (rear + 1) % SIZE == front; }
int isEmpty(void) { return front == rear; }

void enqueue(int x) {
    if (isFull()) return;
    q[rear] = x;
    rear = (rear + 1) % SIZE;       // 4 goes back to 0
}

int dequeue(void) {
    if (isEmpty()) return -1;
    int x = q[front];
    front = (front + 1) % SIZE;
    return x;
}
```

### Follow-up questions

**The basics**

1. **Why do we need a circular queue?** In a simple array queue, freed places at the front are never used again. The circle reuses them.
2. **How do you know if the circular queue is full or empty?** Empty: `front == rear`. Full: `(rear + 1) % SIZE == front`. One place is kept unused so the two cases look different.
3. **What is the cost of enqueue and dequeue?** O(1) each.
4. **What is a deque?** A double-ended queue, where you can add and remove at both ends.

**Going deeper**

5. **What is a priority queue?** The most important item leaves first, not the oldest. It is usually built with a heap, and insert and remove take O(log n).
6. **How can you use all the places?** Keep a separate `count` of items. Then full means `count == SIZE`, and no place is wasted.
7. **Why does BFS use a queue?** It must finish all near vertices before the far ones. A queue keeps them in the order they were found.

**About teaching**

8. **How would you show the circle?** Draw the same array twice, as a line and as a ring. Then move "rear" from 4 to 0 on both.

**Common mistake:** forgetting the `% SIZE`. The index runs past the end of the array.

Full lesson: [Queues](/data-structures/queues/)

</details>

## 6. Hash table

**In one sentence:** A hash table turns a key into an index, so it can find an item almost immediately.

<details class="demo-topic">
<summary>Class, whiteboard and questions<span class="sr-only">: Hash table</span></summary>

### Your class

| Step | Say | Write or draw |
|---|---|---|
| 1. Hook | A library has 10,000 books. How can you find one without checking every shelf? | Title. Pause for an answer. |
| 2. Define | If the book's number tells you its shelf, you go straight there. A hash function does that. | key → h(key) → index |
| 3. Show | The rule here is key mod 7. 50 mod 7 is 1, so 50 goes to slot 1. | h(k) = k mod 7 |
| 4. Problem | 85 mod 7 is also 1. Two keys want the same slot. This is called a collision. | 50 and 85 → slot 1 |
| 5. Fix | One solution is chaining: keep a small list in each slot. | slot 1: 50 → 85 → 92 |
| 6. Check | If all keys go to one slot, how fast is the search? | Take answers. O(n). It is only a list again. |

### Your whiteboard

<figure class="diagram"><svg style="--dg-min:440px" class="dg" viewBox="0 0 440 300" role="img" aria-labelledby="chain-t"><title id="chain-t">Separate chaining with h(k) = k mod 7: slot 1 holds 50, 85, 92; slot 3 holds 73, 101; slots 0 and 6 hold 700 and 76.</title><defs><marker id="ah-chain" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-chain-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-chain-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line" x1="60" y1="29" x2="94" y2="29" marker-end="url(#ah-chain)"/><line class="dg-line" x1="60" y1="69" x2="94" y2="69" marker-end="url(#ah-chain)"/><line class="dg-line" x1="152" y1="69" x2="186" y2="69" marker-end="url(#ah-chain)"/><line class="dg-line" x1="244" y1="69" x2="278" y2="69" marker-end="url(#ah-chain)"/><line class="dg-line" x1="60" y1="149" x2="94" y2="149" marker-end="url(#ah-chain)"/><line class="dg-line" x1="152" y1="149" x2="186" y2="149" marker-end="url(#ah-chain)"/><line class="dg-line" x1="60" y1="269" x2="94" y2="269" marker-end="url(#ah-chain)"/><rect class="dg-cell-c" x="20" y="12" width="40" height="34" rx="3"/><text class="dg-t-c" x="40" y="29" text-anchor="middle">0</text><rect class="dg-cell" x="96" y="12" width="56" height="34" rx="4"/><text x="124" y="29" text-anchor="middle">700</text><rect class="dg-cell-c" x="20" y="52" width="40" height="34" rx="3"/><text class="dg-t-c" x="40" y="69" text-anchor="middle">1</text><rect class="dg-cell" x="96" y="52" width="56" height="34" rx="4"/><text x="124" y="69" text-anchor="middle">50</text><rect class="dg-cell" x="188" y="52" width="56" height="34" rx="4"/><text x="216" y="69" text-anchor="middle">85</text><rect class="dg-cell" x="280" y="52" width="56" height="34" rx="4"/><text x="308" y="69" text-anchor="middle">92</text><rect class="dg-cell-dim" x="20" y="92" width="40" height="34" rx="3"/><text x="40" y="109" text-anchor="middle">2</text><rect class="dg-cell-c" x="20" y="132" width="40" height="34" rx="3"/><text class="dg-t-c" x="40" y="149" text-anchor="middle">3</text><rect class="dg-cell" x="96" y="132" width="56" height="34" rx="4"/><text x="124" y="149" text-anchor="middle">73</text><rect class="dg-cell" x="188" y="132" width="56" height="34" rx="4"/><text x="216" y="149" text-anchor="middle">101</text><rect class="dg-cell-dim" x="20" y="172" width="40" height="34" rx="3"/><text x="40" y="189" text-anchor="middle">4</text><rect class="dg-cell-dim" x="20" y="212" width="40" height="34" rx="3"/><text x="40" y="229" text-anchor="middle">5</text><rect class="dg-cell-c" x="20" y="252" width="40" height="34" rx="3"/><text class="dg-t-c" x="40" y="269" text-anchor="middle">6</text><rect class="dg-cell" x="96" y="252" width="56" height="34" rx="4"/><text x="124" y="269" text-anchor="middle">76</text></svg><ul class="dg-legend"><li><span class="dg-swatch c"></span>slot with keys</li><li><span class="dg-swatch dim"></span>empty slot</li></ul><figcaption>Keys 50, 700, 76, 85, 92, 73 and 101 with h(k) = k mod 7. Keys that collide share a small list.</figcaption></figure>

```text
h(k) = k mod 7

50 mod 7 = 1     85 mod 7 = 1  ← collision

            average     worst
search       O(1)        O(n)
insert       O(1)        O(n)
delete       O(1)        O(n)

load factor = items / slots      here 7 / 7 = 1
```

### Follow-up questions

**The basics**

1. **What is a collision?** Two different keys get the same index. It cannot always be avoided, because there are more possible keys than slots.
2. **How do you handle collisions?** Chaining keeps a list in each slot. Open addressing looks for another free slot, using linear probing, quadratic probing or double hashing.
3. **What makes a good hash function?** It is fast, it always gives the same result for the same key, and it spreads keys evenly.
4. **What is the load factor?** The number of items divided by the number of slots. When it gets high, the table becomes slow and should be made larger.

**Going deeper**

5. **What is rehashing?** Building a larger table, often about double the size, and inserting every key again, because the index depends on the table size.
6. **Why is a prime table size often chosen?** With k mod m, a prime m avoids patterns. For example, if m is 10, all keys ending in 0 go to the same slot.
7. **When is a balanced tree better than a hash table?** When you need sorted order, ranges such as 10 to 50, or the smallest key. A hash table keeps no order.

**About teaching**

8. **How would you demonstrate a collision?** Use student IDs mod 10 and ask students to call out their slot. Two of them will soon collide.

**Common mistake:** saying search is always O(1). That is the average. The worst case is O(n).

Full lesson: [Hashing](/data-structures/hashing/)

</details>

## 7. Tree traversal

**In one sentence:** Traversal means visiting every node of a tree once, and the name of each order tells you when the root is visited.

<details class="demo-topic">
<summary>Class, whiteboard and questions<span class="sr-only">: Tree traversal</span></summary>

### Your class

| Step | Say | Write or draw |
|---|---|---|
| 1. Hook | To read a book you start at page 1. Where do you start in a tree? | The tree. Pause for an answer. |
| 2. Define | There is more than one way. The names tell you when the root is visited: before, between or after its children. | PRE = root first, IN = root in the middle, POST = root last |
| 3. Preorder | Root, left, right. So A, then the whole left side B D E, then C F. | A B D E C F |
| 4. Inorder | Left, root, right. Go left as far as possible. D, B, E, then A, then C, F. | D B E A C F |
| 5. Postorder | Left, right, root. Children before parents. The root is last. | D E B F C A |
| 6. Check | In which order is the root always the first one? | Take answers. Preorder. |

### Your whiteboard

<figure class="diagram"><svg style="--dg-min:380px;max-width:min(100%,426px)" class="dg" viewBox="0 0 380 200" role="img" aria-labelledby="demo-tree-t"><title id="demo-tree-t">Tree with root A, children B and C; B has D and E; C has right child F.</title><defs><marker id="ah-demo-tree" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-demo-tree-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-demo-tree-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line" x1="173.9" y1="41.9" x2="114.1" y2="86.1"/><line class="dg-line" x1="86.8" y1="114.6" x2="63.2" y2="149.4"/><line class="dg-line" x1="109.2" y1="114.6" x2="132.8" y2="149.4"/><line class="dg-line" x1="206.1" y1="41.9" x2="265.9" y2="86.1"/><line class="dg-line" x1="293.2" y1="114.6" x2="316.8" y2="149.4"/><circle class="dg-cell" cx="52" cy="166" r="20"/><text x="52" y="166" text-anchor="middle">D</text><circle class="dg-cell" cx="144" cy="166" r="20"/><text x="144" y="166" text-anchor="middle">E</text><circle class="dg-cell" cx="98" cy="98" r="20"/><text x="98" y="98" text-anchor="middle">B</text><circle class="dg-cell" cx="328" cy="166" r="20"/><text x="328" y="166" text-anchor="middle">F</text><circle class="dg-cell" cx="282" cy="98" r="20"/><text x="282" y="98" text-anchor="middle">C</text><circle class="dg-cell-b" cx="190" cy="30" r="20"/><text class="dg-t-b" x="190" y="30" text-anchor="middle">A</text></svg><figcaption>The tree used for all four orders. F is the right child of C.</figcaption></figure>

```c
void inorder(struct Node *t) {
    if (t == NULL) return;      // empty: nothing to visit

    inorder(t->left);           // left side
    printf("%c ", t->data);     // root in the middle
    inorder(t->right);          // right side
}
```

```text
PREorder     root, left, right     A B D E C F
INorder      left, root, right     D B E A C F
POSTorder    left, right, root     D E B F C A
Level order  row by row            A B C D E F
```

### Follow-up questions

**The basics**

1. **What does inorder give in a binary search tree?** The keys in sorted order, because smaller keys are on the left and larger ones on the right.
2. **What is the time complexity?** O(n), because every node is visited once.
3. **Which structure is used for level order?** A queue. It is breadth-first search on a tree.
4. **Where is postorder useful?** When children must be handled before the parent, for example when deleting a tree or evaluating an expression tree.

**Going deeper**

5. **How much space does a recursive traversal use?** O(h), where h is the height. That is O(log n) for a balanced tree and O(n) for a tree that is one long chain.
6. **Can you rebuild a tree from two traversals?** Yes, from inorder with preorder or postorder, if all values are different. Preorder and postorder alone are not enough in general.
7. **How do you do inorder without recursion?** Use your own stack. Push while going left, then pop, visit, and go to the right child.

**About teaching**

8. **What trick do you give beginners?** Draw a line around the tree, starting at the left. Preorder is when you pass a node's left side, inorder its bottom, and postorder its right side.

**Common mistake:** in inorder, writing only the left child and not the whole left subtree before the root.

Full lesson: [Trees and BST](/data-structures/trees-and-bst/)

</details>

## 8. Binary search tree

**In one sentence:** A binary search tree keeps smaller keys on the left and larger keys on the right, so each comparison skips one side.

<details class="demo-topic">
<summary>Class, whiteboard and questions<span class="sr-only">: Binary search tree</span></summary>

### Your class

| Step | Say | Write or draw |
|---|---|---|
| 1. Hook | I am thinking of a number. You guess 50, and I say "higher". Which numbers can you forget? | Title. Pause for an answer. |
| 2. Define | Everything up to 50. A BST works this way: smaller goes left, larger goes right, at every node. | left < node < right |
| 3. Build | Insert 50, 30, 70, 20, 40. Each new key walks down from the root and becomes a leaf. | The tree, one node at a time |
| 4. Insert | Now 60. It is bigger than 50, so go right. It is smaller than 70, so go left. It sits there. | The path to 60 |
| 5. Cost | Each step goes down one level. So the cost is the height of the tree. | O(h): good O(log n), bad O(n) |
| 6. Check | What if I insert 10, 20, 30, 40 in order? | Take answers. It becomes a straight line, and search is O(n). |

### Your whiteboard

<figure class="diagram"><svg style="--dg-min:440px" class="dg" viewBox="0 0 440 220" role="img" aria-labelledby="bstins-t"><title id="bstins-t">The BST built from 50, 30, 70, 20, 40, 60, 80; inserting 60 went right at 50 and left at 70.</title><defs><marker id="ah-bstins" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-bstins-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-bstins-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line" x1="204.9" y1="39.9" x2="125.1" y2="92.1"/><line class="dg-line" x1="99.1" y1="116.3" x2="65.9" y2="159.7"/><line class="dg-line" x1="120.9" y1="116.3" x2="154.1" y2="159.7"/><line class="dg-line-a" x1="235.1" y1="39.9" x2="314.9" y2="92.1"/><line class="dg-line-a" x1="319.1" y1="116.3" x2="285.9" y2="159.7"/><line class="dg-line" x1="340.9" y1="116.3" x2="374.1" y2="159.7"/><circle class="dg-cell" cx="55" cy="174" r="18"/><text x="55" y="174" text-anchor="middle">20</text><circle class="dg-cell" cx="165" cy="174" r="18"/><text x="165" y="174" text-anchor="middle">40</text><circle class="dg-cell" cx="110" cy="102" r="18"/><text x="110" y="102" text-anchor="middle">30</text><circle class="dg-cell-b" cx="275" cy="174" r="18"/><text class="dg-t-b" x="275" y="174" text-anchor="middle">60</text><circle class="dg-cell" cx="385" cy="174" r="18"/><text x="385" y="174" text-anchor="middle">80</text><circle class="dg-cell-a" cx="330" cy="102" r="18"/><text class="dg-t-a" x="330" y="102" text-anchor="middle">70</text><circle class="dg-cell-a" cx="220" cy="30" r="18"/><text class="dg-t-a" x="220" y="30" text-anchor="middle">50</text><text class="dg-t-a" x="330" y="16" style="font-size:13px">60 &gt; 50: go right</text><text class="dg-t-a" x="352" y="120" style="font-size:13px">60 &lt; 70: go left</text></svg><ul class="dg-legend"><li><span class="dg-swatch a"></span>search path</li><li><span class="dg-swatch b"></span>new leaf</li></ul><figcaption>Inserting 60: larger than 50, so go right. Smaller than 70, so go left.</figcaption></figure>

```c
struct Node *search(struct Node *t, int key) {
    while (t != NULL && t->data != key) {
        if (key < t->data)
            t = t->left;        // smaller: go left
        else
            t = t->right;       // larger: go right
    }
    return t;                   // NULL if not found
}
```

### Follow-up questions

**The basics**

1. **What is the difference between a binary tree and a BST?** A binary tree only limits each node to two children. A BST also keeps the keys in order.
2. **How do you find the smallest key?** Go left until there is no left child.
3. **What is the time complexity of search?** O(h). That is O(log n) when the tree is balanced and O(n) in the worst case.
4. **How do you print the keys in order?** Use inorder traversal.

**Going deeper**

5. **How do you delete a node?** Three cases. Leaf: remove it. One child: replace it with the child. Two children: copy the smallest key of the right subtree into it, then delete that node.
6. **How do you check that a tree is a BST?** Give every node an allowed range, or check that inorder is increasing. Comparing each node only with its children is not enough.
7. **How do we avoid the worst case?** With a self-balancing tree, such as an AVL tree or a red–black tree.

**About teaching**

8. **How would you involve the class?** Students call out numbers, and each one walks the new key down the tree by saying "left" or "right".

**Common mistake:** checking only the direct children. Every key in the left **subtree** must be smaller, not only the left child.

Full lesson: [Trees and BST](/data-structures/trees-and-bst/)

</details>

## 9. AVL tree and rotation

**In one sentence:** An AVL tree is a binary search tree that repairs itself with rotations, so its height always stays small.

<details class="demo-topic">
<summary>Class, whiteboard and questions<span class="sr-only">: AVL tree and rotation</span></summary>

### Your class

| Step | Say | Write or draw |
|---|---|---|
| 1. Hook | Insert 10, 20, 30 into a BST. What does it look like? | The chain 10, 20, 30. Pause for an answer. |
| 2. Problem | It is a straight line. With a thousand keys in order, search takes a thousand steps. | O(n) |
| 3. Define | An AVL tree checks each node: the heights of its two sides may differ by at most 1. | balance = left height − right height: −1, 0, 1 |
| 4. Show | At 10, the left height is 0 and the right is 2. So the balance is −2. Not allowed. | −2 beside 10 |
| 5. Fix | Rotate left. 20 goes up, and 10 comes down to its left. The order is still correct. | The tree after the rotation |
| 6. Check | Is 10 still to the left of 20, and 30 to the right? | Take answers. Yes, so it is still a BST. |

### Your whiteboard

<figure class="diagram"><svg style="--dg-min:440px" class="dg" viewBox="0 0 440 200" role="img" aria-labelledby="avlrr-t"><title id="avlrr-t">Inserting 10, 20, 30 makes a right-leaning chain; a left rotation at 10 makes 20 the root.</title><defs><marker id="ah-avlrr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-avlrr-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-avlrr-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line" x1="71.5" y1="43.8" x2="98.5" y2="76.2"/><line class="dg-line" x1="116.9" y1="106.6" x2="128.1" y2="133.4"/><line class="dg-line" x1="317.7" y1="73.1" x2="282.3" y2="110.9"/><line class="dg-line" x1="342.3" y1="73.1" x2="377.7" y2="110.9"/><line class="dg-line" x1="190" y1="90" x2="250" y2="90" marker-end="url(#ah-avlrr)"/><circle class="dg-cell" cx="135" cy="150" r="18"/><text x="135" y="150" text-anchor="middle">30</text><circle class="dg-cell-a" cx="110" cy="90" r="18"/><text class="dg-t-a" x="110" y="90" text-anchor="middle">20</text><circle class="dg-cell-b" cx="60" cy="30" r="18"/><text class="dg-t-b" x="60" y="30" text-anchor="middle">10</text><circle class="dg-cell-b" cx="270" cy="124" r="18"/><text class="dg-t-b" x="270" y="124" text-anchor="middle">10</text><circle class="dg-cell" cx="390" cy="124" r="18"/><text x="390" y="124" text-anchor="middle">30</text><circle class="dg-cell-a" cx="330" cy="60" r="18"/><text class="dg-t-a" x="330" y="60" text-anchor="middle">20</text><text class="dg-t-muted" x="220" y="76" text-anchor="middle" style="font-size:13px">rotate left at 10</text><text class="dg-t-b" x="60" y="6" text-anchor="middle" style="font-size:13px">balance −2</text></svg><ul class="dg-legend"><li><span class="dg-swatch b"></span>unbalanced node</li></ul><figcaption>10 has balance −2, so rotate left at 10. Now 20 is the root, and the height is smaller.</figcaption></figure>

```text
new key went       fix
left,  left        rotate right
right, right       rotate left
left,  right       rotate left at the child, then right
right, left        rotate right at the child, then left
```

### Follow-up questions

**The basics**

1. **What is the balance factor?** The height of the left subtree minus the height of the right subtree. In an AVL tree it is −1, 0 or 1.
2. **What is the time complexity of an AVL tree?** Search, insert and delete are all O(log n), even in the worst case.
3. **How much does one rotation cost?** O(1), because only a few pointers change.
4. **Does a rotation break the BST order?** No. The inorder sequence stays the same before and after.

**Going deeper**

5. **How many rotations can one insertion need?** At most one single or one double rotation. A deletion may need up to O(log n).
6. **What is the difference between AVL and red–black trees?** AVL is more strictly balanced, so search is slightly faster. Red–black trees usually need fewer rotations when the data changes often.
7. **How tall can an AVL tree be?** About 1.44 × log₂ n at most.

**About teaching**

8. **How would you show a rotation?** Hold a string with three knots. Lift it by the middle knot, and the two ends fall to each side.

**Common mistake:** rotating at the wrong node. Go up from the new key and repair the **first** unbalanced node.

Full lesson: [Balanced Trees](/data-structures/balanced-trees/)

</details>

## 10. Heap

**In one sentence:** A max-heap is a complete binary tree where every parent is at least as large as its children, so the largest item is always at the top.

<details class="demo-topic">
<summary>Class, whiteboard and questions<span class="sr-only">: Heap</span></summary>

### Your class

| Step | Say | Write or draw |
|---|---|---|
| 1. Hook | In a hospital emergency room, is the first person to arrive always treated first? | Title. Pause for an answer. |
| 2. Define | No, the most serious case is. A heap always gives you the most important item first. | max-heap: parent ≥ children |
| 3. Show | 90 is at the top. It is bigger than 70 and 80. But 70 and 80 have no order between them. | The tree |
| 4. Store | We need no pointers. Write the tree level by level into an array. | children of i: 2i + 1 and 2i + 2 |
| 5. Insert | To add 85, put it in the next free place. While it is bigger than its parent, swap. | 85 swaps with 80, stops below 90 |
| 6. Check | Where is the smallest item? | Take answers. Somewhere among the leaves. A max-heap does not tell you exactly where. |

### Your whiteboard

<figure class="diagram"><svg style="--dg-min:460px" class="dg" viewBox="0 0 560 226" role="img" aria-labelledby="heaparr-t"><title id="heaparr-t">The max-heap 90, 70, 80, 20, 60, 50 drawn as a tree and stored as an array; each node at index i has children at 2i+1 and 2i+2.</title><defs><marker id="ah-heaparr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-heaparr-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-heaparr-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line" x1="117.3" y1="42.7" x2="76.7" y2="83.3"/><line class="dg-line" x1="56" y1="112.1" x2="39" y2="145.9"/><line class="dg-line" x1="72" y1="112.1" x2="89" y2="145.9"/><line class="dg-line" x1="142.7" y1="42.7" x2="183.3" y2="83.3"/><line class="dg-line" x1="188" y1="112.1" x2="171" y2="145.9"/><path class="dg-line-a" d="M350.0,142 Q390.0,172 430.0,144" marker-end="url(#ah-heaparr-a)"/><path class="dg-line-a" d="M350.0,142 Q410.0,192 470.0,144" marker-end="url(#ah-heaparr-a)"/><circle class="dg-cell" cx="31" cy="162" r="18"/><text x="31" y="162" text-anchor="middle">20</text><circle class="dg-cell" cx="97" cy="162" r="18"/><text x="97" y="162" text-anchor="middle">60</text><circle class="dg-cell" cx="64" cy="96" r="18"/><text x="64" y="96" text-anchor="middle">70</text><circle class="dg-cell" cx="163" cy="162" r="18"/><text x="163" y="162" text-anchor="middle">50</text><circle class="dg-cell" cx="196" cy="96" r="18"/><text x="196" y="96" text-anchor="middle">80</text><circle class="dg-cell-a" cx="130" cy="30" r="18"/><text class="dg-t-a" x="130" y="30" text-anchor="middle">90</text><text class="dg-t-muted" x="154" y="12" text-anchor="middle" style="font-size:12px">0</text><text class="dg-t-muted" x="88" y="78" text-anchor="middle" style="font-size:12px">1</text><text class="dg-t-muted" x="220" y="78" text-anchor="middle" style="font-size:12px">2</text><text class="dg-t-muted" x="55" y="144" text-anchor="middle" style="font-size:12px">3</text><text class="dg-t-muted" x="121" y="144" text-anchor="middle" style="font-size:12px">4</text><text class="dg-t-muted" x="187" y="144" text-anchor="middle" style="font-size:12px">5</text><rect class="dg-cell-a" x="290" y="80" width="40" height="38" rx="4"/><text class="dg-t-a" x="310" y="99" text-anchor="middle">90</text><text class="dg-t-muted" x="310" y="132" text-anchor="middle">0</text><rect class="dg-cell" x="330" y="80" width="40" height="38" rx="4"/><text x="350" y="99" text-anchor="middle">70</text><text class="dg-t-muted" x="350" y="132" text-anchor="middle">1</text><rect class="dg-cell" x="370" y="80" width="40" height="38" rx="4"/><text x="390" y="99" text-anchor="middle">80</text><text class="dg-t-muted" x="390" y="132" text-anchor="middle">2</text><rect class="dg-cell" x="410" y="80" width="40" height="38" rx="4"/><text x="430" y="99" text-anchor="middle">20</text><text class="dg-t-muted" x="430" y="132" text-anchor="middle">3</text><rect class="dg-cell" x="450" y="80" width="40" height="38" rx="4"/><text x="470" y="99" text-anchor="middle">60</text><text class="dg-t-muted" x="470" y="132" text-anchor="middle">4</text><rect class="dg-cell" x="490" y="80" width="40" height="38" rx="4"/><text x="510" y="99" text-anchor="middle">50</text><text class="dg-t-muted" x="510" y="132" text-anchor="middle">5</text><text class="dg-t-muted" x="290" y="60">as an array</text><text class="dg-t-a" x="434" y="206" text-anchor="middle" style="font-size:13px">children of index 1: 3 and 4</text></svg><ul class="dg-legend"><li><span class="dg-swatch a"></span>root, the maximum</li></ul><figcaption>The same heap as a tree and as an array. Read the tree level by level to get the array.</figcaption></figure>

```text
children of i:   2i + 1  and  2i + 2
parent of i:     (i − 1) / 2      drop the fraction

INSERT       put at the end, swap up while larger      O(log n)
REMOVE MAX   last item to the top, swap down           O(log n)
LOOK AT MAX  first item                                O(1)
```

### Follow-up questions

**The basics**

1. **What is the difference between a heap and a BST?** A heap orders only parent and child, so it finds the largest quickly. A BST orders left and right, so it can search for any key.
2. **What is a complete binary tree?** Every level is full except perhaps the last, and the last level is filled from the left.
3. **What is a heap used for?** Priority queues, heapsort, Dijkstra's algorithm, and finding the k largest items.
4. **How do you remove the largest item?** Take the root, move the last item to the top, and swap it down with its larger child until it fits.

**Going deeper**

5. **How long does it take to build a heap from n items?** O(n) when you sift down from the last parent to the root. Most nodes are near the bottom and move very little.
6. **What is heapsort's complexity?** O(n log n) in every case, with O(1) extra space. It is not stable.
7. **How do you find the k largest of n items?** Keep a min-heap of size k. This takes O(n log k).

**About teaching**

8. **How would you teach "sift up"?** Use a company story: a strong new employee starts at the bottom and keeps swapping places with a weaker boss.

**Common mistake:** thinking a heap is fully sorted. Only the path from a parent to a child has an order.

Full lesson: [Heaps](/data-structures/heaps/)

</details>

## 11. Representing a graph

**In one sentence:** A graph is a set of points joined by lines, and a computer stores it as a table (matrix) or as lists of neighbours.

<details class="demo-topic">
<summary>Class, whiteboard and questions<span class="sr-only">: Representing a graph</span></summary>

### Your class

| Step | Say | Write or draw |
|---|---|---|
| 1. Hook | On Facebook, people are connected to people. How can a program store who knows whom? | Four dots with lines. Pause for an answer. |
| 2. Define | A graph has vertices, the points, and edges, the lines. | V = vertices, E = edges |
| 3. Matrix | First way: a table. Write 1 if two vertices are connected, and 0 if not. | The matrix |
| 4. List | Second way: for each vertex, list only its neighbours. | The lists |
| 5. Compare | For a million people, the table has a million times a million cells, almost all 0. The list stores only real friendships. | Matrix V², List V + E |
| 6. Check | I ask, "Are 0 and 3 connected?" Which one answers faster? | Take answers. The matrix: look at one cell. |

### Your whiteboard

<figure class="diagram"><svg style="--dg-min:460px" class="dg" viewBox="0 0 640 210" role="img" aria-labelledby="grep-t"><title id="grep-t">The undirected graph with edges 0–1, 0–2, 1–2 and 2–3, with its adjacency matrix and adjacency list.</title><defs><marker id="ah-grep" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-grep-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-grep-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line" x1="40" y1="68" x2="40" y2="132"/><line class="dg-line" x1="56.1" y1="58" x2="123.9" y2="92"/><line class="dg-line" x1="56.1" y1="142" x2="123.9" y2="108"/><line class="dg-line" x1="158" y1="100" x2="202" y2="100"/><line class="dg-line" x1="488" y1="54" x2="506" y2="54" marker-end="url(#ah-grep)"/><line class="dg-line" x1="536" y1="54" x2="554" y2="54" marker-end="url(#ah-grep)"/><line class="dg-line" x1="488" y1="88" x2="506" y2="88" marker-end="url(#ah-grep)"/><line class="dg-line" x1="536" y1="88" x2="554" y2="88" marker-end="url(#ah-grep)"/><line class="dg-line" x1="488" y1="122" x2="506" y2="122" marker-end="url(#ah-grep)"/><line class="dg-line" x1="536" y1="122" x2="554" y2="122" marker-end="url(#ah-grep)"/><line class="dg-line" x1="584" y1="122" x2="602" y2="122" marker-end="url(#ah-grep)"/><line class="dg-line" x1="488" y1="156" x2="506" y2="156" marker-end="url(#ah-grep)"/><circle class="dg-cell" cx="40" cy="50" r="18"/><text x="40" y="50" text-anchor="middle">0</text><circle class="dg-cell" cx="40" cy="150" r="18"/><text x="40" y="150" text-anchor="middle">1</text><circle class="dg-cell-a" cx="140" cy="100" r="18"/><text class="dg-t-a" x="140" y="100" text-anchor="middle">2</text><circle class="dg-cell" cx="220" cy="100" r="18"/><text x="220" y="100" text-anchor="middle">3</text><text class="dg-t-muted" x="130" y="190" text-anchor="middle">graph</text><text class="dg-t-muted" x="306" y="28" text-anchor="middle">0</text><text class="dg-t-muted" x="338" y="28" text-anchor="middle">1</text><text class="dg-t-muted" x="370" y="28" text-anchor="middle">2</text><text class="dg-t-muted" x="402" y="28" text-anchor="middle">3</text><text class="dg-t-muted" x="278" y="56" text-anchor="middle">0</text><rect class="dg-cell-dim" x="290" y="40" width="32" height="32" rx="2"/><text x="306" y="56" text-anchor="middle" style="font-size:14px">0</text><rect class="dg-cell" x="322" y="40" width="32" height="32" rx="2"/><text x="338" y="56" text-anchor="middle" style="font-size:14px">1</text><rect class="dg-cell" x="354" y="40" width="32" height="32" rx="2"/><text x="370" y="56" text-anchor="middle" style="font-size:14px">1</text><rect class="dg-cell-dim" x="386" y="40" width="32" height="32" rx="2"/><text x="402" y="56" text-anchor="middle" style="font-size:14px">0</text><text class="dg-t-muted" x="278" y="88" text-anchor="middle">1</text><rect class="dg-cell" x="290" y="72" width="32" height="32" rx="2"/><text x="306" y="88" text-anchor="middle" style="font-size:14px">1</text><rect class="dg-cell-dim" x="322" y="72" width="32" height="32" rx="2"/><text x="338" y="88" text-anchor="middle" style="font-size:14px">0</text><rect class="dg-cell" x="354" y="72" width="32" height="32" rx="2"/><text x="370" y="88" text-anchor="middle" style="font-size:14px">1</text><rect class="dg-cell-dim" x="386" y="72" width="32" height="32" rx="2"/><text x="402" y="88" text-anchor="middle" style="font-size:14px">0</text><text class="dg-t-muted" x="278" y="120" text-anchor="middle">2</text><rect class="dg-cell-a" x="290" y="104" width="32" height="32" rx="2"/><text class="dg-t-a" x="306" y="120" text-anchor="middle" style="font-size:14px">1</text><rect class="dg-cell-a" x="322" y="104" width="32" height="32" rx="2"/><text class="dg-t-a" x="338" y="120" text-anchor="middle" style="font-size:14px">1</text><rect class="dg-cell-dim" x="354" y="104" width="32" height="32" rx="2"/><text x="370" y="120" text-anchor="middle" style="font-size:14px">0</text><rect class="dg-cell-a" x="386" y="104" width="32" height="32" rx="2"/><text class="dg-t-a" x="402" y="120" text-anchor="middle" style="font-size:14px">1</text><text class="dg-t-muted" x="278" y="152" text-anchor="middle">3</text><rect class="dg-cell-dim" x="290" y="136" width="32" height="32" rx="2"/><text x="306" y="152" text-anchor="middle" style="font-size:14px">0</text><rect class="dg-cell-dim" x="322" y="136" width="32" height="32" rx="2"/><text x="338" y="152" text-anchor="middle" style="font-size:14px">0</text><rect class="dg-cell" x="354" y="136" width="32" height="32" rx="2"/><text x="370" y="152" text-anchor="middle" style="font-size:14px">1</text><rect class="dg-cell-dim" x="386" y="136" width="32" height="32" rx="2"/><text x="402" y="152" text-anchor="middle" style="font-size:14px">0</text><text class="dg-t-muted" x="354" y="190" text-anchor="middle">adjacency matrix</text><rect class="dg-cell-c" x="460" y="40" width="28" height="28" rx="3"/><text class="dg-t-c" x="474" y="54" text-anchor="middle" style="font-size:14px">0</text><rect class="dg-cell" x="508" y="40" width="28" height="28" rx="3"/><text x="522" y="54" text-anchor="middle" style="font-size:14px">1</text><rect class="dg-cell" x="556" y="40" width="28" height="28" rx="3"/><text x="570" y="54" text-anchor="middle" style="font-size:14px">2</text><rect class="dg-cell-c" x="460" y="74" width="28" height="28" rx="3"/><text class="dg-t-c" x="474" y="88" text-anchor="middle" style="font-size:14px">1</text><rect class="dg-cell" x="508" y="74" width="28" height="28" rx="3"/><text x="522" y="88" text-anchor="middle" style="font-size:14px">0</text><rect class="dg-cell" x="556" y="74" width="28" height="28" rx="3"/><text x="570" y="88" text-anchor="middle" style="font-size:14px">2</text><rect class="dg-cell-a" x="460" y="108" width="28" height="28" rx="3"/><text class="dg-t-a" x="474" y="122" text-anchor="middle" style="font-size:14px">2</text><rect class="dg-cell" x="508" y="108" width="28" height="28" rx="3"/><text x="522" y="122" text-anchor="middle" style="font-size:14px">0</text><rect class="dg-cell" x="556" y="108" width="28" height="28" rx="3"/><text x="570" y="122" text-anchor="middle" style="font-size:14px">1</text><rect class="dg-cell" x="604" y="108" width="28" height="28" rx="3"/><text x="618" y="122" text-anchor="middle" style="font-size:14px">3</text><rect class="dg-cell-c" x="460" y="142" width="28" height="28" rx="3"/><text class="dg-t-c" x="474" y="156" text-anchor="middle" style="font-size:14px">3</text><rect class="dg-cell" x="508" y="142" width="28" height="28" rx="3"/><text x="522" y="156" text-anchor="middle" style="font-size:14px">2</text><text class="dg-t-muted" x="530" y="190" text-anchor="middle">adjacency list</text></svg><ul class="dg-legend"><li><span class="dg-swatch a"></span>vertex 2 and its edges</li></ul><figcaption>The same graph as a picture, a matrix and a list.</figcaption></figure>

```text
                    MATRIX        LIST
space               O(V²)         O(V + E)
is (u, v) an edge?  O(1)          O(degree of u)
all neighbours      O(V)          O(degree of u)
good for            many edges    few edges
```

### Follow-up questions

**The basics**

1. **What is the difference between a directed and an undirected graph?** In a directed graph an edge has one direction, like following on Instagram. In an undirected graph it works both ways, like a Facebook friendship.
2. **Why is the matrix of an undirected graph symmetric?** If 0 is connected to 1, then 1 is connected to 0. So both cells are 1.
3. **What is a weighted graph?** Each edge has a number, such as a distance or a cost.
4. **What is the difference between a tree and a graph?** A tree is a connected graph with no cycle. It has exactly n − 1 edges.

**Going deeper**

5. **What is the cost of BFS with each form?** O(V + E) with lists and O(V²) with a matrix, because the matrix must scan a whole row for each vertex.
6. **What are sparse and dense graphs?** A sparse graph has few edges compared with V². A dense graph has close to V². Most real networks are sparse.
7. **How do you store weights?** In the matrix, put the weight in the cell. In the list, store pairs of neighbour and weight.

**About teaching**

8. **How would you make this concrete?** Draw the friendships of four students in the class, then fill in the matrix together.

**Common mistake:** storing an undirected edge only once in the list. It must appear under both vertices.

Full lesson: [Graphs](/data-structures/graphs/)

</details>
