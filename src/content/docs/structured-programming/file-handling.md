---
title: File Handling
description: Opening and closing files with fopen modes, character, line and formatted I/O, reading until end of file, binary files with fread and fwrite, random access with fseek and ftell, and error handling.
sidebar:
  label: "8. File handling"
  order: 8
lesson:
  module: Programs and files
  prerequisites:
    - label: Structures and unions
      link: /structured-programming/structures-unions/
  outcomes:
    - Choose the right fopen mode for a task
    - Read and write text files with character, line and formatted functions
    - Read a file correctly until end of file
    - Store and retrieve structures in binary files, with random access
  keyIdea: >-
    Files are accessed through a `FILE *` returned by **fopen**, using a mode such as `"r"`, `"w"` or `"a"`. Text files are read and written with `fgetc`, `fgets` and `fprintf`-style functions; binary files with `fread` and `fwrite`. Always check that `fopen` succeeded and `fclose` the file when done.
---

## 1. Opening and closing

```c
FILE *fp = fopen("data.txt", "r");
if (fp == NULL) {
    perror("Cannot open data.txt");    // prints the reason, e.g. "No such file"
    return 1;
}
/* ... use the file ... */
fclose(fp);                            // flushes buffers and releases the file
```

| Mode | Opens for | If the file exists | If it doesn't |
|---|---|---|---|
| `"r"` | Reading | Read from the start | **Fails** (returns NULL) |
| `"w"` | Writing | **Erases** its contents | Creates it |
| `"a"` | Appending | Writes go to the end | Creates it |
| `"r+"` | Reading and writing | Starts at the beginning | Fails |
| `"w+"` | Reading and writing | Erases it | Creates it |
| `"a+"` | Reading and appending | Reads anywhere, writes at the end | Creates it |

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,672px)" class="dg" viewBox="0 0 600 210" role="img" aria-labelledby="spl-modes-t"><title id="spl-modes-t">Opening a file that contains ABC with r, w and a.</title><defs><marker id="ah-spl-modes" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-spl-modes-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-spl-modes-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line-b" x1="80" y1="73" x2="80" y2="54" marker-end="url(#ah-spl-modes-b)"/><line class="dg-line-b" x1="80" y1="137" x2="80" y2="118" marker-end="url(#ah-spl-modes-b)"/><line class="dg-line-b" x1="224" y1="201" x2="224" y2="182" marker-end="url(#ah-spl-modes-b)"/><text class="dg-t-strong" x="30" y="33" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:16px">"r"</text><rect class="dg-cell-a" x="80" y="15" width="48" height="36" rx="0"/><text class="dg-t-a" x="104" y="33" text-anchor="middle">A</text><rect class="dg-cell-a" x="128" y="15" width="48" height="36" rx="0"/><text class="dg-t-a" x="152" y="33" text-anchor="middle">B</text><rect class="dg-cell-a" x="176" y="15" width="48" height="36" rx="0"/><text class="dg-t-a" x="200" y="33" text-anchor="middle">C</text><rect class="dg-cell-dim" x="224" y="15" width="48" height="36" rx="0"/><rect class="dg-cell-dim" x="272" y="15" width="48" height="36" rx="0"/><text class="dg-t-a" x="345" y="33" style="font-size:14px">kept, read from the start</text><text class="dg-t-strong" x="30" y="97" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:16px">"w"</text><rect class="dg-cell-dim" x="80" y="79" width="48" height="36" rx="0"/><rect class="dg-cell-dim" x="128" y="79" width="48" height="36" rx="0"/><rect class="dg-cell-dim" x="176" y="79" width="48" height="36" rx="0"/><rect class="dg-cell-dim" x="224" y="79" width="48" height="36" rx="0"/><rect class="dg-cell-dim" x="272" y="79" width="48" height="36" rx="0"/><text class="dg-t-b" x="345" y="97" style="font-size:14px">erased, write from the start</text><text class="dg-t-strong" x="30" y="161" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:16px">"a"</text><rect class="dg-cell-a" x="80" y="143" width="48" height="36" rx="0"/><text class="dg-t-a" x="104" y="161" text-anchor="middle">A</text><rect class="dg-cell-a" x="128" y="143" width="48" height="36" rx="0"/><text class="dg-t-a" x="152" y="161" text-anchor="middle">B</text><rect class="dg-cell-a" x="176" y="143" width="48" height="36" rx="0"/><text class="dg-t-a" x="200" y="161" text-anchor="middle">C</text><rect class="dg-cell-dim" x="224" y="143" width="48" height="36" rx="0"/><rect class="dg-cell-dim" x="272" y="143" width="48" height="36" rx="0"/><text class="dg-t-c" x="345" y="161" style="font-size:14px">kept, write at the end</text></svg><figcaption>The same file, already containing ABC, opened in the three basic modes. The amber arrow marks where reading or writing begins.</figcaption></figure>

