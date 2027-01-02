---
title: "Algorithms: demo class prep"
description: "Demo classes and follow-up questions for Algorithms."
sidebar:
  label: "Algorithms"
  order: 5
tableOfContents:
  maxHeadingLevel: 2
---

12 topics you could be asked to teach, with the basics first. Open a topic to see a short class, what to put on the whiteboard, and follow-up questions with answers.

To practise, read the steps once, close the page, and teach the topic aloud. [How to run the session](/demo-class/)

## 1. Big-O notation

**In one sentence:** Big-O describes how the work of an algorithm grows when the input gets larger.

<details class="demo-topic">
<summary>Class, whiteboard and questions<span class="sr-only">: Big-O notation</span></summary>

### Your class

| Step | Say | Write or draw |
|---|---|---|
| 1. Hook | My program takes 1 second and yours takes 2. Is mine better? | Title. Pause for an answer. |
| 2. Define | We can't say. My computer may be faster. So we count steps, and ask how they grow with n. | steps as n grows |
| 3. Show | One loop over n items: n steps. A loop inside a loop: n times n steps. | O(n) and O(n²) |
| 4. Compare | For a thousand items: log n is 10, n is a thousand, n² is a million. | The table |
| 5. Simplify | We keep only the biggest part. 3n² + 5n + 2 becomes n², because for large n the rest hardly matters. | 3n² + 5n + 2 → O(n²) |
| 6. Check | A loop where i doubles each time: what is the Big-O? | Take answers. O(log n). |

### Your whiteboard

```c
for (int i = 0; i < n; i++)            // O(n)
    sum++;

for (int i = 0; i < n; i++)            // O(n²)
    for (int j = 0; j < n; j++)
        sum++;

for (int i = 1; i < n; i = i * 2)      // O(log n)
    sum++;
```

```text
n          log n     n log n          n²
10         3         33               100
1,000      10        10,000           1,000,000
1,000,000  20        20,000,000       1,000,000,000,000
                                      (values rounded)
```

### Follow-up questions

**The basics**

1. **What is the difference between Big-O, Omega and Theta?** O is an upper bound, Ω is a lower bound, and Θ is both, so it is a tight bound.
2. **Why do we ignore constants?** They depend on the machine and the language. For large n, the growth rate matters much more.
3. **What does O(1) mean?** The time does not depend on the input size, such as reading `a[5]`.
4. **What is space complexity?** How much extra memory an algorithm needs as the input grows.

**Going deeper**

5. **Is Big-O the same as the worst case?** No. Big-O is a way to bound a function. You can use it for the best, average or worst case.
6. **Can an O(n²) algorithm be faster than an O(n log n) one?** Yes, for small n, if its constants are smaller. This is why many library sorts use insertion sort for small pieces.
7. **Put these in order: n!, n², 2ⁿ, log n, n log n, n.** log n, n, n log n, n², 2ⁿ, n!.

**About teaching**

8. **How would you make growth visible?** Ask how many handshakes there are for 5 people, then for 10. Twice the people give much more than twice the handshakes.

**Common mistake:** adding nested loops instead of multiplying them. One after another: add. One inside another: multiply.

Full lesson: [Complexity Analysis](/data-structures/complexity-analysis/)

</details>

## 2. Binary search

**In one sentence:** Binary search finds a value in a sorted list by checking the middle and throwing away half of what is left each time.

<details class="demo-topic">
<summary>Class, whiteboard and questions<span class="sr-only">: Binary search</span></summary>

### Your class

| Step | Say | Write or draw |
|---|---|---|
| 1. Hook | How would you find a name in a phone book? Would you start from page one? | Title. Pause for an answer. |
| 2. Define | You open the middle and decide: left or right. That works only because the names are in order. | "Must be SORTED" (underline it) |
| 3. Show | Let's find 40. The middle is 19. 40 is bigger, so everything up to 19 is gone. | The array, then cross out the left half |
| 4. Trace | The middle is now 31, still too small. Next is 40. Found in three checks. | Update low, high and mid |
| 5. Code | Here are those same steps as code. | The code |
| 6. Explain | Each check halves the list, so a million items need at most 20 checks. Linear search may need a million. | n → n/2 → n/4 → … → 1, O(log n) |
| 7. Check | Would this work on 7, 2, 9, 4? | Take answers. No, it is not sorted. |

### Your whiteboard

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,560px)" class="dg" viewBox="0 0 500 265" role="img" aria-labelledby="demo-bs-t"><title id="demo-bs-t">Binary search for 40: mid 19, then 31, then 40.</title><defs><marker id="ah-demo-bs" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-demo-bs-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-demo-bs-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><text class="dg-t-strong" x="250" y="14" text-anchor="middle" style="font-size:14px">19 &lt; 40: drop the left half</text><rect class="dg-cell" x="38" y="26" width="53" height="40" rx="4"/><text x="64.5" y="46" text-anchor="middle">3</text><rect class="dg-cell" x="91" y="26" width="53" height="40" rx="4"/><text x="117.5" y="46" text-anchor="middle">8</text><rect class="dg-cell" x="144" y="26" width="53" height="40" rx="4"/><text x="170.5" y="46" text-anchor="middle">12</text><rect class="dg-cell-b" x="197" y="26" width="53" height="40" rx="4"/><text class="dg-t-b" x="223.5" y="46" text-anchor="middle">19</text><rect class="dg-cell" x="250" y="26" width="53" height="40" rx="4"/><text x="276.5" y="46" text-anchor="middle">25</text><rect class="dg-cell" x="303" y="26" width="53" height="40" rx="4"/><text x="329.5" y="46" text-anchor="middle">31</text><rect class="dg-cell" x="356" y="26" width="53" height="40" rx="4"/><text x="382.5" y="46" text-anchor="middle">40</text><rect class="dg-cell" x="409" y="26" width="53" height="40" rx="4"/><text x="435.5" y="46" text-anchor="middle">47</text><text class="dg-t-strong" x="250" y="96" text-anchor="middle" style="font-size:14px">31 &lt; 40: drop the left part</text><rect class="dg-cell-dim" x="38" y="108" width="53" height="40" rx="4"/><text x="64.5" y="128" text-anchor="middle">3</text><rect class="dg-cell-dim" x="91" y="108" width="53" height="40" rx="4"/><text x="117.5" y="128" text-anchor="middle">8</text><rect class="dg-cell-dim" x="144" y="108" width="53" height="40" rx="4"/><text x="170.5" y="128" text-anchor="middle">12</text><rect class="dg-cell-dim" x="197" y="108" width="53" height="40" rx="4"/><text x="223.5" y="128" text-anchor="middle">19</text><rect class="dg-cell" x="250" y="108" width="53" height="40" rx="4"/><text x="276.5" y="128" text-anchor="middle">25</text><rect class="dg-cell-b" x="303" y="108" width="53" height="40" rx="4"/><text class="dg-t-b" x="329.5" y="128" text-anchor="middle">31</text><rect class="dg-cell" x="356" y="108" width="53" height="40" rx="4"/><text x="382.5" y="128" text-anchor="middle">40</text><rect class="dg-cell" x="409" y="108" width="53" height="40" rx="4"/><text x="435.5" y="128" text-anchor="middle">47</text><text class="dg-t-c" x="250" y="178" text-anchor="middle" style="font-size:14px">found 40</text><rect class="dg-cell-dim" x="38" y="190" width="53" height="40" rx="4"/><text x="64.5" y="210" text-anchor="middle">3</text><text class="dg-t-muted" x="64.5" y="244" text-anchor="middle">0</text><rect class="dg-cell-dim" x="91" y="190" width="53" height="40" rx="4"/><text x="117.5" y="210" text-anchor="middle">8</text><text class="dg-t-muted" x="117.5" y="244" text-anchor="middle">1</text><rect class="dg-cell-dim" x="144" y="190" width="53" height="40" rx="4"/><text x="170.5" y="210" text-anchor="middle">12</text><text class="dg-t-muted" x="170.5" y="244" text-anchor="middle">2</text><rect class="dg-cell-dim" x="197" y="190" width="53" height="40" rx="4"/><text x="223.5" y="210" text-anchor="middle">19</text><text class="dg-t-muted" x="223.5" y="244" text-anchor="middle">3</text><rect class="dg-cell-dim" x="250" y="190" width="53" height="40" rx="4"/><text x="276.5" y="210" text-anchor="middle">25</text><text class="dg-t-muted" x="276.5" y="244" text-anchor="middle">4</text><rect class="dg-cell-dim" x="303" y="190" width="53" height="40" rx="4"/><text x="329.5" y="210" text-anchor="middle">31</text><text class="dg-t-muted" x="329.5" y="244" text-anchor="middle">5</text><rect class="dg-cell-c" x="356" y="190" width="53" height="40" rx="4"/><text class="dg-t-c" x="382.5" y="210" text-anchor="middle">40</text><text class="dg-t-muted" x="382.5" y="244" text-anchor="middle">6</text><rect class="dg-cell" x="409" y="190" width="53" height="40" rx="4"/><text x="435.5" y="210" text-anchor="middle">47</text><text class="dg-t-muted" x="435.5" y="244" text-anchor="middle">7</text></svg><figcaption>Amber is the middle, and dashed boxes are already thrown away.</figcaption></figure>

