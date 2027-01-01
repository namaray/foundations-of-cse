"""Figures for Structured Programming (C): mostly pictures of what is in memory at each step."""
from _place import Course
from _db import rel
from dg import D, N, tidytree

C = Course('structured-programming')


def code(d, x, y, s, cls='', anchor='start', size=13):
    """One line of program text in the site's code font."""
    c = {'': '', 'a': 'dg-t-a', 'b': 'dg-t-b', 'c': 'dg-t-c', 'muted': 'dg-t-muted', 'strong': 'dg-t-strong'}[cls]
    s = s.replace('&', '&amp;').replace('<', '&lt;')
    d.raw(f'<text class="{c}" x="{x}" y="{y}" text-anchor="{anchor}" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:{size}px">{s}</text>')


def box(d, x, y, v, name=None, addr=None, kind='', w=64, h=38):
    """A variable: a box with its name above and its address below."""
    d.cell(x, y, w, h, v, kind, rx=3)
    if name: code(d, x + w / 2, y - 12, name, 'strong', 'middle')
    if addr: d.text(x + w / 2, y + h + 13, addr, 'muted', size=12)


# ---------------------------------------------------------------- C basics
d = D(640, 190, 'spl-build', 'hello.c passes through the preprocessor, compiler, assembler and linker to become an executable.')
for i, (f, t) in enumerate((('hello.c', 'Preprocessor'), ('hello.i', 'Compiler'), ('hello.s', 'Assembler'), ('hello.o', 'Linker'), ('hello', ''))):
    x = 8 + i * 135
    d.cell(x, 50, 76, 38, f, 'c' if i == 4 else '', size=14)
    if t:
        d.line(x + 76, 69, x + 133, 69, 'a', True); d.text(x + 104, 30, t, 'a', size=12.5)
for i, s in enumerate(('your code', 'plain C', 'assembly', 'machine code', 'program')): d.text(46 + i * 135, 106, s, 'muted', size=12)
d.cell(440, 142, 140, 34, 'library (printf)', 'b', size=13); d.line(510, 142, 510, 73, 'b', True)
C.put('c-basics', d, 'Each tool reads the file on its left and produces the one on its right. The linker also adds library code such as printf, which you never wrote yourself.',
      before='`gcc hello.c -o hello` does all four steps.')

d = D(600, 170, 'spl-sizes', 'char takes 1 byte, int 4 bytes and double 8 bytes.')
for r, (t, v, n, k) in enumerate((('char', "c = 'A'", 1, 'a'), ('int', 'age = 20', 4, 'b'), ('double', 'x = 3.75', 8, 'c'))):
    y = 15 + r * 50
    code(d, 15, y + 17, f'{t} {v}', 'strong')
    for i in range(n): d.cell(175 + i * 38, y, 38, 34, '', k, rx=2)
    d.text(175 + n * 38 + 12, y + 17, f'{n} byte' + ('s' if n > 1 else ''), 'muted', 'start')
C.put('c-basics', d, 'Each small square is one byte. A bigger type uses more bytes, so it can hold a larger range or more digits.',
      before='Constants: `const int MAX = 100;`')

d = D(560, 275, 'spl-prec', 'Expression tree for 2 + 3 * 4 > 10 && 7 % 2.')
nd = {'and': (300, 30, '&&'), 'gt': (190, 90, '>'), 'mod': (410, 90, '%'), 'add': (120, 150, '+'), 'ten': (260, 150, '10'), 's': (370, 150, '7'), 't': (450, 150, '2'), 'two': (70, 210, '2'), 'mul': (170, 210, '*'), 'th': (130, 255, '3'), 'f': (210, 255, '4')}
for a, b in (('and', 'gt'), ('and', 'mod'), ('gt', 'add'), ('gt', 'ten'), ('mod', 's'), ('mod', 't'), ('add', 'two'), ('add', 'mul'), ('mul', 'th'), ('mul', 'f')): d.edge(nd[a][:2], nd[b][:2], 17, 17)
for x, y, s in nd.values(): d.circle(x, y, 17, s, 'a' if not s.isdigit() else '', size=14)
for k, v, o in (('mul', '12', 1), ('add', '14', -1), ('gt', '1', -1), ('mod', '1', 1), ('and', '1', 1)):
    d.text(nd[k][0] + o * 24, nd[k][1] - 4, f'= {v}', 'c', 'start' if o > 0 else 'end', 14)
C.put('c-basics', d, 'How C reads 2 + 3 * 4 > 10 && 7 % 2. Operators with higher precedence sit lower in the tree and are worked out first: 12, then 14, then 14 > 10 is 1, and 1 && 1 is 1.',
      before='**Key facts:**')

d = D(560, 165, 'spl-bits', 'Bitwise and, or, xor of 5 and 3, column by column.')
for i, (op, f, v) in enumerate((('&', lambda a, b: a & b, 1), ('|', lambda a, b: a | b, 7), ('^', lambda a, b: a ^ b, 6))):
    x = 55 + i * 180
    for r, n in enumerate((5, 3, v)):
        y = 12 + r * 40 + (8 if r == 2 else 0)
        for c in range(3):
            b = n >> (2 - c) & 1
            d.cell(x + c * 30, y, 30, 32, b, ('c' if b else '') if r == 2 else '', rx=2)
        d.text(x + 104, y + 16, f'= {n}', 'c' if r == 2 else 'muted', 'start')
    code(d, x - 18, 68, op, 'b', 'middle', 17)
    d.line(x - 6, 88, x + 96, 88)
    d.text(x + 45, 153, ('1 if both are 1', '1 if either is 1', '1 if they differ')[i], 'muted')
C.put('c-basics', d, 'Write both numbers in binary, one under the other, and apply the rule to each column separately.',
      before='**Short-circuiting is useful, not just a trick.**')

d = D(600, 185, 'spl-incr', 'a = i++ stores first and then adds; b = ++i adds first and then stores.')
for x, s, rows in ((20, 'a = i++;', (('1. copy i into a', 'a = 5', 'b'), ('2. add 1 to i', 'i = 6', 'a'))), (320, 'b = ++i;', (('1. add 1 to i', 'i = 7', 'a'), ('2. copy i into b', 'b = 7', 'b')))):
    code(d, x + 130, 18, s, 'strong', 'middle', 16)
    d.text(x + 130, 43, 'starts with i = ' + ('5' if x == 20 else '6'), 'muted')
    for r, (t, v, k) in enumerate(rows):
        y = 62 + r * 58
        d.text(x, y + 19, t, '', 'start', 14); d.cell(x + 165, y, 84, 38, v, k)
    d.line(x + 207, 100, x + 207, 118, '', True)
C.put('c-basics', d, 'Both versions add 1 to i. The only difference is whether the old or the new value is handed to the assignment.',
      before='**Undefined behaviour:** modifying a variable twice')

d = D(600, 172, 'spl-cast', 'Integer division loses the fraction before the conversion to float; a cast first keeps it.')
for r, (s, xs) in enumerate((('a / b', (('5 / 2', ''), ('2', 'b'), ('2.0', 'b'))), ('(float)a / b', (('5.0 / 2', ''), ('5.0 / 2.0', ''), ('2.5', 'c'))))):
    y = 30 + r * 86
    code(d, 15, y + 19, s, 'strong')
    for i, (v, k) in enumerate(xs):
        d.cell(150 + i * 155, y, 100, 38, v, k, size=15)
        if i < 2: d.line(250 + i * 155, y + 19, 303 + i * 155, y + 19, '', True)