Add `b` for binary files: `"rb"`, `"wb"`, `"ab"`. (On Windows this stops newline translation; on Unix it makes no difference.)

`stdin`, `stdout` and `stderr` are `FILE *` streams that are already open.

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,672px)" class="dg" viewBox="0 0 600 140" role="img" aria-labelledby="spl-buffer-t"><title id="spl-buffer-t">Output goes from the program to a buffer in memory, and from there to disk.</title><defs><marker id="ah-spl-buffer" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-spl-buffer-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-spl-buffer-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line-a" x1="135" y1="69" x2="233" y2="69" marker-end="url(#ah-spl-buffer-a)"/><line class="dg-line-b" x1="365" y1="69" x2="463" y2="69" marker-end="url(#ah-spl-buffer-b)"/><rect class="dg-cell-a" x="15" y="45" width="120" height="48" rx="5"/><text class="dg-t-a" x="75" y="69" text-anchor="middle">program</text><rect class="dg-cell-b" x="235" y="45" width="130" height="48" rx="5"/><text class="dg-t-b" x="300" y="69" text-anchor="middle">buffer</text><rect class="dg-cell-c" x="465" y="45" width="120" height="48" rx="5"/><text class="dg-t-c" x="525" y="69" text-anchor="middle" style="font-size:14px">file on disk</text><text class="dg-t-a" x="184" y="54" text-anchor="middle" style="font-size:13px">fprintf</text><text class="dg-t-b" x="414" y="54" text-anchor="middle" style="font-size:13px">fclose</text><text class="dg-t-muted" x="184" y="86" text-anchor="middle" style="font-size:12px">many, small</text><text class="dg-t-muted" x="414" y="86" text-anchor="middle" style="font-size:12px">few, large</text><text class="dg-t-muted" x="300" y="110" text-anchor="middle" style="font-size:12.5px">in memory</text><text class="dg-t-muted" x="300" y="130" text-anchor="middle" style="font-size:12.5px">also written when it is full, or by fflush</text></svg><figcaption>fprintf usually puts the text in the buffer only. It is certain to be in the file after fflush or fclose.</figcaption></figure>

**Why must you close a file?** Writing to disk is slow, so C collects your output in a **buffer** in memory and writes it in larger chunks. `fclose` writes whatever is left. If the program crashes first, that last part can be lost. `fflush(fp)` empties the buffer without closing.

## 2. Text I/O functions

| Level | Write | Read |
|---|---|---|
| Character | `fputc(c, fp)` | `c = fgetc(fp)` (returns `EOF` at the end) |
| Line / string | `fputs(s, fp)` | `fgets(buf, size, fp)` (returns NULL at the end) |
| Formatted | `fprintf(fp, "%d %s\n", id, name)` | `fscanf(fp, "%d %s", &id, name)` (returns the number of items read, or `EOF`) |

**Copy a file, character by character:**

```c
int c;                          // int, not char, so EOF (-1) can be told apart
while ((c = fgetc(in)) != EOF)
    fputc(c, out);
```

**Count the lines in a file:**

```c
char line[256];
int count = 0;
while (fgets(line, sizeof line, fp) != NULL)
    count++;
```

**Write records, then read them back:**