```c
int binarySearch(int a[], int n, int key) {
    int low = 0, high = n - 1;

    while (low <= high) {
        int mid = low + (high - low) / 2;

        if (a[mid] == key)
            return mid;              // found
        if (a[mid] < key)
            low = mid + 1;           // drop the left half
        else
            high = mid - 1;          // drop the right half
    }
    return -1;                       // not found
}
```

```text
low  high  mid  value
 0    7     3    19    too small → low = 4
 4    7     5    31    too small → low = 6
 6    7     6    40    found
```

### Follow-up questions

**The basics**

1. **Why is it O(log n)?** After k checks, about n/2ᵏ items remain. That reaches 1 when k = log₂ n.
2. **What if the array is not sorted?** You may throw away the half that holds the answer. Use linear search, or sort first in O(n log n) if you will search many times.
3. **What are the best case and the space used?** The best case is O(1), when the first middle is the answer. Space is O(1) with a loop and O(log n) with recursion.
4. **Why `low <= high` and not `low < high`?** With `<`, the loop stops before checking the last remaining item.

**Going deeper**

5. **Why not write `(low + high) / 2`?** The sum can overflow an `int` in a very large array.
6. **Can you use it on a linked list?** Not usefully, because reaching the middle already takes O(n).
7. **How do you find the first of several duplicates?** On a match, save the index and keep searching left with `high = mid - 1`.
8. **Is splitting into three parts faster?** No. There are fewer rounds, but two comparisons in each, so more comparisons overall.

**About teaching**

9. **What if a student still doesn't understand?** Play "guess my number from 1 to 100". They will usually start halving on their own.

**Common mistake:** writing `low = mid` instead of `low = mid + 1`, which can loop forever.

Full lesson: [Searching and Selection](/algorithms/searching/)

</details>

## 3. Bubble sort

**In one sentence:** Bubble sort compares neighbours and swaps them if they are in the wrong order, until the list is sorted.

<details class="demo-topic">
<summary>Class, whiteboard and questions<span class="sr-only">: Bubble sort</span></summary>

### Your class

| Step | Say | Write or draw |
|---|---|---|
| 1. Hook | Five students stand in a line. You may compare only two neighbours at a time. How do you sort them by height? | 5 1 4 2. Pause for an answer. |
| 2. Define | Compare each pair of neighbours. If the left one is bigger, swap them. | compare neighbours, swap if left > right |
| 3. Trace | 5 and 1: swap. 5 and 4: swap. 5 and 2: swap. Now 5 is at the end. | The first pass |
| 4. Explain | After one pass the largest is in its final place, like a bubble rising to the top. So the next pass can be shorter. | Box around 5 |
| 5. Cost | For n items we need up to n passes, with up to n comparisons each. | O(n²) |
| 6. Check | After two passes, how many items are surely in place? | Take answers. Two, at the end. |

### Your whiteboard

```text
pass 1    5  1  4  2     5 > 1  swap
          1  5  4  2     5 > 4  swap
          1  4  5  2     5 > 2  swap
          1  4  2 [5]    5 is in place

pass 2    1  4  2 [5]    1 < 4  ok,  4 > 2  swap
          1  2 [4  5]

pass 3    1  2 [4  5]    no swap → stop
```

```c
for (int pass = 0; pass < n - 1; pass++) {
    int swapped = 0;

    for (int i = 0; i < n - 1 - pass; i++) {
        if (a[i] > a[i + 1]) {
            int temp = a[i];           // swap neighbours
            a[i] = a[i + 1];
            a[i + 1] = temp;
            swapped = 1;
        }
    }
    if (!swapped) break;               // already sorted
}
```

### Follow-up questions

**The basics**

1. **What is the time complexity?** O(n²) in the average and worst case. The best case is O(n) with the `swapped` check, when the list is already sorted.
2. **How much extra space does it need?** O(1). It sorts inside the same array.
3. **Is bubble sort stable?** Yes. Equal items are never swapped, so they keep their order.
4. **How many comparisons are made in the worst case?** n(n − 1)/2. For 4 items, that is 6.

**Going deeper**

5. **How is selection sort different?** It finds the smallest remaining item and puts it in place with one swap. It makes fewer swaps but always does O(n²) comparisons.
6. **Why is insertion sort usually preferred?** It is also O(n²), but it does less work in practice and is very quick on nearly sorted data.
7. **Is bubble sort used in real programs?** Almost never for large data. It is taught because the idea is easy to see.

**About teaching**

8. **How would you demonstrate it?** Call five students to the front and sort them by height, comparing only neighbours. The class says "swap" or "stay".

**Common mistake:** letting the inner loop run to `n` instead of `n - 1`. It compares the last item with one outside the array.

Full lesson: [Sorting](/algorithms/sorting/)

</details>

## 4. Insertion sort

**In one sentence:** Insertion sort takes one item at a time and places it in the right position among the items already sorted.

<details class="demo-topic">
<summary>Class, whiteboard and questions<span class="sr-only">: Insertion sort</span></summary>

### Your class

| Step | Say | Write or draw |
|---|---|---|
| 1. Hook | How do you arrange playing cards in your hand when you pick them up one by one? | Title. Pause for an answer. |
| 2. Define | You take a new card and slide it into the right place. That is insertion sort. | sorted part, new key |
| 3. Show | 2, 5, 9 are already sorted. The new card is 4. | 2 5 9 and 4 |
| 4. Trace | 9 is bigger than 4, so it moves right. 5 is bigger, so it moves right. 2 is smaller, so stop. Put 4 there. | The shifting arrows |
| 5. Cost | If the list is in reverse order, each new card moves past all the others. So it is O(n²). | worst O(n²), best O(n) |
| 6. Check | What if the list is already sorted? | Take answers. Each card stays where it is, so it takes only O(n). |

### Your whiteboard