d.text(277, 22, 'divide', 'muted', size=12); d.text(432, 22, 'store', 'muted', size=12); d.text(277, 108, 'convert 2', 'muted', size=12); d.text(432, 108, 'divide', 'muted', size=12)
d.text(355, 84, 'the .5 is lost here', 'b', size=12.5)
C.put('c-basics', d, 'With a = 5 and b = 2. In the first row the fraction is gone before the float ever sees the result. One float operand is enough to make the whole division a float division.',
      before='**Explicit (casting):** `(type) expression`.')

# ---------------------------------------------------------------- control flow
d = D(600, 205, 'spl-ladder', 'if, else if, else tested in order for marks = 75.')
d.cell(10, 30, 110, 40, 'marks = 75', '', size=14); d.line(120, 50, 143, 50, '', True)
rel(d, 215, 50, 'marks >= 80', w=142, h=66); rel(d, 400, 50, 'marks >= 70', w=142, h=66)
d.line(286, 50, 327, 50, 'a', True); d.text(306, 36, 'false', 'muted', size=12.5); d.line(471, 50, 518, 50, '', True); d.text(494, 36, 'false', 'muted', size=12.5)
d.line(215, 83, 215, 133, '', True); d.line(400, 83, 400, 133, 'a', True); d.text(224, 108, 'true', 'muted', 'start', 12.5); d.text(409, 108, 'true', 'a', 'start', 12.5)
d.cell(170, 135, 90, 38, 'A+', 'dim'); d.cell(355, 135, 90, 38, 'A', 'c'); d.cell(520, 31, 72, 38, 'Below A', 'dim', size=13)
d.text(400, 192, 'the rest is skipped', 'muted')
C.put('control-flow', d, 'The conditions are tested from left to right and only the first true one runs. That is why the second test needs no "and less than 80": reaching it already means the first was false.',
      before='**The dangling else:**')

d = D(560, 225, 'spl-switch', 'With x = 2 the switch jumps to case 2 and runs every line after it.')
for i, (c, s) in enumerate((('case 1:', 'one'), ('case 2:', 'two'), ('case 3:', 'three'), ('default:', 'other'))):
    y = 15 + i * 50
    d.cell(190, y, 210, 38, '', 'dim' if i == 0 else 'a', rx=4)
    code(d, 204, y + 19, c, 'muted' if i == 0 else 'a'); code(d, 290, y + 19, f'print "{s}"', 'muted' if i == 0 else 'a', size=12.5)
    if 0 < i < 3: d.line(295, y + 38, 295, y + 48, 'b', True)
    d.text(415, y + 19, 'skipped' if i == 0 else 'runs', 'muted' if i == 0 else 'c', 'start', 14)
d.cell(30, 65, 90, 38, 'x = 2', 'b'); d.line(120, 84, 188, 84, 'b', True); d.text(154, 70, 'jump', 'b', size=13)
d.text(478, 140, 'no break,', 'muted', 'start', 12.5); d.text(478, 158, 'so it falls', 'muted', 'start', 12.5)
C.put('control-flow', d, 'A case label is only an entry point. Once inside, nothing stops the program at the next label except a break.',
      after='Prints `two three other`: it jumps to case 2, then falls through every later case.')

d = D(640, 300, 'spl-loops', 'Flowcharts of while, do-while and for loops.')
def body(cx, y, s, k='a', w=92): d.cell(cx - w / 2, y, w, 34, s, k, size=14)
for cx, s in ((105, 'while'), (315, 'do-while'), (525, 'for')): d.text(cx, 14, s, 'strong', size=16)
# while
d.line(105, 28, 105, 58, '', True); rel(d, 105, 88, 'cond', w=100, h=56); d.line(105, 116, 105, 158, '', True); body(105, 160, 'body')
d.path('M59,177 H28 V88 H53', 'a', True); d.path('M155,88 H185 V272', '', True); d.text(114, 137, 'true', 'muted', 'start', 12.5); d.text(170, 75, 'false', 'muted', size=12.5)
# do-while
d.line(315, 28, 315, 68, '', True); body(315, 70, 'body'); d.line(315, 104, 315, 146, '', True); rel(d, 315, 176, 'cond', w=100, h=56)
d.path('M265,176 H238 V87 H267', 'a', True); d.line(315, 204, 315, 272, '', True); d.text(250, 192, 'true', 'muted', size=12.5); d.text(324, 228, 'false', 'muted', 'start', 12.5)
# for
d.line(525, 26, 525, 42, '', True); d.cell(479, 44, 92, 26, 'init', '', size=14); d.line(525, 70, 525, 88, '', True); rel(d, 525, 118, 'cond', w=100, h=56); d.line(525, 146, 525, 172, '', True); body(525, 174, 'body')
d.line(525, 208, 525, 228, '', True); body(525, 230, 'update', ''); d.path('M479,247 H448 V118 H473', 'a', True); d.path('M575,118 H605 V272', '', True)
d.text(534, 159, 'true', 'muted', 'start', 12.5); d.text(590, 105, 'false', 'muted', size=12.5)
for x in (185, 315, 605): d.text(x, 286, 'exit', 'c', size=13)
C.put('control-flow', d, 'Follow the arrows from the top. In while and for you meet the condition before the body, so the body may never run. In do-while you meet the body first, so it always runs once.',
      before='```c\n// sum of digits of n')

d = D(560, 205, 'spl-digits', 'Trace of the sum-of-digits loop for n = 527.')
for i, s in enumerate(('n', 'n % 10', 'sum', 'n / 10')): code(d, 130 + i * 110, 18, s, 'strong', 'middle')
for r, row in enumerate(((527, 7, 7, 52), (52, 2, 9, 5), (5, 5, 14, 0))):
    y = 35 + r * 46
    d.text(8, y + 18, f'round {r + 1}', 'muted', 'start')
    for i, v in enumerate(row): d.cell(90 + i * 110, y, 80, 36, v, ('', 'b', 'c', 'a')[i], rx=3)
    if r < 2: d.path(f'M500,{y + 18} H525 V{y + 41} H70 V{y + 64} H88', 'a', True)
d.text(280, 190, 'n is 0, so the loop stops with sum = 14', 'strong', size=14)
C.put('control-flow', d, 'Adding the digits of 527. Each round takes the last digit (amber), adds it to the sum (teal), and passes the shortened number (blue) to the next round.',
      before='`n % 10` reads the last digit')

d = D(620, 145, 'spl-break', 'The loop from 1 to 10: even numbers skipped, odd printed, break at 9.')
for i in range(1, 11):
    k = 'b' if i == 9 else 'dim' if i % 2 == 0 or i == 10 else 'c'
    x = 20 + (i - 1) * 58
    d.cell(x, 30, 50, 42, i, k); d.text(x + 25, 89, 'break' if i == 9 else 'never' if i == 10 else 'skip' if i % 2 == 0 else 'print', {'b': 'b', 'dim': 'muted', 'c': 'c'}[k], size=12.5)