```c
FILE *fp = fopen("students.txt", "w");
fprintf(fp, "%d %s %.2f\n", 101, "Rina", 3.75);
fclose(fp);

fp = fopen("students.txt", "r");
int id; char name[50]; float cgpa;
while (fscanf(fp, "%d %49s %f", &id, name, &cgpa) == 3)
    printf("%d %s %.2f\n", id, name, cgpa);
fclose(fp);
```

The `== 3` checks that all three values were read. At the end of the file, or on a badly formed line, `fscanf` returns something else and the loop stops.

:::caution[The feof trap]
`while (!feof(fp)) { fgets(...); ... }` processes the last line twice, because `feof` only becomes true **after** a read has failed. Test the return value of the read function instead, as above.
:::

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,694px)" class="dg" viewBox="0 0 620 285" role="img" aria-labelledby="spl-feof-t"><title id="spl-feof-t">The feof loop processes the last line twice; testing fgets does not.</title><defs><marker id="ah-spl-feof" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-spl-feof-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-spl-feof-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><text class="dg-t-strong" x="150" y="16" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">while (!feof(fp))</text><rect class="dg-cell" x="10" y="34" width="280" height="29" rx="4"/><text x="150" y="48.5" text-anchor="middle" style="font-size:13.5px">feof? no</text><rect class="dg-cell-c" x="10" y="69" width="280" height="29" rx="4"/><text class="dg-t-c" x="150" y="83.5" text-anchor="middle" style="font-size:13.5px">read line 1, use it</text><rect class="dg-cell" x="10" y="104" width="280" height="29" rx="4"/><text x="150" y="118.5" text-anchor="middle" style="font-size:13.5px">feof? no</text><rect class="dg-cell-c" x="10" y="139" width="280" height="29" rx="4"/><text class="dg-t-c" x="150" y="153.5" text-anchor="middle" style="font-size:13.5px">read line 2, use it</text><rect class="dg-cell-b" x="10" y="174" width="280" height="29" rx="4"/><text class="dg-t-b" x="150" y="188.5" text-anchor="middle" style="font-size:13.5px">feof? still no</text><rect class="dg-cell-b" x="10" y="209" width="280" height="29" rx="4"/><text class="dg-t-b" x="150" y="223.5" text-anchor="middle" style="font-size:13.5px">read fails, line 2 used again</text><rect class="dg-cell" x="10" y="244" width="280" height="29" rx="4"/><text x="150" y="258.5" text-anchor="middle" style="font-size:13.5px">feof? yes, stop</text><text class="dg-t-strong" x="465" y="16" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">while (fgets(...) != NULL)</text><rect class="dg-cell" x="325" y="34" width="280" height="29" rx="4"/><text x="465" y="48.5" text-anchor="middle" style="font-size:13.5px">read line 1: worked</text><rect class="dg-cell-c" x="325" y="69" width="280" height="29" rx="4"/><text class="dg-t-c" x="465" y="83.5" text-anchor="middle" style="font-size:13.5px">use it</text><rect class="dg-cell" x="325" y="104" width="280" height="29" rx="4"/><text x="465" y="118.5" text-anchor="middle" style="font-size:13.5px">read line 2: worked</text><rect class="dg-cell-c" x="325" y="139" width="280" height="29" rx="4"/><text class="dg-t-c" x="465" y="153.5" text-anchor="middle" style="font-size:13.5px">use it</text><rect class="dg-cell" x="325" y="174" width="280" height="29" rx="4"/><text x="465" y="188.5" text-anchor="middle" style="font-size:13.5px">read: NULL, stop</text></svg><figcaption>A file with two lines, each ending in a newline. feof reports that a read has already failed; it cannot see that the next one will. So always test the read itself.</figcaption></figure>

## 3. Binary files

Binary files store data exactly as it is in memory: compact and fast, but not human-readable and not portable between different machines.

```c
struct Student { int id; char name[50]; float cgpa; };

struct Student s = {101, "Rina", 3.75};
FILE *fp = fopen("students.dat", "wb");
fwrite(&s, sizeof(struct Student), 1, fp);    // write 1 record
fclose(fp);

struct Student r;
fp = fopen("students.dat", "rb");
while (fread(&r, sizeof(struct Student), 1, fp) == 1)
    printf("%d %s\n", r.id, r.name);
fclose(fp);
```