<figure class="diagram"><svg style="--dg-min:440px" class="dg" viewBox="0 0 482 254" role="img" aria-labelledby="ins-t"><title id="ins-t">One pass of insertion sort: the key 4 moves left past 9 and 5 into the sorted part.</title><defs><marker id="ah-ins" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-ins-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><text class="dg-t-muted" x="10" y="70.0">Before</text><text class="dg-t-muted" x="10" y="198.0">After</text><rect class="dg-cell-c" x="96" y="48" width="56" height="44" rx="5"/><text class="dg-t-c" x="124.0" y="70.0" text-anchor="middle">2</text><rect class="dg-cell-c" x="160" y="48" width="56" height="44" rx="5"/><text class="dg-t-c" x="188.0" y="70.0" text-anchor="middle">5</text><rect class="dg-cell-c" x="224" y="48" width="56" height="44" rx="5"/><text class="dg-t-c" x="252.0" y="70.0" text-anchor="middle">9</text><rect class="dg-cell-b" x="288" y="48" width="56" height="44" rx="5"/><text class="dg-t-b" x="316.0" y="70.0" text-anchor="middle">4</text><rect class="dg-cell-dim" x="352" y="48" width="56" height="44" rx="5"/><text x="380.0" y="70.0" text-anchor="middle">7</text><rect class="dg-cell-dim" x="416" y="48" width="56" height="44" rx="5"/><text x="444.0" y="70.0" text-anchor="middle">1</text><rect class="dg-cell-c" x="96" y="176" width="56" height="44" rx="5"/><text class="dg-t-c" x="124.0" y="198.0" text-anchor="middle">2</text><rect class="dg-cell-b" x="160" y="176" width="56" height="44" rx="5"/><text class="dg-t-b" x="188.0" y="198.0" text-anchor="middle">4</text><rect class="dg-cell-c" x="224" y="176" width="56" height="44" rx="5"/><text class="dg-t-c" x="252.0" y="198.0" text-anchor="middle">5</text><rect class="dg-cell-c" x="288" y="176" width="56" height="44" rx="5"/><text class="dg-t-c" x="316.0" y="198.0" text-anchor="middle">9</text><rect class="dg-cell-dim" x="352" y="176" width="56" height="44" rx="5"/><text x="380.0" y="198.0" text-anchor="middle">7</text><rect class="dg-cell-dim" x="416" y="176" width="56" height="44" rx="5"/><text x="444.0" y="198.0" text-anchor="middle">1</text><path class="dg-line" marker-end="url(#ah-ins)" d="M252.0,44 Q284.0,14 312.0,42"/><path class="dg-line" marker-end="url(#ah-ins)" d="M188.0,44 Q220.0,14 248.0,42"/><text class="dg-t-muted" x="252.0" y="10" text-anchor="middle">shift larger items right</text><path class="dg-line-b" marker-end="url(#ah-ins-b)" d="M316.0,96 Q252.0,144 192.0,98"/><text class="dg-t-b" x="252.0" y="138" text-anchor="middle" style="font-size:13px">drop the key in</text><text class="dg-t-muted" x="220.0" y="238" text-anchor="middle">sorted part grows by one</text><text class="dg-t-muted" x="412.0" y="238" text-anchor="middle">not yet seen</text></svg><ul class="dg-legend"><li><span class="dg-swatch c"></span>sorted part</li><li><span class="dg-swatch b"></span>key being inserted</li><li><span class="dg-swatch dim"></span>not yet seen</li></ul><figcaption>The key is 4. Larger items shift right, then 4 drops into the gap.</figcaption></figure>

```c
for (int i = 1; i < n; i++) {
    int key = a[i];                  // the new card
    int j = i - 1;

    while (j >= 0 && a[j] > key) {
        a[j + 1] = a[j];             // shift right
        j--;
    }
    a[j + 1] = key;                  // drop it in
}
```

### Follow-up questions

**The basics**

1. **What is the time complexity?** Best O(n), when already sorted. Average and worst O(n²).
2. **Is it stable, and does it need extra space?** It is stable, and it needs only O(1) extra space.
3. **When is insertion sort a good choice?** For small lists, and for lists that are almost sorted.
4. **Why does the loop start at 1?** A single item is already sorted, so the first new card is at index 1.

**Going deeper**

5. **What is an inversion, and why does it matter here?** A pair in the wrong order. Insertion sort makes exactly one shift for each inversion, so few inversions mean a quick sort.
6. **Can binary search make it faster?** It reduces comparisons, but the items must still be shifted, so the worst case stays O(n²).
7. **Where is it used in practice?** Inside library sorts such as Timsort, which uses it for small pieces.

**About teaching**

8. **What is the best way to show it?** Use real cards, or numbers on paper. Hold the key in your hand while the others move.

**Common mistake:** using `a[j] >= key`. It still sorts, but equal items change their order, so it is no longer stable.

Full lesson: [Sorting](/algorithms/sorting/)

</details>

## 5. Merge sort

**In one sentence:** Merge sort splits the list in half, sorts each half, and then joins the two sorted halves.

<details class="demo-topic">
<summary>Class, whiteboard and questions<span class="sr-only">: Merge sort</span></summary>

### Your class

| Step | Say | Write or draw |
|---|---|---|
| 1. Hook | I give you two piles of exam papers, each already in order. How do you make one ordered pile quickly? | Two piles. Pause for an answer. |
| 2. Define | Look at the top of each pile, take the smaller, and repeat. Merge sort is built on that idea. | Divide, Sort, Merge |
| 3. Split | Split the list in half, again and again, until each piece has one item. One item is always sorted. | The top half of the picture |
| 4. Merge | Now join them back in order. 3 and 27: take 3. Then 43 and 27: take 27. | The bottom half |
| 5. Cost | There are about log n levels, and each level handles all n items. | n × log n |
| 6. Check | If the list is already sorted, is it faster? | Take answers. Not in this basic form. It still splits and merges everything. |