for i in range(8): d.line(70 + i * 58, 51, 77 + i * 58, 51)
d.text(310, 125, 'output: 1 3 5 7', 'strong')
C.put('control-flow', d, 'The value 8 is skipped by continue before the break test is reached, so the loop actually ends at 9. The value 10 is never looked at.',
      before='## 4. Nested loops and patterns')

d = D(560, 210, 'spl-pyramid', 'Pyramid for n = 4 with the number of spaces and stars in each row.')
for j, s in ((40, 'i'), (380, 'spaces'), (475, 'stars')): d.text(j, 16, s, 'strong', size=14)
d.text(380, 34, 'n − i', 'muted', size=12.5); d.text(475, 34, '2i − 1', 'muted', size=12.5)
for i in range(1, 5):
    y = 46 + (i - 1) * 39
    d.text(40, y + 17, i, 'strong')
    for c in range(1, 4 + i): d.cell(75 + (c - 1) * 36, y, 34, 34, '·' if c <= 4 - i else '*', 'dim' if c <= 4 - i else 'a', rx=3, size=18)
    d.text(380, y + 17, 4 - i); d.text(475, y + 17, 2 * i - 1, 'a')
C.put('control-flow', d, 'The pyramid for n = 4, drawn as a grid. Dashed squares are the spaces printed by the first inner loop; blue squares are the stars printed by the second.',
      before='The spaces shrink by 1 each row')

# ---------------------------------------------------------------- functions
d = D(640, 290, 'spl-swap', 'swap by value changes only the copies; swap by pointer changes x and y in main.')
for x0, t in ((10, 'swap(x, y): copies'), (330, 'swap(&x, &y): addresses')):
    d.text(x0 + 150, 14, t, 'strong'); d.panel(x0, 32, 300, 100); d.panel(x0, 155, 300, 100, 'dim')
    d.text(x0 + 12, 48, 'main', 'muted', 'start', 13); d.text(x0 + 12, 240, 'swap', 'muted', 'start', 13)
box(d, 85, 72, 1, 'x'); box(d, 195, 72, 2, 'y')
box(d, 85, 192, '1 → 2', 'a', kind='b'); box(d, 195, 192, '2 → 1', 'b', kind='b')
d.line(117, 110, 117, 166, '', True); d.line(227, 110, 227, 166, '', True); d.text(172, 143, 'copied', 'muted', size=12.5)
box(d, 405, 72, '1 → 2', 'x', kind='c'); box(d, 515, 72, '2 → 1', 'y', kind='c')
box(d, 405, 192, '&x', 'a', kind='a'); box(d, 515, 192, '&y', 'b', kind='a')
d.path('M405,211 H380 V91 H403', 'a', True); d.path('M579,211 H604 V91 H581', 'a', True)
d.text(160, 275, 'main still has 1 and 2', 'b', size=14); d.text(480, 275, 'main now has 2 and 1', 'c', size=14)
C.put('functions', d, 'On the left, swap works on its own copies, which vanish when it returns. On the right, it receives two addresses, so *a and *b are main\'s own x and y.',
      before='Arrays are an exception in practice:')

d = D(600, 190, 'spl-static', 'A static count goes 1, 2, 3; an ordinary count is created again each time.')
for i in range(3): d.text(235 + i * 145, 16, f'call {i + 1}', 'strong', size=14)
for r, (s, vs, k) in enumerate((('static int count', ('0 → 1', '1 → 2', '2 → 3'), 'c'), ('int count', ('0 → 1',) * 3, 'b'))):
    y = 36 + r * 76
    code(d, 10, y + 22, s, 'strong')
    if r == 0: d.panel(170, y - 2, 420, 48, 'c', 8)
    for i, v in enumerate(vs):
        d.cell(190 + i * 145, y + 4, 90, 36, v, k)
        if r == 0 and i < 2: d.line(280 + i * 145, y + 22, 333 + i * 145, y + 22, '', True)
        if r == 1: d.text(235 + i * 145, y + 54, 'then destroyed', 'muted', size=12)
C.put('functions', d, 'The static variable is one box that lasts for the whole program, so each call carries on from the last. The ordinary variable is a new box every time.',
      before='The line `static int count = 0;` is not run again on each call.')

d = D(600, 258, 'spl-stack', 'The call stack of factorial(4) at its deepest, with the values returned.')
for i, (n, r) in enumerate(((1, 1), (2, 2), (3, 6), (4, 24))):
    y = 30 + i * 50
    d.cell(190, y, 220, 42, '', 'c' if n == 1 else 'a', rx=4)
    code(d, 300, y + 21, 'n = 1: base case' if n == 1 else f'n = {n}: {n} * factorial({n - 1})', 'c' if n == 1 else 'a', 'middle')
    if i < 3: d.path(f'M410,{y + 30} H440 V{y + 62} H412', 'b', True); d.text(450, y + 46, f'returns {r}' + (f' = {n} × {r // n}' if n > 1 else ''), 'b', 'start', 13)
d.line(150, 222, 150, 34, '', True); d.text(138, 120, 'calls', 'strong', 'end', 14); d.text(138, 138, 'pile up', 'muted', 'end', 12.5)
d.line(300, 222, 300, 246, 'b', True); d.text(312, 238, 'returns 24 = 4 × 6, the answer', 'b', 'start', 13)
d.text(300, 14, 'top of the stack', 'muted', size=12.5)
C.put('functions', d, 'First the calls pile up, each waiting for the one above it. When the base case returns 1, the waiting multiplications finish from the top down: 1, 2, 6, 24.',
      before='### Output order')

d = D(640, 250, 'spl-order', 'down prints on the way in; up prints on the way out.')
for x0, t, out, going in ((10, 'down(3): print, then call', '3 2 1', True), (330, 'up(3): call, then print', '1 2 3', False)):
    d.text(x0 + 150, 14, t, 'strong', size=14)
    for i, n in enumerate((3, 2, 1, 0)):
        y = 36 + i * 44
        d.cell(x0 + 100, y, 100, 34, f'n = {n}', 'dim' if n == 0 else 'a', size=14)
        if n: d.cell(x0 + (14 if going else 236), y + 3, 50, 28, n, 'b', size=14)
    d.line(x0 + 84, 42, x0 + 84, 196, 'b' if going else '', True); d.line(x0 + 216, 196, x0 + 216, 42, '' if going else 'b', True)
    d.text(x0 + 150, 230, f'prints {out}', 'b')
C.put('functions', d, 'The left arrow is the trip down through the calls, the right arrow is the trip back. Code before the recursive call runs on the way down; code after it runs on the way back, in reverse order.',
      before='### More examples')

d = D(600, 275, 'spl-fib', 'Call tree of fib(4) with fib(2) computed twice.')
n = lambda v, k='', *kids: N(v, k, kids=list(kids))
two = lambda: n('f(2)', 'b', n('f(1)', 'c'), n('f(0)', 'c'))
tidytree(d, n('f(4)', 'a', n('f(3)', 'a', two(), n('f(1)', 'c')), two()), 110, 30, gap=92, dy=64, r=25, size=13)
C.put('functions', d, 'fib(4) needs 9 calls, and f(2) is worked out twice from scratch. For fib(40) the same waste grows to over 300 million calls.',
      [('b', 'repeated work'), ('c', 'base case')],
      before='**Hanoi in words:**')