`fread` and `fwrite` return the number of **items** (not bytes) transferred.

**The four arguments of `fwrite`:** where the data is, the size of one item, how many items, and which file. To save a whole array, change only the count: `fwrite(class, sizeof(struct Student), 60, fp);`.

## 4. Random access

| Function | Does |
|---|---|
| `fseek(fp, offset, origin)` | Move the file position; origin is `SEEK_SET` (start), `SEEK_CUR` (current) or `SEEK_END` (end) |
| `ftell(fp)` | Current position in bytes from the start |
| `rewind(fp)` | Go back to the start |

**Read the 5th record** of a binary file of fixed-size records:

```c
fseek(fp, 4 * sizeof(struct Student), SEEK_SET);   // records are numbered from 0
fread(&r, sizeof(struct Student), 1, fp);
```

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,694px)" class="dg" viewBox="0 0 620 165" role="img" aria-labelledby="spl-seek-t"><title id="spl-seek-t">Records of 60 bytes each; fseek to byte 240 lands at the 5th record.</title><defs><marker id="ah-spl-seek" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-spl-seek-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-spl-seek-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><path class="dg-line-a" d="M20,50 V30 H404 V52" marker-end="url(#ah-spl-seek-a)"/><rect class="dg-cell" x="20" y="55" width="96" height="42" rx="0"/><text x="68" y="76" text-anchor="middle" style="font-size:13.5px">record 0</text><text class="dg-t-muted" x="22" y="112" style="font-size:12.5px">0</text><rect class="dg-cell" x="116" y="55" width="96" height="42" rx="0"/><text x="164" y="76" text-anchor="middle" style="font-size:13.5px">record 1</text><text class="dg-t-muted" x="118" y="112" text-anchor="middle" style="font-size:12.5px">60</text><rect class="dg-cell" x="212" y="55" width="96" height="42" rx="0"/><text x="260" y="76" text-anchor="middle" style="font-size:13.5px">record 2</text><text class="dg-t-muted" x="214" y="112" text-anchor="middle" style="font-size:12.5px">120</text><rect class="dg-cell" x="308" y="55" width="96" height="42" rx="0"/><text x="356" y="76" text-anchor="middle" style="font-size:13.5px">record 3</text><text class="dg-t-muted" x="310" y="112" text-anchor="middle" style="font-size:12.5px">180</text><rect class="dg-cell-c" x="404" y="55" width="96" height="42" rx="0"/><text class="dg-t-c" x="452" y="76" text-anchor="middle" style="font-size:13.5px">record 4</text><text class="dg-t-muted" x="406" y="112" text-anchor="middle" style="font-size:12.5px">240</text><rect class="dg-cell" x="500" y="55" width="96" height="42" rx="0"/><text x="548" y="76" text-anchor="middle" style="font-size:13.5px">record 5</text><text class="dg-t-muted" x="502" y="112" text-anchor="middle" style="font-size:12.5px">300</text><text class="dg-t-a" x="212" y="16" text-anchor="middle" style="font-size:14px">skip 4 × 60 = 240 bytes</text><text class="dg-t-muted" x="310" y="142" text-anchor="middle" style="font-size:13px">the 5th record is number 4, because the numbering starts at 0</text></svg><figcaption>struct Student typically takes 60 bytes (4 + 50 + 2 of padding + 4). fseek jumps straight to byte 240 without reading the records before it.</figcaption></figure>

To reach the $n$-th record, skip the $n - 1$ records before it. This works only because every record has the same size.

**File size:**

```c
fseek(fp, 0, SEEK_END);
long size = ftell(fp);
```

## 5. Text vs binary

| | Text file | Binary file |
|---|---|---|
| Content | Characters; numbers stored as digit strings | Raw bytes, as in memory |
| Readable in an editor | Yes | No |
| Size | Usually larger (the number 12345 takes 5 characters) | Compact (an `int` takes 4 bytes) |
| Portability | Good | Depends on type sizes and byte order |
| Functions | `fprintf`, `fscanf`, `fgets`, `fputs` | `fread`, `fwrite` |

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,672px)" class="dg" viewBox="0 0 600 160" role="img" aria-labelledby="spl-textbin-t"><title id="spl-textbin-t">The number 12345 as five characters in a text file and four bytes in a binary file.</title><defs><marker id="ah-spl-textbin" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-spl-textbin-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-spl-textbin-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><text class="dg-t-strong" x="15" y="34">text</text><rect class="dg-cell-a" x="90" y="15" width="56" height="38" rx="0"/><text class="dg-t-a" x="118" y="34" text-anchor="middle" style="font-size:14px">&#x27;1&#x27;</text><rect class="dg-cell-a" x="146" y="15" width="56" height="38" rx="0"/><text class="dg-t-a" x="174" y="34" text-anchor="middle" style="font-size:14px">&#x27;2&#x27;</text><rect class="dg-cell-a" x="202" y="15" width="56" height="38" rx="0"/><text class="dg-t-a" x="230" y="34" text-anchor="middle" style="font-size:14px">&#x27;3&#x27;</text><rect class="dg-cell-a" x="258" y="15" width="56" height="38" rx="0"/><text class="dg-t-a" x="286" y="34" text-anchor="middle" style="font-size:14px">&#x27;4&#x27;</text><rect class="dg-cell-a" x="314" y="15" width="56" height="38" rx="0"/><text class="dg-t-a" x="342" y="34" text-anchor="middle" style="font-size:14px">&#x27;5&#x27;</text><text class="dg-t-muted" x="390" y="34" style="font-size:13.5px">5 bytes, one per digit</text><text class="dg-t-strong" x="15" y="100">binary</text><rect class="dg-cell-b" x="90" y="81" width="56" height="38" rx="0"/><text class="dg-t-b" x="118" y="100" text-anchor="middle" style="font-size:14px">39</text><rect class="dg-cell-b" x="146" y="81" width="56" height="38" rx="0"/><text class="dg-t-b" x="174" y="100" text-anchor="middle" style="font-size:14px">30</text><rect class="dg-cell-b" x="202" y="81" width="56" height="38" rx="0"/><text class="dg-t-b" x="230" y="100" text-anchor="middle" style="font-size:14px">00</text><rect class="dg-cell-b" x="258" y="81" width="56" height="38" rx="0"/><text class="dg-t-b" x="286" y="100" text-anchor="middle" style="font-size:14px">00</text><text class="dg-t-muted" x="390" y="100" style="font-size:13.5px">4 bytes, always</text><text class="dg-t-muted" x="202" y="138" text-anchor="middle" style="font-size:12.5px">hex bytes of 12345 = 0x3039, lowest byte first</text></svg><figcaption>The int 12345 written with fprintf and with fwrite. A text editor can show the first. In the second it would show the characters 9 and 0 followed by unprintable bytes.</figcaption></figure>

## Summary

- `fopen` returns a `FILE *` or NULL; check it, and `fclose` when done.
- `"w"` erases an existing file; `"a"` appends; `"r"` fails if the file doesn't exist; add `b` for binary.
- Read text with `fgetc` (into an `int`, compared with `EOF`), `fgets` or `fscanf`, and stop by testing their return values, not with `feof`.
- `fwrite` and `fread` move whole records; `fseek` and `ftell` give random access to fixed-size records.

## Check yourself

<details>
<summary>What happens if you open an existing file with "w"?</summary>

Its contents are erased (truncated to zero length) before writing begins. Use `"a"` to add to the end instead.
</details>

<details>
<summary>Why should the result of fgetc be stored in an int rather than a char?</summary>

`fgetc` returns every possible byte value (0–255) plus the special value `EOF` (usually −1). A `char` cannot hold all 257 possibilities, so EOF could be confused with a real byte.
</details>

<details>
<summary>How do you jump to the 10th record in a binary file of struct Item records?</summary>

`fseek(fp, 9 * sizeof(struct Item), SEEK_SET);` then `fread` one record.
</details>