### Your whiteboard

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,515px)" class="dg" viewBox="0 0 460 300" role="img" aria-labelledby="demo-ms-t"><title id="demo-ms-t">Merge sort on 38, 27, 43, 3: split to single items, then merge in order.</title><defs><marker id="ah-demo-ms" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-demo-ms-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-demo-ms-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line" x1="230" y1="44" x2="134" y2="70" marker-end="url(#ah-demo-ms)"/><line class="dg-line" x1="230" y1="44" x2="326" y2="70" marker-end="url(#ah-demo-ms)"/><line class="dg-line" x1="134" y1="108" x2="83" y2="130" marker-end="url(#ah-demo-ms)"/><line class="dg-line" x1="134" y1="108" x2="185" y2="130" marker-end="url(#ah-demo-ms)"/><line class="dg-line" x1="326" y1="108" x2="275" y2="130" marker-end="url(#ah-demo-ms)"/><line class="dg-line" x1="326" y1="108" x2="377" y2="130" marker-end="url(#ah-demo-ms)"/><line class="dg-line" x1="83" y1="168" x2="134" y2="194" marker-end="url(#ah-demo-ms)"/><line class="dg-line" x1="185" y1="168" x2="134" y2="194" marker-end="url(#ah-demo-ms)"/><line class="dg-line" x1="275" y1="168" x2="326" y2="194" marker-end="url(#ah-demo-ms)"/><line class="dg-line" x1="377" y1="168" x2="326" y2="194" marker-end="url(#ah-demo-ms)"/><line class="dg-line" x1="134" y1="232" x2="230" y2="254" marker-end="url(#ah-demo-ms)"/><line class="dg-line" x1="326" y1="232" x2="230" y2="254" marker-end="url(#ah-demo-ms)"/><rect class="dg-cell-a" x="138" y="8" width="46" height="36" rx="4"/><text class="dg-t-a" x="161" y="26" text-anchor="middle">38</text><rect class="dg-cell-a" x="184" y="8" width="46" height="36" rx="4"/><text class="dg-t-a" x="207" y="26" text-anchor="middle">27</text><rect class="dg-cell-a" x="230" y="8" width="46" height="36" rx="4"/><text class="dg-t-a" x="253" y="26" text-anchor="middle">43</text><rect class="dg-cell-a" x="276" y="8" width="46" height="36" rx="4"/><text class="dg-t-a" x="299" y="26" text-anchor="middle">3</text><rect class="dg-cell-a" x="88" y="72" width="46" height="36" rx="4"/><text class="dg-t-a" x="111" y="90" text-anchor="middle">38</text><rect class="dg-cell-a" x="134" y="72" width="46" height="36" rx="4"/><text class="dg-t-a" x="157" y="90" text-anchor="middle">27</text><rect class="dg-cell-a" x="280" y="72" width="46" height="36" rx="4"/><text class="dg-t-a" x="303" y="90" text-anchor="middle">43</text><rect class="dg-cell-a" x="326" y="72" width="46" height="36" rx="4"/><text class="dg-t-a" x="349" y="90" text-anchor="middle">3</text><rect class="dg-cell" x="60" y="132" width="46" height="36" rx="4"/><text x="83" y="150" text-anchor="middle">38</text><rect class="dg-cell" x="162" y="132" width="46" height="36" rx="4"/><text x="185" y="150" text-anchor="middle">27</text><rect class="dg-cell" x="252" y="132" width="46" height="36" rx="4"/><text x="275" y="150" text-anchor="middle">43</text><rect class="dg-cell" x="354" y="132" width="46" height="36" rx="4"/><text x="377" y="150" text-anchor="middle">3</text><rect class="dg-cell-c" x="88" y="196" width="46" height="36" rx="4"/><text class="dg-t-c" x="111" y="214" text-anchor="middle">27</text><rect class="dg-cell-c" x="134" y="196" width="46" height="36" rx="4"/><text class="dg-t-c" x="157" y="214" text-anchor="middle">38</text><rect class="dg-cell-c" x="280" y="196" width="46" height="36" rx="4"/><text class="dg-t-c" x="303" y="214" text-anchor="middle">3</text><rect class="dg-cell-c" x="326" y="196" width="46" height="36" rx="4"/><text class="dg-t-c" x="349" y="214" text-anchor="middle">43</text><rect class="dg-cell-c" x="138" y="256" width="46" height="36" rx="4"/><text class="dg-t-c" x="161" y="274" text-anchor="middle">3</text><rect class="dg-cell-c" x="184" y="256" width="46" height="36" rx="4"/><text class="dg-t-c" x="207" y="274" text-anchor="middle">27</text><rect class="dg-cell-c" x="230" y="256" width="46" height="36" rx="4"/><text class="dg-t-c" x="253" y="274" text-anchor="middle">38</text><rect class="dg-cell-c" x="276" y="256" width="46" height="36" rx="4"/><text class="dg-t-c" x="299" y="274" text-anchor="middle">43</text><text class="dg-t-a" x="8" y="90">split</text><text class="dg-t-c" x="8" y="214">merge</text></svg><figcaption>Blue: split until each piece has one item. Teal: join the pieces back in order.</figcaption></figure>

```c
void mergeSort(int a[], int low, int high) {
    if (low >= high) return;            // one item: sorted

    int mid = low + (high - low) / 2;
    mergeSort(a, low, mid);             // left half
    mergeSort(a, mid + 1, high);        // right half
    merge(a, low, mid, high);           // join in order
}
```

```text
T(n) = 2 T(n/2) + n      two halves + the merge
     = O(n log n)        in every case
```

### Follow-up questions

**The basics**

1. **What is the time complexity?** O(n log n) in the best, average and worst case.
2. **How much extra space does it need?** O(n) for arrays, because merging needs a second array.
3. **Is merge sort stable?** Yes, if you take from the left half when two items are equal.
4. **What is divide and conquer?** Split a problem into smaller ones of the same kind, solve them, and combine the answers.

**Going deeper**

5. **Merge sort or quicksort: which is better?** Merge sort guarantees O(n log n) and is stable. Quicksort needs less extra memory and is usually faster in practice, but its worst case is O(n²).
6. **Why is merge sort good for linked lists?** It doesn't need to jump to an index, and lists can be merged by changing links, without a second array.
7. **How do you sort data larger than the memory?** Use external merge sort. Sort parts that fit in memory, save them, then merge the sorted files.

**About teaching**

8. **Which part needs the most care?** The merge. Students understand splitting quickly, so spend the time merging two small lists slowly.

**Common mistake:** forgetting to copy what remains in one half after the other half is finished.

Full lesson: [Sorting](/algorithms/sorting/)

</details>

## 6. Quicksort

**In one sentence:** Quicksort picks one item as the pivot, puts smaller items before it and larger ones after it, then repeats on each side.

<details class="demo-topic">
<summary>Class, whiteboard and questions<span class="sr-only">: Quicksort</span></summary>

### Your class

| Step | Say | Write or draw |
|---|---|---|
| 1. Hook | I want to sort the class by height. I choose Rina. Shorter people go left, taller go right. Is Rina in the right place now? | Title. Pause for an answer. |
| 2. Define | Yes, for ever. That person is the pivot. Each round puts one item in its final place. | pivot |
| 3. Show | Here the pivot is 4. Smaller: 2, 1, 3. Larger: 8, 7, 5, 6. | The array before and after |
| 4. Repeat | Now do the same on the left side and on the right side. | Two smaller problems |
| 5. Cost | If the pivot is near the middle, we halve each time: n log n. If it is always the smallest, we remove only one item: n². | average O(n log n), worst O(n²) |
| 6. Check | When is the last item a bad pivot? | Take answers. When the list is already sorted. |

### Your whiteboard

```text
2  8  7  1  3  5  6  4        pivot = 4 (last item)

2  1  3 | 4 | 7  5  6  8      4 is in its final place
smaller       larger

then sort  2 1 3  and  7 5 6 8  the same way
```

```c
int partition(int a[], int low, int high) {
    int pivot = a[high];
    int i = low - 1;                 // end of the small part

    for (int j = low; j < high; j++) {
        if (a[j] <= pivot) {
            i++;
            swap(&a[i], &a[j]);      // move it to the small part
        }
    }
    swap(&a[i + 1], &a[high]);       // pivot to its place
    return i + 1;
}
```

### Follow-up questions

**The basics**

1. **What is the time complexity?** O(n log n) on average and O(n²) in the worst case.
2. **When does the worst case happen?** When the pivot is always the smallest or largest item, for example the last item of a sorted list.
3. **How do you avoid the worst case?** Choose a random pivot, or the median of the first, middle and last items. This makes it very unlikely.
4. **Is quicksort stable?** No. The long-distance swaps can change the order of equal items.

**Going deeper**

5. **How much space does it use?** No second array, but the recursion needs O(log n) stack space on average and O(n) in the worst case.
6. **Why is it often faster than merge sort?** It works inside the array and reads memory in order, so it uses the processor's cache well.
7. **How can the same idea find the k-th smallest item?** Partition, then continue only on the side that contains position k. This is quickselect, and it takes O(n) on average.

**About teaching**

8. **How would you make partition clear?** Use one colour for the small side and another for the large side, and move only the boundary.

**Common mistake:** including the pivot in the recursive calls. It is already in place, and the recursion may never end.

Full lesson: [Sorting](/algorithms/sorting/)

</details>

## 7. Breadth-first search (BFS)

**In one sentence:** BFS visits a graph level by level: first all neighbours, then their neighbours, using a queue.

<details class="demo-topic">
<summary>Class, whiteboard and questions<span class="sr-only">: Breadth-first search (BFS)</span></summary>

### Your class