d = D(640, 185, 'spl-hanoi', 'Towers of Hanoi with three discs in three stages.')
for f, (pegs, t) in enumerate(((((3, 2, 1), (), ()), ''), (((3,), (2, 1), ()), '3 moves'), (((), (2, 1), (3,)), '1 move'), (((), (), (3, 2, 1)), '3 moves'))):
    x0 = 8 + f * 160
    d.line(x0, 120, x0 + 142, 120)
    for p, discs in enumerate(pegs):
        cx = x0 + 24 + p * 47
        d.line(cx, 45, cx, 120); d.text(cx, 136, 'ABC'[p], 'muted', size=13)
        for h, s in enumerate(discs): d.rect(cx - 7 - s * 4.5, 102 - h * 18, 14 + s * 9, 17, 'b' if s == 3 else 'a', rx=4)
    d.text(x0 + 71, 20, ('', '1. ', '2. ', '3. ')[f] + ('start', 'top two to B', 'biggest to C', 'top two to C')[f], 'strong', size=13.5); d.text(x0 + 71, 162, t, 'muted')
C.put('functions', d, 'hanoi(3, A, C, B). Steps 1 and 3 are the two recursive calls, each moving 2 discs; step 2 is the printf line. Total: 3 + 1 + 3 = 7 moves.',
      before='Naive `fib` recomputes the same values repeatedly')

# ---------------------------------------------------------------- arrays and strings
d = D(600, 155, 'spl-array', 'int a[5] in memory with indexes and addresses; a[5] is outside.')
for i, v in enumerate((10, 20, 30, 0, 0, '?')):
    x = 70 + i * 82
    d.cell(x, 45, 82, 44, v, 'b' if i == 5 else 'a' if i < 3 else '', rx=0); code(d, x + 41, 28, f'a[{i}]', 'b' if i == 5 else 'strong', 'middle'); d.text(x + 41, 104, 1000 + 4 * i, 'muted', size=12.5)
d.text(10, 104, 'address', 'muted', 'start', 12.5); d.text(521, 128, 'not yours', 'b', size=13); d.text(275, 138, 'a[3] is at 1000 + 3 × 4 = 1012', 'strong', size=14)
C.put('arrays-strings', d, 'int a[5] = {10, 20, 30}, assuming it starts at address 1000 and an int takes 4 bytes. a[5] is simply the next 4 bytes in memory, which belong to something else.',
      before='- Indexes run from **0 to size − 1**.')

d = D(600, 210, 'spl-rowmajor', 'A 2 by 3 array as a grid and as it is stored in memory.')
for i in range(2):
    d.text(195, 45 + i * 38, f'row {i}', 'a' if i == 0 else 'b', 'end', 13)
    for j in range(3): d.cell(210 + j * 60, 26 + i * 38, 60, 38, i * 3 + j + 1, 'ab'[i], rx=0)
for j in range(3): d.text(240 + j * 60, 13, f'col {j}', 'muted', size=12.5)
for p in range(6):
    i, j = divmod(p, 3); x = 66 + p * 78
    d.cell(x, 142, 78, 38, p + 1, 'ab'[i], rx=0); code(d, x + 39, 195, f'm[{i}][{j}]', 'muted', 'middle', 12)
d.line(300, 104, 300, 139, '', True); d.text(312, 122, 'stored in one line', 'muted', 'start')
C.put('arrays-strings', d, 'The grid is how we picture m[2][3]. Memory is a single line, so the rows are placed one after another.',
      before='To reach `m[i][j]`, skip `i` full rows')

d = D(600, 190, 'spl-matmul', 'Row 0 of A times column 0 of B gives C[0][0] = 19.')
def mat(x, rows, hot, name):
    d.text(x + 50, 16, name, 'strong')
    for i, r in enumerate(rows):
        for j, v in enumerate(r): d.cell(x + j * 50, 32 + i * 44, 50, 44, v, hot(i, j), rx=0)
mat(40, ((1, 2), (3, 4)), lambda i, j: 'a' if i == 0 else '', 'A'); mat(230, ((5, 6), (7, 8)), lambda i, j: 'b' if j == 0 else '', 'B'); mat(450, ((19, 22), (43, 50)), lambda i, j: 'c' if i + j == 0 else '', 'C')
d.text(185, 76, '×', 'strong', size=20); d.text(390, 76, '=', 'strong', size=20)
d.text(300, 152, '1 × 5 + 2 × 7 = 5 + 14 = 19', 'c'); d.text(300, 175, 'k = 0 gives 1 × 5, k = 1 gives 2 × 7', 'muted')
C.put('arrays-strings', d, 'One cell of the answer needs a whole row of A and a whole column of B. The inner loop over k does exactly this sum.',
      before='`i` picks a row of $A$')

d = D(560, 205, 'spl-arrarg', 'arr in the function holds the address of a in main.')
d.panel(10, 15, 540, 80); d.panel(10, 118, 540, 74, 'dim'); d.text(24, 32, 'main', 'muted', 'start', 13); d.text(24, 135, 'double_all', 'muted', 'start', 13)
for i, v in enumerate(('1 → 2', '2 → 4', '3 → 6')): d.cell(200 + i * 84, 40, 84, 40, v, 'c', rx=0)
code(d, 180, 60, 'a', 'strong', 'end', 15); code(d, 180, 158, 'arr', 'strong', 'end', 15); d.cell(200, 139, 84, 38, '1000', 'a', rx=3); d.line(242, 139, 242, 83, 'a', True)
d.text(254, 107, 'points to a[0]', 'a', 'start', 13); code(d, 330, 158, 'n', 'strong', 'end', 15); d.cell(342, 139, 60, 38, 3, '', rx=3); d.text(416, 158, 'size must be sent', 'muted', 'start', 12.5)
C.put('arrays-strings', d, 'No elements are copied. arr holds only the address of a[0], so arr[i] *= 2 changes the numbers in main directly.',
      before='For 2-D arrays, every dimension except the first must be given:')

d = D(620, 215, 'spl-string', 'Hello stored with its null terminator, and Hi in a 10-byte array.')
for r, (s, n, nm) in enumerate((('Hello', 6, 's1[]'), ('Hi', 10, 's2[10]'))):
    y = 42 + r * 98
    code(d, 10, y + 18, nm, 'strong')
    for i in range(n):
        ch = s[i] if i < len(s) else '\\0'
        d.cell(80 + i * 52, y, 52, 36, ch, 'a' if i < len(s) else 'b' if i == len(s) else 'dim', rx=0)
d.path('M82,36 v-8 h256 v8'); d.text(210, 17, 'strlen = 5', 'a', size=13); d.path('M82,84 v8 h308 v-8'); d.text(236, 104, 'sizeof = 6', 'b', size=13)
d.text(340, 196, 'strlen = 2, sizeof = 10: the unused bytes still belong to the array', 'muted', size=12.5)
C.put('arrays-strings', d, 'String functions read until the first \\0 (amber) and ignore everything after it. sizeof looks at the whole array instead.',
      before='**Three zeros that look alike:**')