| Step | Say | Write or draw |
|---|---|---|
| 1. Hook | You drop a stone in water. How do the waves spread? | Circles. Pause for an answer. |
| 2. Define | In rings, from near to far. BFS does the same in a graph. | level 0, level 1, level 2 |
| 3. Tool | It uses a queue. The first one found is the first one explored. | Queue: FIFO |
| 4. Trace | Start at A. Add B and C. Take B, add D. Take C, add E. Then D, then E. | The trace table |
| 5. Explain | Mark each vertex when you add it, so that nobody is added twice. | visited ✓ |
| 6. Check | How many edges is the shortest way from A to E? | Take answers. 2: A, C, E. BFS finds the fewest edges. |

### Your whiteboard

<figure class="diagram"><svg style="--dg-min:420px;max-width:min(100%,470px)" class="dg" viewBox="0 0 420 220" role="img" aria-labelledby="demo-bfs-t"><title id="demo-bfs-t">BFS from A visits A, B, C, D, E in order.</title><defs><marker id="ah-demo-bfs" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-demo-bfs-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-demo-bfs-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line-a" x1="194" y1="47" x2="126" y2="98"/><line class="dg-line-a" x1="226" y1="47" x2="294" y2="98"/><line class="dg-line-a" x1="110" y1="130" x2="110" y2="165"/><line class="dg-line-a" x1="310" y1="130" x2="310" y2="165"/><circle class="dg-cell-b" cx="210" cy="35" r="20"/><text class="dg-t-b" x="210" y="35" text-anchor="middle">A</text><circle class="dg-cell" cx="110" cy="110" r="20"/><text x="110" y="110" text-anchor="middle">B</text><circle class="dg-cell" cx="310" cy="110" r="20"/><text x="310" y="110" text-anchor="middle">C</text><circle class="dg-cell" cx="110" cy="185" r="20"/><text x="110" y="185" text-anchor="middle">D</text><circle class="dg-cell" cx="310" cy="185" r="20"/><text x="310" y="185" text-anchor="middle">E</text><text class="dg-t-strong" x="244" y="35" text-anchor="middle">1</text><text class="dg-t-strong" x="76" y="110" text-anchor="middle">2</text><text class="dg-t-strong" x="344" y="110" text-anchor="middle">3</text><text class="dg-t-strong" x="76" y="185" text-anchor="middle">4</text><text class="dg-t-strong" x="344" y="185" text-anchor="middle">5</text><text class="dg-t-muted" x="8" y="35">level 0</text><text class="dg-t-muted" x="8" y="110">level 1</text><text class="dg-t-muted" x="8" y="185">level 2</text></svg><figcaption>The numbers show the BFS order: one level at a time.</figcaption></figure>

```text
take    queue after       visited
–       A                 A
A       B C               A B C
B       C D               A B C D
C       D E               A B C D E
D       E
E       (empty)

order:  A B C D E
```

```text
BFS(start):
    mark start, put it in the queue
    while the queue is not empty:
        v = take from the front
        for each neighbour w of v:
            if w is not marked:
                mark w, put it in the queue
```

### Follow-up questions

**The basics**

1. **Which data structure does BFS use, and why?** A queue, because vertices found first must be explored first.
2. **What is the time complexity?** O(V + E) with adjacency lists. Each vertex and each edge is handled a fixed number of times.
3. **What is BFS used for?** The fewest-edges path in an unweighted graph, nearby friends in a social network, and web crawling.
4. **What is the difference between BFS and DFS?** BFS goes wide, level by level, with a queue. DFS goes deep first, with a stack or recursion.

**Going deeper**

5. **Why does BFS give the shortest path?** It reaches every vertex at distance 1 before any at distance 2, and so on. So the first visit is the shortest.
6. **Does it work with weights?** No. A path with more edges may cost less. Use Dijkstra's algorithm.
7. **What if the graph is not connected?** BFS reaches only one part. Start again from any vertex that is not marked.

**About teaching**

8. **How would you involve the class?** Pass a message: first to your neighbours, then they pass it on. Count the rounds to the last row.

**Common mistake:** marking a vertex when it leaves the queue and not when it enters. The same vertex may then be added many times.

Full lesson: [Graph Traversal](/algorithms/graph-traversal/)

</details>

## 8. Depth-first search (DFS)

**In one sentence:** DFS follows one path as far as it can, then goes back and tries the next one.

<details class="demo-topic">
<summary>Class, whiteboard and questions<span class="sr-only">: Depth-first search (DFS)</span></summary>

### Your class

| Step | Say | Write or draw |
|---|---|---|
| 1. Hook | You are in a maze. How do you find the way out without missing any path? | A small maze. Pause for an answer. |
| 2. Define | Follow one path to the end. If it is blocked, go back to the last turning and try another. That is DFS. | go deep, then go back |
| 3. Tool | Going back means remembering the way. We use a stack, or recursion, which is a stack inside. | Stack: LIFO |
| 4. Trace | Start at A. Go to B, then D. Stuck. Go back to A. Now C, then E. | A B D C E |
| 5. Code | The code is short: mark it, then call DFS on each neighbour that is not marked. | The code |
| 6. Check | What happens if I don't mark vertices? | Take answers. In a cycle, it runs for ever. |

### Your whiteboard

<figure class="diagram"><svg style="--dg-min:420px;max-width:min(100%,470px)" class="dg" viewBox="0 0 420 220" role="img" aria-labelledby="demo-dfs-t"><title id="demo-dfs-t">DFS from A visits A, B, D, C, E in order.</title><defs><marker id="ah-demo-dfs" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-demo-dfs-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-demo-dfs-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line-a" x1="194" y1="47" x2="126" y2="98"/><line class="dg-line-a" x1="226" y1="47" x2="294" y2="98"/><line class="dg-line-a" x1="110" y1="130" x2="110" y2="165"/><line class="dg-line-a" x1="310" y1="130" x2="310" y2="165"/><circle class="dg-cell-b" cx="210" cy="35" r="20"/><text class="dg-t-b" x="210" y="35" text-anchor="middle">A</text><circle class="dg-cell" cx="110" cy="110" r="20"/><text x="110" y="110" text-anchor="middle">B</text><circle class="dg-cell" cx="310" cy="110" r="20"/><text x="310" y="110" text-anchor="middle">C</text><circle class="dg-cell" cx="110" cy="185" r="20"/><text x="110" y="185" text-anchor="middle">D</text><circle class="dg-cell" cx="310" cy="185" r="20"/><text x="310" y="185" text-anchor="middle">E</text><text class="dg-t-strong" x="244" y="35" text-anchor="middle">1</text><text class="dg-t-strong" x="76" y="110" text-anchor="middle">2</text><text class="dg-t-strong" x="76" y="185" text-anchor="middle">3</text><text class="dg-t-strong" x="344" y="110" text-anchor="middle">4</text><text class="dg-t-strong" x="344" y="185" text-anchor="middle">5</text></svg><figcaption>The numbers show the DFS order: down the left side first, then back to A.</figcaption></figure>

```text
DFS(v):
    mark v
    print v
    for each neighbour w of v:
        if w is not marked:
            DFS(w)

A → B → D       stuck, go back to B, then A
  → C → E       stuck, go back. Finished.

order:  A B D C E
```

### Follow-up questions

**The basics**

1. **Which data structure does DFS use?** A stack. With recursion, it is the call stack.
2. **What is the time complexity?** O(V + E) with adjacency lists, the same as BFS.
3. **What is DFS used for?** Finding cycles, topological sorting, finding connected parts, and solving mazes.
4. **Does DFS find the shortest path?** Not in general. It returns the first path it finds, which may be long.

**Going deeper**

5. **How do you find a cycle in a directed graph?** If DFS meets a vertex that is still on the current path, there is a cycle. That edge is called a back edge.
6. **What is topological sorting?** An order of tasks where each one comes after everything it depends on. Run DFS and list the vertices in reverse order of finishing.
7. **BFS or DFS: which uses less memory?** It depends on the shape. BFS stores a whole level, so it suffers in wide graphs. DFS stores one path, so it suffers in deep ones.

**About teaching**

8. **How would you explain going back?** Trace the maze on the board with a finger, and say "stuck, go back" aloud each time.

**Common mistake:** saying DFS gives only one correct order. The order depends on which neighbour you choose first.

Full lesson: [Graph Traversal](/algorithms/graph-traversal/)

</details>

## 9. Dijkstra's shortest path

**In one sentence:** Dijkstra's algorithm finds the cheapest route from one point to all others by always finishing the closest point next.

<details class="demo-topic">
<summary>Class, whiteboard and questions<span class="sr-only">: Dijkstra&#x27;s shortest path</span></summary>

### Your class

| Step | Say | Write or draw |
|---|---|---|
| 1. Hook | Google Maps shows a longer road that takes less time. How does it decide? | A, B, C with weights. Pause for an answer. |
| 2. Define | Each road has a cost. We want the cheapest total from the start. | distance = total cost from A |
| 3. Start | A is 0. All the others are infinity, because we know no road yet. | A 0, the rest ∞ |
| 4. Trace | From A: B is 4, C is 2. C is the closest, so finish C. Through C, B costs 2 + 1 = 3. Better than 4, so update. | The table, and 4 crossed out to 3 |
| 5. Explain | This update is called relaxation. We always ask: is it cheaper to go through this point? | if d[u] + w < d[v], update d[v] |
| 6. Check | Could C become cheaper than 2 later? | Take answers. No. Every other route from A starts with cost 4 or more, and costs are never negative. |

### Your whiteboard