d = D(560, 205, 'spl-reverse', 'Reversing HELLO by swapping the two ends and moving inwards.')
for r, (w, i, j) in enumerate((('HELLO', 0, 4), ('OELLH', 1, 3), ('OLLEH', 2, 2))):
    y = 12 + r * 64
    for c, ch in enumerate(w): d.cell(140 + c * 50, y, 50, 36, ch, ('b' if r < 2 else 'c') if c in (i, j) else 'c' if c < i or c > j else '', rx=0)
    if i != j: code(d, 165 + i * 50, y + 48, 'i', 'b', 'middle'); code(d, 165 + j * 50, y + 48, 'j', 'b', 'middle')
    else: code(d, 265, y + 48, 'i = j', 'c', 'middle')
    d.text(410, y + 18, ('swap H and O', 'swap E and L', 'stop: i < j is false')[r], 'muted', 'start', 13)
C.put('arrays-strings', d, 'The two indexes walk towards each other and swap as they go. The middle letter stays where it is.',
      [('b', 'being swapped'), ('c', 'in its final place')], before='**Palindrome check:**')

# ---------------------------------------------------------------- pointers
d = D(560, 170, 'spl-ptr', 'p holds 1000, the address of x, and x holds 10.')
box(d, 110, 50, 1000, 'p', 'address 2000', 'a', 90, 46); box(d, 350, 50, '10', 'x', 'address 1000', 'c', 90, 46); d.line(200, 73, 348, 73, 'a', True); d.text(274, 58, 'points to', 'muted', size=13)
d.text(155, 138, 'p is 1000, &p is 2000', 'a', size=13); d.text(395, 138, '*p and x are both 10, &x is 1000', 'c', size=13)
C.put('pointers', d, 'A pointer is an ordinary variable whose value happens to be an address. Following the arrow is what *p does. The addresses here are made up.',
      before='**An everyday picture:**')

d = D(600, 185, 'spl-arith', 'p, p + 1 and p + 2 point to consecutive ints, 4 bytes apart.')
for i, v in enumerate((10, 20, 30, 40, 50)):
    x = 80 + i * 88
    d.cell(x, 78, 88, 42, v, 'a' if i < 3 else '', rx=0); d.text(x + 44, 136, 1000 + 4 * i, 'muted', size=12.5)
    if i < 3: code(d, x + 44, 22, ('p', 'p + 1', 'p + 2')[i], 'a', 'middle', 14); d.line(x + 44, 34, x + 44, 75, 'a', True)
d.text(12, 136, 'address', 'muted', 'start', 12.5); d.text(300, 168, '*(p + 2) is 30, the same as a[2]', 'strong', size=14)
C.put('pointers', d, 'p + 1 means "the next int", not "the next byte", so the address grows by 4. The compiler does this multiplication for you.',
      before='Allowed: pointer + integer, pointer − integer')