<figure class="diagram"><svg style="--dg-min:440px;max-width:min(100%,493px)" class="dg" viewBox="0 0 440 215" role="img" aria-labelledby="demo-dijk-t"><title id="demo-dijk-t">Directed graph: A to B 4, A to C 2, C to B 1, B to D 5, C to D 8.</title><defs><marker id="ah-demo-dijk" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-demo-dijk-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-demo-dijk-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line" x1="68.4" y1="97" x2="179.8" y2="48.7" marker-end="url(#ah-demo-dijk)"/><line class="dg-line-a" x1="68.4" y1="113" x2="179.8" y2="161.3" marker-end="url(#ah-demo-dijk-a)"/><line class="dg-line-a" x1="200" y1="150" x2="200" y2="62" marker-end="url(#ah-demo-dijk-a)"/><line class="dg-line-a" x1="218.7" y1="47.1" x2="349.5" y2="97.1" marker-end="url(#ah-demo-dijk-a)"/><line class="dg-line" x1="218.7" y1="162.9" x2="349.5" y2="112.9" marker-end="url(#ah-demo-dijk)"/><text class="dg-t-muted" x="128.9" y="83.9" text-anchor="middle">4</text><text class="dg-t-muted" x="119.3" y="148.1" text-anchor="middle">2</text><text class="dg-t-muted" x="212" y="106" text-anchor="middle">1</text><text class="dg-t-muted" x="279.8" y="83.4" text-anchor="middle">5</text><text class="dg-t-muted" x="288.4" y="149.1" text-anchor="middle">8</text><circle class="dg-cell-b" cx="50" cy="105" r="20"/><text class="dg-t-b" x="50" y="105" text-anchor="middle">A</text><circle class="dg-cell" cx="200" cy="40" r="20"/><text x="200" y="40" text-anchor="middle">B</text><circle class="dg-cell" cx="200" cy="170" r="20"/><text x="200" y="170" text-anchor="middle">C</text><circle class="dg-cell-c" cx="370" cy="105" r="20"/><text class="dg-t-c" x="370" y="105" text-anchor="middle">D</text><text class="dg-t-c" x="50" y="142" text-anchor="middle">0</text><text class="dg-t-c" x="200" y="10" text-anchor="middle">3</text><text class="dg-t-c" x="200" y="204" text-anchor="middle">2</text><text class="dg-t-c" x="370" y="142" text-anchor="middle">8</text></svg><figcaption>The numbers in teal are the final costs from A. The blue arrows are the cheapest way to D.</figcaption></figure>

```text
finish     A    B    C    D
start      0    ∞    ∞    ∞
A          0    4    2    ∞
C          0    3    2    10      B: 2 + 1 = 3 < 4
B          0    3    2    8       D: 3 + 5 = 8 < 10
D          0    3    2    8

shortest way to D:  A → C → B → D = 8
```

### Follow-up questions

**The basics**

1. **What type of algorithm is it?** Greedy. At each step it takes the closest unfinished vertex.
2. **What is the time complexity?** O((V + E) log V) with a binary heap, and O(V²) with a simple array.
3. **Which data structure makes it fast?** A min-priority queue, usually a heap, to get the closest vertex quickly.
4. **What is the difference between BFS and Dijkstra?** BFS counts edges. Dijkstra adds up weights. If all weights are equal, both find the same shortest distances.

**Going deeper**

5. **Why does it fail with negative weights?** It treats a finished vertex as final. A negative edge found later could make that vertex cheaper, but it is not checked again.
6. **What do you use with negative weights?** Bellman–Ford, which takes O(VE) and can also detect a negative cycle.
7. **How do you get the path and not only the distance?** Save the previous vertex at each update, then follow these backwards from the destination.
8. **How is A\* different?** It adds an estimate of the distance to the goal, so it explores fewer vertices.

**About teaching**

9. **How would you avoid confusion in the table?** Use only four vertices, and say aloud each time: "finish the smallest, then update its neighbours".

**Common mistake:** finishing the vertex with the smallest edge, not the smallest total distance from the start.

Full lesson: [Shortest Paths](/algorithms/shortest-paths/)

</details>

## 10. Minimum spanning tree (Kruskal)

**In one sentence:** A minimum spanning tree connects all points with the smallest total cost and no cycles.

<details class="demo-topic">
<summary>Class, whiteboard and questions<span class="sr-only">: Minimum spanning tree (Kruskal)</span></summary>

### Your class

| Step | Say | Write or draw |
|---|---|---|
| 1. Hook | You must connect five villages with electric cable. Cable is expensive. Which lines do you build? | Five dots with costs. Pause for an answer. |
| 2. Define | Connect everyone, use the least cable, and make no loops. A loop wastes cable. | all connected, cheapest, no cycle |
| 3. Rule | Kruskal's idea: sort the edges from cheap to expensive. Take each one unless it makes a loop. | Sort → Take → Skip if it makes a cycle |
| 4. Trace | 1: take. 2: take. 3: A and C are already connected, so skip. 4: take. 5: skip. 6: take. Done. | Tick or cross each edge |
| 5. Explain | Five points need exactly four edges. The total is 13. | V − 1 = 4 edges, total 13 |
| 6. Check | Why not take the edge with cost 3? It is cheap. | Take answers. A and C are already connected through B, so it adds only cost. |

### Your whiteboard

<figure class="diagram"><svg style="--dg-min:460px" class="dg" viewBox="0 0 460 230" role="img" aria-labelledby="mst-t"><title id="mst-t">The example graph with its minimum spanning tree B–C, A–B, B–D, C–E (total 13) highlighted.</title><defs><marker id="ah-mst" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-mst-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-mst-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line-a" x1="210" y1="60" x2="210" y2="160"/><line class="dg-line-a" x1="68.3" y1="102" x2="191.7" y2="48"/><line class="dg-line" x1="68.3" y1="118" x2="191.7" y2="172" stroke-dasharray="5 4"/><line class="dg-line-a" x1="230" y1="40" x2="360" y2="40"/><line class="dg-line" x1="225.4" y1="167.3" x2="364.6" y2="52.7" stroke-dasharray="5 4"/><line class="dg-line-a" x1="230" y1="180" x2="360" y2="180"/><line class="dg-line" x1="380" y1="60" x2="380" y2="160" stroke-dasharray="5 4"/><text class="dg-t-a" x="198" y="110" text-anchor="middle">1</text><text class="dg-t-a" x="134.8" y="86" text-anchor="middle">2</text><text class="dg-t-muted" x="125.2" y="156" text-anchor="middle">3</text><text class="dg-t-a" x="295" y="52" text-anchor="middle">4</text><text class="dg-t-muted" x="302.6" y="119.3" text-anchor="middle">5</text><text class="dg-t-a" x="295" y="192" text-anchor="middle">6</text><text class="dg-t-muted" x="368" y="110" text-anchor="middle">7</text><circle class="dg-cell-c" cx="50" cy="110" r="20"/><text class="dg-t-c" x="50" y="110" text-anchor="middle">A</text><circle class="dg-cell-c" cx="210" cy="40" r="20"/><text class="dg-t-c" x="210" y="40" text-anchor="middle">B</text><circle class="dg-cell-c" cx="210" cy="180" r="20"/><text class="dg-t-c" x="210" y="180" text-anchor="middle">C</text><circle class="dg-cell-c" cx="380" cy="40" r="20"/><text class="dg-t-c" x="380" y="40" text-anchor="middle">D</text><circle class="dg-cell-c" cx="380" cy="180" r="20"/><text class="dg-t-c" x="380" y="180" text-anchor="middle">E</text></svg><ul class="dg-legend"><li><span class="dg-swatch a"></span>MST edge</li></ul><figcaption>The four thick edges join all five points for a total of 13.</figcaption></figure>

```text
edge     cost
B–C       1      take
A–B       2      take
A–C       3      skip: makes a cycle
B–D       4      take
C–D       5      skip: makes a cycle
C–E       6      take → 4 edges, stop

total = 1 + 2 + 4 + 6 = 13
```

### Follow-up questions

**The basics**

1. **What is a spanning tree?** A set of edges that connects all vertices without a cycle. With V vertices it has V − 1 edges.
2. **How does Kruskal detect a cycle?** With a disjoint-set (union–find). If both ends are already in the same group, the edge would make a cycle.
3. **What is the time complexity of Kruskal?** O(E log E), mainly for sorting the edges.
4. **How is Prim's algorithm different?** Prim grows one tree from a starting vertex, always adding the cheapest edge that leaves the tree. Kruskal picks edges from anywhere.

**Going deeper**

5. **Is the minimum spanning tree unique?** It is, if all weights are different. With equal weights there may be several, all with the same total.
6. **When is Prim better than Kruskal?** On dense graphs, where a simple array version of Prim takes O(V²). Kruskal suits sparse graphs.
7. **Does a minimum spanning tree give shortest paths?** No. It makes the total smallest, not the route between two particular points.

**About teaching**

8. **How would you make it engaging?** Let the class be the electricity company. They vote "build" or "skip" on each line, and you keep the total.

**Common mistake:** stopping when all the villages have been touched. They must all be connected to each other, which needs V − 1 edges.

Full lesson: [Minimum Spanning Trees](/algorithms/minimum-spanning-trees/)

</details>

## 11. Greedy: activity selection

**In one sentence:** A greedy algorithm takes the best choice at each moment and never changes its mind.

<details class="demo-topic">
<summary>Class, whiteboard and questions<span class="sr-only">: Greedy: activity selection</span></summary>

### Your class

| Step | Say | Write or draw |
|---|---|---|
| 1. Hook | One classroom, many classes that want it. How do you fit in as many as possible? | The list of classes. Pause for an answer. |
| 2. Ideas | Take the earliest start? It may be a very long class. Take the shortest? It may sit across two others. | Cross out both ideas |
| 3. Define | The right rule: always take the one that finishes first. It leaves the most time for the rest. | earliest FINISH first |
| 4. Trace | P ends at 3: take. Q starts at 2: overlap, skip. R starts at 4: take. S starts at 5: skip. T starts at 7: take. | Tick or cross each bar |
| 5. Explain | This is greedy: the best choice now, with no going back. Here it gives the best answer. | 3 classes: P, R, T |
| 6. Check | Does greedy always work? | Take answers. No. For coins of 1, 3 and 4, making 6 greedily gives 4 + 1 + 1, but 3 + 3 is better. |

### Your whiteboard

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,582px)" class="dg" viewBox="0 0 520 240" role="img" aria-labelledby="demo-greedy-t"><title id="demo-greedy-t">Five classes as bars on a time line; P, R and T are taken.</title><defs><marker id="ah-demo-greedy" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-demo-greedy-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-demo-greedy-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line" x1="60" y1="18" x2="60" y2="200" stroke-dasharray="5 4"/><line class="dg-line" x1="106" y1="18" x2="106" y2="200" stroke-dasharray="5 4"/><line class="dg-line" x1="152" y1="18" x2="152" y2="200" stroke-dasharray="5 4"/><line class="dg-line" x1="198" y1="18" x2="198" y2="200" stroke-dasharray="5 4"/><line class="dg-line" x1="244" y1="18" x2="244" y2="200" stroke-dasharray="5 4"/><line class="dg-line" x1="290" y1="18" x2="290" y2="200" stroke-dasharray="5 4"/><line class="dg-line" x1="336" y1="18" x2="336" y2="200" stroke-dasharray="5 4"/><line class="dg-line" x1="382" y1="18" x2="382" y2="200" stroke-dasharray="5 4"/><line class="dg-line" x1="428" y1="18" x2="428" y2="200" stroke-dasharray="5 4"/><line class="dg-line" x1="474" y1="18" x2="474" y2="200" stroke-dasharray="5 4"/><text class="dg-t-muted" x="60" y="220" text-anchor="middle">0</text><text class="dg-t-muted" x="106" y="220" text-anchor="middle">1</text><text class="dg-t-muted" x="152" y="220" text-anchor="middle">2</text><text class="dg-t-muted" x="198" y="220" text-anchor="middle">3</text><text class="dg-t-muted" x="244" y="220" text-anchor="middle">4</text><text class="dg-t-muted" x="290" y="220" text-anchor="middle">5</text><text class="dg-t-muted" x="336" y="220" text-anchor="middle">6</text><text class="dg-t-muted" x="382" y="220" text-anchor="middle">7</text><text class="dg-t-muted" x="428" y="220" text-anchor="middle">8</text><text class="dg-t-muted" x="474" y="220" text-anchor="middle">9</text><text class="dg-t-strong" x="28" y="35" text-anchor="middle">P</text><rect class="dg-cell-c" x="106" y="22" width="92" height="27" rx="5"/><text class="dg-t-c" x="152" y="35.5" text-anchor="middle" style="font-size:13px">take</text><text class="dg-t-strong" x="28" y="71" text-anchor="middle">Q</text><rect class="dg-cell-dim" x="152" y="58" width="138" height="27" rx="5"/><text x="221" y="71.5" text-anchor="middle" style="font-size:13px">skip</text><text class="dg-t-strong" x="28" y="107" text-anchor="middle">R</text><rect class="dg-cell-c" x="244" y="94" width="92" height="27" rx="5"/><text class="dg-t-c" x="290" y="107.5" text-anchor="middle" style="font-size:13px">take</text><text class="dg-t-strong" x="28" y="143" text-anchor="middle">S</text><rect class="dg-cell-dim" x="290" y="130" width="138" height="27" rx="5"/><text x="359" y="143.5" text-anchor="middle" style="font-size:13px">skip</text><text class="dg-t-strong" x="28" y="179" text-anchor="middle">T</text><rect class="dg-cell-c" x="382" y="166" width="92" height="27" rx="5"/><text class="dg-t-c" x="428" y="179.5" text-anchor="middle" style="font-size:13px">take</text></svg><figcaption>Sorted by finish time. Take a class if it starts after the last chosen one ends.</figcaption></figure>

```text
sorted by finish time

class   start   finish
P         1       3       take       last finish = 3
Q         2       5       skip       2 < 3
R         4       6       take       last finish = 6
S         5       8       skip       5 < 6
T         7       9       take       last finish = 9

answer: P, R, T = 3 classes
```

### Follow-up questions

**The basics**

1. **What is a greedy algorithm?** One that makes the best local choice at each step, hoping to reach the best overall answer.
2. **Why choose the earliest finish time?** It leaves the largest free time for the remaining activities, so you never lose by choosing it.
3. **What is the time complexity?** O(n log n) for sorting, then O(n) for one scan.
4. **Name other greedy algorithms.** Kruskal, Prim, Dijkstra, Huffman coding, and the fractional knapsack.

**Going deeper**

5. **How do you prove that a greedy rule is correct?** With an exchange argument: take any best answer, replace its first choice with the greedy one, and show that it is no worse.
6. **What is the difference between greedy and dynamic programming?** Greedy makes one choice and moves on. Dynamic programming compares the results of all choices, using stored answers.
7. **Why does greedy fail for 0/1 knapsack?** Items cannot be cut. Taking the best value per kilo may leave empty space that another combination would use better.

**About teaching**

8. **How would you teach that greedy can fail?** Let students try the coins 1, 3 and 4 for the amount 6. They find the better answer themselves.

**Common mistake:** sorting by start time or by length. Both have simple counterexamples.

Full lesson: [Greedy Algorithms](/algorithms/greedy/)

</details>

## 12. Dynamic programming

**In one sentence:** Dynamic programming solves each small problem once, saves the answer, and uses it again.

<details class="demo-topic">
<summary>Class, whiteboard and questions<span class="sr-only">: Dynamic programming</span></summary>

### Your class

| Step | Say | Write or draw |
|---|---|---|
| 1. Hook | What is 1 + 1 + 1 + 1 + 1? Now add one more 1. How did you answer so quickly? | The sum, then + 1. Pause for an answer. |
| 2. Define | You remembered 5 and added 1. That is dynamic programming: don't solve the same thing twice. | solve once, save, reuse |
| 3. Problem | Fibonacci by plain recursion: to get f(5), we calculate f(3) twice and f(2) three times. | The tree, circle the repeats |
| 4. Fix | Keep a table. Each number is the sum of the two before it. Fill it from left to right. | 0 1 1 2 3 5 |
| 5. Cost | The tree grows exponentially. The table needs only n steps. | exponential → O(n) |
| 6. Check | Do we really need the whole table? | Take answers. No, only the last two numbers. |

### Your whiteboard

<figure class="diagram"><svg style="--dg-min:460px" class="dg" viewBox="0 0 600 270" role="img" aria-labelledby="fibtree-t"><title id="fibtree-t">The call tree of naive recursive fib(5): fib(3) is computed twice and fib(2) three times.</title><defs><marker id="ah-fibtree" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-fibtree-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-fibtree-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line" x1="281.2" y1="39.3" x2="168.8" y2="94.7"/><line class="dg-line" x1="135.1" y1="118.7" x2="89.9" y2="163.3"/><line class="dg-line" x1="65.5" y1="196.7" x2="47" y2="233.3"/><line class="dg-line" x1="84.5" y1="196.7" x2="103" y2="233.3"/><line class="dg-line" x1="164.9" y1="118.7" x2="210.1" y2="163.3"/><line class="dg-line" x1="318.8" y1="39.3" x2="431.2" y2="94.7"/><line class="dg-line" x1="435.1" y1="118.7" x2="389.9" y2="163.3"/><line class="dg-line" x1="464.9" y1="118.7" x2="510.1" y2="163.3"/><circle class="dg-cell-a" cx="37.5" cy="252" r="21"/><text class="dg-t-a" x="37.5" y="252" text-anchor="middle" style="font-size:13px">f(2)</text><circle class="dg-cell" cx="112.5" cy="252" r="21"/><text x="112.5" y="252" text-anchor="middle" style="font-size:13px">f(1)</text><circle class="dg-cell-b" cx="75" cy="178" r="21"/><text class="dg-t-b" x="75" y="178" text-anchor="middle" style="font-size:13px">f(3)</text><circle class="dg-cell-a" cx="225" cy="178" r="21"/><text class="dg-t-a" x="225" y="178" text-anchor="middle" style="font-size:13px">f(2)</text><circle class="dg-cell" cx="150" cy="104" r="21"/><text x="150" y="104" text-anchor="middle" style="font-size:13px">f(4)</text><circle class="dg-cell-a" cx="375" cy="178" r="21"/><text class="dg-t-a" x="375" y="178" text-anchor="middle" style="font-size:13px">f(2)</text><circle class="dg-cell" cx="525" cy="178" r="21"/><text x="525" y="178" text-anchor="middle" style="font-size:13px">f(1)</text><circle class="dg-cell-b" cx="450" cy="104" r="21"/><text class="dg-t-b" x="450" y="104" text-anchor="middle" style="font-size:13px">f(3)</text><circle class="dg-cell" cx="300" cy="30" r="21"/><text x="300" y="30" text-anchor="middle" style="font-size:13px">f(5)</text></svg><ul class="dg-legend"><li><span class="dg-swatch b"></span>f(3): computed twice</li><li><span class="dg-swatch a"></span>f(2): computed three times</li></ul><figcaption>Plain recursion for f(5). It calculates f(3) twice and f(2) three times.</figcaption></figure>

```c
int fib(int n) {
    int f[50];                         // enough for n below 47
    f[0] = 0;
    f[1] = 1;

    for (int i = 2; i <= n; i++) {
        f[i] = f[i - 1] + f[i - 2];    // use saved answers
    }
    return f[n];
}
```

```text
i       0   1   2   3   4   5
f[i]    0   1   1   2   3   5
```

### Follow-up questions

**The basics**

1. **When can you use dynamic programming?** When the problem has overlapping subproblems (the same ones repeat) and optimal substructure (the best answer is built from best answers of smaller parts).
2. **What is the difference between memoization and tabulation?** Memoization is recursion that saves answers, top-down. Tabulation fills a table with a loop, bottom-up.
3. **How is it different from divide and conquer?** In divide and conquer, such as merge sort, the parts are different. In dynamic programming the same parts appear many times.
4. **Name some classic problems.** 0/1 knapsack, longest common subsequence, coin change, matrix chain multiplication, and edit distance.

**Going deeper**

5. **How much space does Fibonacci need?** O(n) with the table, or O(1) if you keep only the last two values.
6. **What is the recurrence for 0/1 knapsack?** best(i, w) is the larger of skipping item i, best(i − 1, w), and taking it, value + best(i − 1, w − weight), if it fits.
7. **Is 0/1 knapsack polynomial, at O(nW)?** No, it is pseudo-polynomial. It depends on the value of W, which grows exponentially with the number of digits used to write W.

**About teaching**

8. **How would you help students find the recurrence?** Ask one question: "What was the last decision?" Then write the answer in terms of smaller problems.

**Common mistake:** starting with the table. First say in words what one cell means, then write the rule.

Full lesson: [Dynamic Programming](/algorithms/dynamic-programming/)

</details>