d = D(620, 185, 'spl-starpp', 'Starting point, then the effect of *p++ and of (*p)++.')
for x, t, vs, pi, k in ((15, 'start', (10, 20), 0, ''), (230, '*p++', (10, 20), 1, 'a'), (445, '(*p)++', (11, 20), 0, 'b')):
    code(d, x + 75, 16, t, k or 'strong', 'middle', 15)
    for i, v in enumerate(vs): d.cell(x + i * 75, 38, 75, 42, v, 'b' if v == 11 else '', rx=0)
    d.line(x + 37 + pi * 75, 120, x + 37 + pi * 75, 83, 'a' if k == 'a' else '', True); code(d, x + 37 + pi * 75, 132, 'p', 'a' if k == 'a' else 'strong', 'middle', 15)
    d.text(x + 75, 165, ('', 'gives 10, p moves', 'gives 10, value grows')[(x - 15) // 215], 'muted', size=13)
C.put('pointers', d, 'Without brackets, ++ belongs to the pointer, so p moves. With brackets, ++ belongs to the value, so the number in the array changes. Both expressions give the old value, 10.',
      before='With `int a[] = {10, 20}; int *p = a;`')

d = D(600, 205, 'spl-strptr', 's is an array holding its own letters; t is a pointer to a read-only literal.')
code(d, 40, 48, 's', 'strong', 'middle', 15); code(d, 40, 140, 't', 'strong', 'middle', 15)
for i, ch in enumerate(('H', 'e', 'l', 'l', 'o', '\\0')):
    d.cell(70 + i * 46, 30, 46, 36, ch, 'c', rx=0); d.cell(250 + i * 46, 122, 46, 36, ch, 'dim', rx=0)
d.text(360, 48, 'your own copy: you may change it', 'c', 'start', 13); d.cell(70, 122, 90, 36, 'address', 'a', rx=3, size=14); d.line(160, 140, 248, 140, 'a', True)
d.text(388, 180, 'read-only text inside the program', 'muted', size=13); d.text(115, 180, 'you may change t', 'a', size=13)
C.put('pointers', d, 's is six bytes that belong to you. t is only an arrow: you can point it at another string, but you must not write to the letters it points to.',
      before='**Counting length with pointers:**')

d = D(600, 130, 'spl-pp', 'pp points to p, which points to x.')
box(d, 40, 42, 2000, 'pp', 'address 3000', 'b', 90, 42); box(d, 250, 42, 1000, 'p', 'address 2000', 'a', 90, 42); box(d, 460, 42, '5', 'x', 'address 1000', 'c', 90, 42)
d.line(130, 63, 248, 63, 'b', True); d.line(340, 63, 458, 63, 'a', True); code(d, 190, 48, '*pp', 'b', 'middle'); code(d, 400, 48, '**pp', 'a', 'middle')
C.put('pointers', d, 'Each star follows one arrow. *pp takes you to p, and **pp takes you one step further, to x.',
      before='They are used for 2-D dynamic arrays')

d = D(560, 190, 'spl-days', 'An array of three pointers, each pointing to a string.')
for i, w in enumerate(('Mon', 'Tue', 'Wed')):
    y = 18 + i * 54
    code(d, 40, y + 20, f'days[{i}]', 'strong'); d.cell(125, y, 70, 40, '', 'a', rx=0); d.dot(160, y + 20, 'a'); d.line(160, y + 20, 298, y + 20, 'a', True)
    for j, ch in enumerate((*w, '\\0')): d.cell(300 + j * 48, y + 2, 48, 36, ch, 'c' if i == 1 and j == 0 else 'dim' if j == 3 else '', rx=0)
d.text(328, 181, 'days[1][0] is T', 'c', size=13)
C.put('pointers', d, 'The array holds three addresses, not three words. The first index picks a string and the second picks a letter in it. argv has exactly this shape.',
      before='## 6. const and pointers')

d = D(620, 185, 'spl-bad', 'Null, wild and dangling pointers.')
for i, (t, v, k, s1, s2) in enumerate((('NULL pointer', 'NULL', '', 'points nowhere,', 'on purpose'), ('wild pointer', '???', 'b', 'never set:', 'points anywhere'), ('dangling pointer', '1000', 'b', 'the memory there', 'is no longer yours'))):
    x = 10 + i * 205
    d.text(x + 95, 14, t, 'strong', size=14); d.cell(x + 10, 50, 62, 38, v, k, rx=3, size=14); code(d, x + 41, 38, 'p', 'strong', 'middle')
    if i: d.line(x + 72, 69, x + 118, 69, 'b', True, True); d.cell(x + 120, 50, 62, 38, ('', '?', 'freed')[i], 'dim', rx=3, size=14)
    else: d.line(x + 72, 69, x + 110, 69); d.line(x + 110, 57, x + 110, 81); d.line(x + 116, 62, x + 116, 76)
    d.text(x + 95, 120, s1, 'muted', size=13); d.text(x + 95, 138, s2, 'muted', size=13); d.text(x + 95, 165, ('easy to test for', 'cannot be tested', 'cannot be tested')[i], 'c' if i == 0 else 'b', size=13)
C.put('pointers', d, 'Only the NULL pointer can be recognised with an if. The other two look like normal addresses, which is why setting unused pointers to NULL is such a good habit.',
      before='```c\nint *bad(void) {')

# ---------------------------------------------------------------- structures and unions
d = D(600, 185, 'spl-struct', 'An array of Student structures, with one opened up to show its members.')
for i in range(4): d.cell(90 + i * 105, 32, 105, 40, ('class[0]', 'class[1]', 'class[2]', '…')[i], 'a' if i == 1 else '', rx=0, size=14)
d.path('M195,74 L90,116'); d.path('M300,74 L510,116')
for x, w, n, v in ((90, 90, 'id', '102'), (180, 230, 'name', 'Tanvir'), (410, 100, 'cgpa', '3.50')): d.cell(x, 118, w, 40, v, 'c', rx=0, size=14); code(d, x + w / 2, 172, n, 'muted', 'middle')
d.text(300, 14, 'struct Student class[60]', 'strong', size=14)
C.put('structures-unions', d, 'Read class[1].name from left to right: take the array, pick element 1, then open it and take the member called name.',
      before='```c\nstruct Date { int day, month, year; };')

d = D(560, 165, 'spl-arrow', 'ptr points to s1; the arrow operator follows the pointer and picks a member.')
box(d, 50, 62, 1000, 'ptr', 'address 2000', 'a', 90, 42); d.line(140, 83, 268, 83, 'a', True); code(d, 204, 68, '->', 'a', 'middle', 15)
code(d, 395, 20, 's1', 'strong', 'middle')
for x, w, n, v, k in ((270, 70, 'id', '101', 'c'), (340, 100, 'name', 'Rina', ''), (440, 80, 'cgpa', '3.75', '')): d.cell(x, 62, w, 42, v, k, rx=0, size=14); code(d, x + w / 2, 47, n, 'muted', 'middle')
code(d, 280, 148, 'ptr->id  is  (*ptr).id  is  s1.id', 'c', 'middle', 14)
C.put('structures-unions', d, 'The arrow operator does two things at once: it follows the pointer to the structure and then picks a member.',
      before='`ptr->member` is shorthand for')

d = D(620, 200, 'spl-padding', 'struct A takes 12 bytes with 6 bytes of padding; struct B takes 8 bytes with 2.')
for r, (nm, cs) in enumerate((('struct A', 'c...iiiid...'), ('struct B', 'iiiicd..'))):
    y = 28 + r * 84
    d.text(10, y + 19, nm, 'strong', 'start', 14)
    for i, ch in enumerate(cs): d.cell(90 + i * 42, y, 42, 38, '' if ch == '.' else ch, {'.': 'dim', 'i': 'a', 'c': 'b', 'd': 'c'}[ch], rx=0); d.text(111 + i * 42, y + 50, i, 'muted', size=12)
d.text(440, 131, '8 bytes: small members', 'strong', 'start', 13); d.text(440, 149, 'share one gap', 'muted', 'start', 13); d.text(342, 13, '12 bytes: 6 used, 6 wasted', 'strong', size=13)
C.put('structures-unions', d, 'Each square is one byte, with its offset below. The int must start at a multiple of 4, so in struct A the lone char before it forces 3 empty bytes.',
      [('b', 'char c'), ('a', 'int i'), ('c', 'char d'), ('dim', 'padding')], before='In `struct A`, `c` takes 1 byte')

d = D(600, 205, 'spl-union', 'In a structure i, f and c sit side by side; in a union they overlap.')
d.text(160, 14, 'structure: side by side', 'strong', size=14); d.text(465, 14, 'union: on top of each other', 'strong', size=14)
for x, w, s, k in ((15, 112, 'i', 'a'), (127, 112, 'f', 'b'), (239, 28, 'c', 'c')): d.cell(x, 72, w, 42, s, k, rx=0)
for i in range(3): d.rect(267 + i * 28, 72, 28, 42, 'dim', rx=0)
for r, (n, s, k) in enumerate(((4, 'i', 'a'), (4, 'f', 'b'), (1, 'c', 'c'))): d.cell(405, 34 + r * 42, 30 * n, 36, s, k, rx=0)
d.line(405, 26, 405, 166, '', dash=True); d.line(525, 26, 525, 166, '', dash=True)
d.text(182, 135, '12 bytes, 3 separate values', 'muted'); d.text(465, 180, 'the same 4 bytes, 1 value', 'muted')
C.put('structures-unions', d, 'In the union all three members begin at the same address. Writing v.f therefore destroys whatever v.i held.',
      before='| | Structure | Union |')

# ---------------------------------------------------------------- dynamic memory
d = D(600, 275, 'spl-layout', 'Memory of a running program: code, globals, heap growing up, stack growing down.')
for y, h, s, k, t in ((12, 50, 'stack', 'a', 'local variables, parameters'), (62, 88, '', 'dim', ''), (150, 50, 'heap', 'b', 'malloc, calloc, realloc'), (200, 32, 'globals and statics', 'c', 'exist for the whole run'), (232, 32, 'program code', '', 'your compiled functions')):
    d.panel(170, y, 190, h, k, 0)
    if s: d.text(265, y + h / 2, s, k or 'strong'); d.text(376, y + h / 2, t, 'muted', 'start', 13)
d.line(235, 62, 235, 94, 'a', True); d.line(295, 150, 295, 118, 'b', True); d.text(376, 106, 'free space between them', 'muted', 'start', 13)
d.text(156, 20, 'high addresses', 'muted', 'end', 12.5); d.text(156, 256, 'low addresses', 'muted', 'end', 12.5)
C.put('dynamic-memory', d, 'The usual layout of a running program. The stack grows with each function call and shrinks on each return. The heap grows only when you ask for memory.',
      before='**An everyday picture:** the stack')

d = D(620, 245, 'spl-malloc', 'arr on the stack points to a block on the heap; after free the block is gone but arr still holds the address.')
d.text(100, 14, 'stack', 'a', size=14); d.text(400, 14, 'heap', 'b', size=14)
for r, (t, v, k, vs, kk) in enumerate((('after malloc', '5000', 'a', '????', ''), ('after the loop', '5000', 'a', '0149', 'c'), ('after free', '5000', 'b', '    ', 'dim'))):
    y = 34 + r * 70
    d.cell(60, y, 80, 38, v, k, rx=3); code(d, 48, y + 19, 'arr', 'strong', 'end'); d.line(140, y + 19, 278, y + 19, 'b' if r == 2 else 'a', True, r == 2)
    for i, c in enumerate(vs): d.cell(280 + i * 58, y, 58, 38, c.strip(), kk, rx=0)
    d.text(524, y + 19, t, 'muted', 'start', 13)
d.text(209, 182, 'dangling', 'b', size=12.5)
C.put('dynamic-memory', d, 'The program above with n = 4. malloc gives a block full of garbage, the loop fills it, and free returns it. Notice that arr itself is the same in all three rows.',
      before='**Read the `malloc` line in three parts:**')

d = D(600, 205, 'spl-realloc', 'realloc finds no room after the block, so it copies the data to a larger block elsewhere.')
d.text(12, 50, 'before', 'strong', 'start', 14); d.text(12, 142, 'after', 'strong', 'start', 14)
for i in range(4): d.cell(85 + i * 36, 32, 36, 36, (0, 1, 4, 9)[i], 'a', rx=0)
d.cell(229, 32, 76, 36, 'in use', '', rx=0, size=13); d.rect(305, 32, 288, 36, 'dim', rx=0); d.text(449, 50, 'free', 'muted')
d.rect(85, 124, 144, 36, 'dim', rx=0); d.text(157, 142, 'freed', 'muted'); d.cell(229, 124, 76, 36, 'in use', '', rx=0, size=13)
for i in range(8): d.cell(305 + i * 36, 124, 36, 36, (0, 1, 4, 9, '?', '?', '?', '?')[i], 'c' if i < 4 else 'b', rx=0)
d.line(160, 70, 372, 121, 'a', True); d.text(215, 104, 'copied', 'a', 'end', 13); d.text(449, 180, 'new address, twice the size', 'muted')
C.put('dynamic-memory', d, 'The block cannot grow where it is, because the memory after it is in use. realloc copies the old values and returns the new address. The added half holds garbage.',
      before='Assigning `arr = realloc(arr, …)` directly')

d = D(560, 215, 'spl-dyn2d', 'm points to an array of row pointers, each pointing to a row of ints.')
code(d, 50, 84, 'm', 'strong', 'middle', 15); d.cell(20, 98, 60, 38, '', 'b', rx=3); d.dot(50, 117, 'b'); d.path('M50,117 H110 V37 H148', 'b', True)
for i in range(3):
    y = 18 + i * 62
    d.cell(150, y, 64, 38, '', 'a', rx=0); d.dot(182, y + 19, 'a'); d.line(182, y + 19, 308, y + 19, 'a', True); code(d, 182, y + 50, f'm[{i}]', 'muted', 'middle', 12)
    for j in range(4): d.cell(310 + j * 54, y, 54, 38, 7 if (i, j) == (1, 2) else '', 'c' if (i, j) == (1, 2) else '', rx=0)
d.text(418, 205, 'm[1][2] is 7', 'c', size=14)
C.put('dynamic-memory', d, 'For 3 rows and 4 columns there are 4 blocks: one for the row pointers and one per row. Each malloc needs its own free.',
      before='The rows must be freed first.')

d = D(600, 130, 'spl-nodes', 'Three heap nodes linked by next pointers, ending in NULL.')
code(d, 40, 28, 'head', 'strong', 'middle'); d.cell(15, 42, 50, 40, '', 'b', rx=3); d.dot(40, 62, 'b'); d.line(40, 62, 103, 62, 'b', True)
for i, v in enumerate((10, 20, 30)):
    x = 105 + i * 155
    d.cell(x, 42, 56, 40, v, 'a', rx=0); d.cell(x + 56, 42, 50, 40, '', '', rx=0); d.dot(x + 81, 62); d.line(x + 81, 62, x + (153 if i < 2 else 131), 62, '', True)
    code(d, x + 28, 97, 'data', 'muted', 'middle', 12); code(d, x + 81, 97, 'next', 'muted', 'middle', 12)
d.text(552, 62, 'NULL', 'strong', 'start', 13); d.text(310, 120, 'each node came from its own malloc', 'muted', size=13)
C.put('dynamic-memory', d, 'The nodes can be anywhere on the heap. Only the next pointers keep them in order, so losing one arrow loses every node after it.',
      before='The full set of linked-list operations')

d = D(600, 215, 'spl-leak', 'p moves to a second block, so the first block is leaked.')
for x0, t in ((10, 'after the first malloc'), (310, 'after the second malloc')):
    d.text(x0 + 140, 14, t, 'strong', size=14); d.cell(x0 + 10, 88, 50, 38, '', 'a', rx=3); code(d, x0 + 35, 74, 'p', 'strong', 'middle')
d.dot(45, 107, 'a'); d.dot(345, 107, 'a')
d.cell(150, 45, 130, 40, 'block 1', 'c', size=14); d.line(45, 107, 148, 68, 'a', True)
d.cell(450, 45, 130, 40, 'block 1', 'b', size=14); d.cell(450, 128, 130, 40, 'block 2', 'c', size=14); d.line(345, 107, 448, 146, 'a', True)
d.text(515, 101, 'leaked: no arrow left', 'b', size=13); d.text(300, 200, 'fix: call free(p) before giving p a new block', 'strong', size=14)
C.put('dynamic-memory', d, 'A heap block with no arrow pointing at it can never be used or freed. Drawing the arrows after each line is the surest way to find a leak in an exam question.',
      before='Nothing points to the first block any more')

# ---------------------------------------------------------------- files
d = D(600, 140, 'spl-buffer', 'Output goes from the program to a buffer in memory, and from there to disk.')
d.cell(15, 45, 120, 48, 'program', 'a'); d.cell(235, 45, 130, 48, 'buffer', 'b'); d.cell(465, 45, 120, 48, 'file on disk', 'c', size=14)
d.line(135, 69, 233, 69, 'a', True); d.line(365, 69, 463, 69, 'b', True); d.text(184, 54, 'fprintf', 'a', size=13); d.text(414, 54, 'fclose', 'b', size=13)
d.text(184, 86, 'many, small', 'muted', size=12); d.text(414, 86, 'few, large', 'muted', size=12); d.text(300, 110, 'in memory', 'muted', size=12.5); d.text(300, 130, 'also written when it is full, or by fflush', 'muted', size=12.5)
C.put('file-handling', d, 'fprintf usually puts the text in the buffer only. It is certain to be in the file after fflush or fclose.',
      before='**Why must you close a file?**')

d = D(600, 210, 'spl-modes', 'Opening a file that contains ABC with r, w and a.')
for r, (m, cells, pos, t, k) in enumerate((('"r"', 'ABC', 0, 'kept, read from the start', 'a'), ('"w"', '', 0, 'erased, write from the start', 'b'), ('"a"', 'ABC', 3, 'kept, write at the end', 'c'))):
    y = 15 + r * 64
    code(d, 30, y + 18, m, 'strong', 'middle', 16)
    for i in range(5): d.cell(80 + i * 48, y, 48, 36, cells[i:i + 1], 'a' if cells[i:i + 1] else 'dim', rx=0)
    d.line(80 + pos * 48, y + 58, 80 + pos * 48, y + 39, 'b', True); d.text(345, y + 18, t, k, 'start', 14)
C.put('file-handling', d, 'The same file, already containing ABC, opened in the three basic modes. The amber arrow marks where reading or writing begins.',
      before='Add `b` for binary files:')

d = D(620, 285, 'spl-feof', 'The feof loop processes the last line twice; testing fgets does not.')
for x0, t, rows in ((10, 'while (!feof(fp))', (('feof? no', ''), ('read line 1, use it', 'c'), ('feof? no', ''), ('read line 2, use it', 'c'), ('feof? still no', 'b'), ('read fails, line 2 used again', 'b'), ('feof? yes, stop', ''))),
                    (325, 'while (fgets(...) != NULL)', (('read line 1: worked', ''), ('use it', 'c'), ('read line 2: worked', ''), ('use it', 'c'), ('read: NULL, stop', '')))):
    code(d, x0 + 140, 16, t, 'strong', 'middle')
    for i, (s, k) in enumerate(rows): d.cell(x0, 34 + i * 35, 280, 29, s, k, rx=4, size=13.5)
C.put('file-handling', d, 'A file with two lines, each ending in a newline. feof reports that a read has already failed; it cannot see that the next one will. So always test the read itself.',
      before='## 3. Binary files')

d = D(620, 165, 'spl-seek', 'Records of 60 bytes each; fseek to byte 240 lands at the 5th record.')
for i in range(6):
    x = 20 + i * 96
    d.cell(x, 55, 96, 42, f'record {i}', 'c' if i == 4 else '', rx=0, size=13.5); d.text(x + 2, 112, 60 * i, 'muted', 'middle' if i else 'start', 12.5)
d.path('M20,50 V30 H404 V52', 'a', True); d.text(212, 16, 'skip 4 × 60 = 240 bytes', 'a', size=14); d.text(310, 142, 'the 5th record is number 4, because the numbering starts at 0', 'muted', size=13)
C.put('file-handling', d, 'struct Student typically takes 60 bytes (4 + 50 + 2 of padding + 4). fseek jumps straight to byte 240 without reading the records before it.',
      before='To reach the $n$-th record')

d = D(600, 160, 'spl-textbin', 'The number 12345 as five characters in a text file and four bytes in a binary file.')
for r, (t, cs, k, s) in enumerate((('text', ("'1'", "'2'", "'3'", "'4'", "'5'"), 'a', '5 bytes, one per digit'), ('binary', ('39', '30', '00', '00'), 'b', '4 bytes, always'))):
    y = 15 + r * 66
    d.text(15, y + 19, t, 'strong', 'start')
    for i, c in enumerate(cs): d.cell(90 + i * 56, y, 56, 38, c, k, rx=0, size=14)
    d.text(390, y + 19, s, 'muted', 'start', 13.5)
d.text(202, 138, 'hex bytes of 12345 = 0x3039, lowest byte first', 'muted', size=12.5)
C.put('file-handling', d, 'The int 12345 written with fprintf and with fwrite. A text editor can show the first. In the second it would show the characters 9 and 0 followed by unprintable bytes.',
      before='## Summary')

# ---------------------------------------------------------------- preprocessor
d = D(600, 235, 'spl-macro', 'The bad macro multiplies 3 by 2 first; the good macro adds first.')
for x0, t, s, rows, k, r in ((10, 'x * x', 'SQ_BAD(2 + 3)', ('2 + 3 * 2 + 3', '2 + 6 + 3'), 'b', '11'), (310, '((x) * (x))', 'SQUARE(2 + 3)', ('((2 + 3) * (2 + 3))', '5 * 5'), 'c', '25')):
    code(d, x0 + 140, 20, s, 'strong', 'middle', 15); d.text(x0 + 152, 48, 'paste', 'muted', 'start', 12.5); d.line(x0 + 140, 34, x0 + 140, 64, '', True)
    for i, v in enumerate(rows): d.rect(x0 + 40, 67 + i * 58, 200, 34, 'a' if i == 0 else ''); code(d, x0 + 140, 84 + i * 58, v, 'a' if i == 0 else '', 'middle'); d.line(x0 + 140, 101 + i * 58, x0 + 140, 122 + i * 58, '', True)
    d.cell(x0 + 100, 183, 80, 38, r, k)
C.put('preprocessor', d, 'The preprocessor only pastes text. On the left, the pasted 3 * 2 binds tighter than the additions around it. On the right, the brackets keep each 2 + 3 together.',
      before='```c\n#define DOUBLE_BAD(x)')

d = D(600, 205, 'spl-guard', 'First include keeps the contents; second include skips them.')
for r, (t, q, a, k, s) in enumerate((('1st #include', 'STUDENT_H defined?', 'no', 'c', 'define it, keep contents'), ('2nd #include', 'STUDENT_H defined?', 'yes', 'dim', 'skip to #endif'))):
    y = 50 + r * 100
    d.cell(8, y - 20, 116, 40, t, 'a', size=13.5); d.line(124, y, 148, y, '', True); rel(d, 250, y, q, w=200, h=76); d.line(350, y, 393, y, '', True); d.text(370, y - 13, a, 'strong', size=13); d.cell(395, y - 20, 198, 40, s, k, size=13.5)
C.put('preprocessor', d, 'The same header included twice in one source file. The name STUDENT_H works as a note saying "already done".',
      before='`#pragma once` does the same thing')

d = D(620, 240, 'spl-multi', 'main.c and student.c both include student.h, are compiled separately and then linked.')
d.cell(20, 92, 110, 44, 'student.h', 'b', size=14)
for y, f in ((28, 'main'), (156, 'student')):
    d.cell(180, y, 100, 44, f'{f}.c', 'a', size=14); d.cell(345, y, 100, 44, f'{f}.o', '', size=14); d.line(280, y + 22, 343, y + 22, '', True); d.text(311, y + 8, 'compile', 'muted', size=12)
d.line(110, 92, 178, 54, 'b', True, True); d.line(110, 136, 178, 174, 'b', True, True); d.text(75, 76, 'included by both', 'muted', size=12)
d.cell(505, 92, 95, 44, 'app', 'c'); d.line(445, 54, 506, 90, '', True); d.line(445, 174, 506, 138, '', True); d.text(470, 114, 'link', 'muted', size=12.5)
d.text(230, 86, 'calls print_student', 'muted', size=12); d.text(230, 214, 'defines print_student', 'muted', size=12)
C.put('preprocessor', d, 'While compiling main.c, the compiler sees only the promise in student.h that print_student exists. The linker later connects the call in main.o to the real function in student.o.',
      before='**Why not put definitions in the header?**')

d = D(560, 215, 'spl-argv', 'argv for ./app hello 42: three strings and a final NULL.')
for i, w in enumerate(('./app', 'hello', '42', None)):
    y = 12 + i * 48
    code(d, 70, y + 18, f'argv[{i}]', 'strong'); d.cell(155, y, 64, 36, 'NULL' if w is None else '', 'a' if w else 'dim', rx=0, size=13)
    if w:
        d.dot(187, y + 18, 'a'); d.line(187, y + 18, 288, y + 18, 'a', True)
        for j, ch in enumerate((*w, '\\0')): d.cell(290 + j * 40, y, 40, 36, ch, 'dim' if ch == '\\0' else '', rx=0, size=14)
d.path('M58,14 h-8 v128 h8'); d.text(40, 70, 'argc', 'b', 'end', 13); d.text(40, 88, '= 3', 'b', 'end', 13)
d.text(420, 126, 'text, not a number', 'b', 'start', 12.5)
C.put('preprocessor', d, 'The shell splits the command at the spaces and hands your program an array of strings. Even 42 arrives as the characters 4 and 2.',
      before='## Summary')

print(C.count, 'figures placed')
