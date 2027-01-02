"""Whiteboard figures for the Demo Class Prep pages. Run after editing: python3 scripts/figures/demo_class.py

Each figure is kept simple enough to copy by hand onto a whiteboard. On first run a figure
replaces its {{id}} placeholder in the page; later runs replace the figure where it stands."""
import math

from _place import Course
from dg import D, N, bintree
from _code import diamond, uml, isa

C = Course('demo-class')


def put(page, d, cap, legend=None):
    C.put(page, d, cap, legend, instead='{{' + d.id + '}}')


def steps(d, y, items, w, gap, h=44, kind='a', x=8, size=14):
    """Boxes in a row joined by arrows."""
    for i, s in enumerate(items):
        cx = x + i * (w + gap)
        d.cell(cx, y, w, h, s, kind[i % len(kind)] if kind else '', size=size)
        if i:
            d.line(cx - gap, y + h / 2, cx - 2, y + h / 2, '', True)


# ---------------------------------------------------------------- OOP
P = 'object-oriented-programming'
d = D(440, 220, 'demo-diamond', 'The diamond: B and C inherit from A, and D inherits from both B and C.')
for x, y, n, k, w in ((220, 30, 'A', '', 45), (95, 110, 'B: show() prints B', 'a', 80), (345, 110, 'C: show() prints C', 'b', 80), (220, 190, 'D', 'c', 45)):
    d.cell(x - w, y - 20, 2 * w, 40, n, k, size=14)
for p, q in (((100, 90), (185, 52)), ((340, 90), (255, 52)), ((185, 168), (110, 132)), ((255, 168), (330, 132))):
    d.line(*p, *q, '', True)
d.text(275, 191, 'show() = ?', 'strong', 'start', 14)
put(P, d, 'D gets show() from two parents. Which one should it use?')

d = D(560, 215, 'demo-poly', 'One call s.area() reaches Circle or Square, which each run their own version.')
d.cell(200, 8, 160, 42, 'Shape: area()', ''); isa(d, 130, 95, 280, 50); isa(d, 430, 95, 280, 50)
d.cell(40, 95, 180, 42, 'Circle: 3.14 × r × r', 'a', size=14); d.cell(340, 95, 180, 42, 'Square: side × side', 'b', size=14)
d.text(130, 190, 's.area()  →  3.14', 'a'); d.text(430, 190, 's.area()  →  4.0', 'b')
d.line(130, 176, 130, 140, 'a', True); d.line(430, 176, 430, 140, 'b', True)
put(P, d, 'The same call, s.area(), runs different code. The real object decides which.')

# ---------------------------------------------------------------- discrete maths
P = 'discrete-mathematics'
d = D(440, 130, 'demo-pigeon', 'Four dots in three boxes: one box has two.')
for i, n in enumerate((1, 2, 1)):
    x = 40 + i * 130
    d.cell(x, 20, 100, 70, '', 'b' if n == 2 else '')
    for j in range(n): d.dot(x + 50 + (j - (n - 1) / 2) * 34, 55, 'b' if n == 2 else 'a', 9)
    d.text(x + 50, 110, f'box {i + 1}', 'muted')
put(P, d, '4 items, 3 boxes. However you place them, one box gets at least 2.')

d = D(400, 200, 'demo-hand', 'Graph with edges AB, AC, AD and BC. Degrees 3, 2, 2, 1.')
n = {'A': (200, 90, 'A', 'b'), 'B': (80, 40, 'B', ''), 'C': (80, 150, 'C', ''), 'D': (320, 90, 'D', 'b')}
d.graph(n, [('A', 'B'), ('A', 'C'), ('A', 'D'), ('B', 'C')], r=20)
for k, x, y, v in (('A', 200, 128, 3), ('B', 30, 40, 2), ('C', 30, 150, 2), ('D', 365, 90, 1)): d.text(x, y, v, 'strong')
put(P, d, 'The number beside each vertex is its degree. Amber vertices have an odd degree.')

d = D(400, 250, 'demo-euler', 'The house drawing with degrees: roof 2, middle corners 4, bottom corners 3.')
n = {'T': (200, 35, '2', ''), 'L': (110, 110, '4', ''), 'R': (290, 110, '4', ''), 'l': (110, 215, '3', 'b'), 'r': (290, 215, '3', 'b')}
d.graph(n, [('T', 'L'), ('T', 'R'), ('L', 'R'), ('L', 'l'), ('R', 'r'), ('l', 'r'), ('L', 'r'), ('R', 'l')], r=18)
d.text(60, 215, 'start', 'b'); d.text(338, 215, 'end', 'b')
put(P, d, 'The number in each corner is how many lines meet there. Start at one odd corner and finish at the other.')

# ---------------------------------------------------------------- data structures
P = 'data-structures'
d = D(480, 185, 'demo-arrins', 'Inserting 15 at index 1: 30 and 20 move right, then 15 goes in.')
d.text(8, 42, 'before', 'muted', 'start'); d.row(90, 22, [10, 20, 30, ''], ['', '', '', 'dim'], cw=70)
d.text(8, 142, 'after', 'muted', 'start'); d.row(90, 122, [10, 15, 20, 30], ['', 'b', '', ''], cw=70, idx=0)
d.line(195, 64, 262, 119, 'a', True); d.line(265, 64, 332, 119, 'a', True)
d.text(330, 82, '① 30 moves first', 'a', 'start', 13); d.text(205, 102, '②', 'a', size=13); d.text(128, 102, '③ put 15', 'b', size=13)
put(P, d, 'Insert 15 at index 1. Move the last item first, so nothing is overwritten.')

d = D(380, 200, 'demo-tree', 'Tree with root A, children B and C; B has D and E; C has right child F.')
bintree(d, N('A', 'b', N('B', '', N('D'), N('E')), N('C', '', None, N('F'))), 190, 30, 92, dy=68, r=20)
put(P, d, 'The tree used for all four orders. F is the right child of C.')

# ---------------------------------------------------------------- algorithms
P = 'algorithms'
d = D(500, 265, 'demo-bs', 'Binary search for 40: mid 19, then 31, then 40.')
v = [3, 8, 12, 19, 25, 31, 40, 47]
for r, (lo, hi, m, t) in enumerate(((0, 7, 3, '19 < 40: drop the left half'), (4, 7, 5, '31 < 40: drop the left part'), (6, 7, 6, 'found 40'))):
    y = 26 + r * 82
    d.text(250, y - 12, t, 'c' if r == 2 else 'strong', size=14)
    d.row(38, y, v, [('c' if r == 2 else 'b') if i == m else '' if lo <= i <= hi else 'dim' for i in range(8)], cw=53, idx=0 if r == 2 else None)
put(P, d, 'Amber is the middle, and dashed boxes are already thrown away.')

d = D(460, 300, 'demo-ms', 'Merge sort on 38, 27, 43, 3: split to single items, then merge in order.')
def grp(y, gs, kind):
    xs = []
    for x, vs in gs: d.row(x, y, vs, [kind] * len(vs), cw=46, ch=36); xs.append((x + 23 * len(vs)))
    return xs
L = [grp(8, [(138, [38, 27, 43, 3])], 'a'), grp(72, [(88, [38, 27]), (280, [43, 3])], 'a'), grp(132, [(60, [38]), (162, [27]), (252, [43]), (354, [3])], ''),
     grp(196, [(88, [27, 38]), (280, [3, 43])], 'c'), grp(256, [(138, [3, 27, 38, 43])], 'c')]
Y = (8, 72, 132, 196, 256)
for a, b, pairs in ((0, 1, ((0, 0), (0, 1))), (1, 2, ((0, 0), (0, 1), (1, 2), (1, 3))), (2, 3, ((0, 0), (1, 0), (2, 1), (3, 1))), (3, 4, ((0, 0), (1, 0)))):
    for p, q in pairs: d.line(L[a][p], Y[a] + 36, L[b][q], Y[b] - 2, '', True)
d.text(8, 90, 'split', 'a', 'start'); d.text(8, 214, 'merge', 'c', 'start')
put(P, d, 'Blue: split until each piece has one item. Teal: join the pieces back in order.')

def five(ident, title, nums, cap, tree=None):
    d = D(420, 220, ident, title)
    pos = {'A': (210, 35), 'B': (110, 110), 'C': (310, 110), 'D': (110, 185), 'E': (310, 185)}
    d.graph({k: (*p, k, 'b' if k == 'A' else '') for k, p in pos.items()}, [('A', 'B', 'a'), ('A', 'C', 'a'), ('B', 'D', 'a'), ('C', 'E', 'a')], r=20)
    for k, v in nums.items():
        x, y = pos[k]; d.text(x + (34 if k in 'ACE' else -34), y, v, 'strong')
    if ident == 'demo-bfs':
        for y, t in ((35, 'level 0'), (110, 'level 1'), (185, 'level 2')): d.text(8, y, t, 'muted', 'start')
    put(P, d, cap)
five('demo-bfs', 'BFS from A visits A, B, C, D, E in order.', dict(A=1, B=2, C=3, D=4, E=5), 'The numbers show the BFS order: one level at a time.')
five('demo-dfs', 'DFS from A visits A, B, D, C, E in order.', dict(A=1, B=2, D=3, C=4, E=5), 'The numbers show the DFS order: down the left side first, then back to A.')

d = D(440, 215, 'demo-dijk', 'Directed graph: A to B 4, A to C 2, C to B 1, B to D 5, C to D 8.')
n = {'A': (50, 105, 'A', 'b'), 'B': (200, 40, 'B', ''), 'C': (200, 170, 'C', ''), 'D': (370, 105, 'D', 'c')}
d.graph(n, [('A', 'B', '', '4'), ('A', 'C', 'a', '2'), ('C', 'B', 'a', '1'), ('B', 'D', 'a', '5'), ('C', 'D', '', '8')], r=20, directed=True)
for x, y, t in ((50, 142, '0'), (200, 10, '3'), (200, 204, '2'), (370, 142, '8')): d.text(x, y, t, 'c')
put(P, d, 'The numbers in teal are the final costs from A. The blue arrows are the cheapest way to D.')

d = D(520, 240, 'demo-greedy', 'Five classes as bars on a time line; P, R and T are taken.')
X = lambda t: 60 + t * 46
for t in range(0, 10):
    d.line(X(t), 18, X(t), 200, '', dash=True); d.text(X(t), 220, t, 'muted')
for i, (nme, s, f, ok) in enumerate((('P', 1, 3, 1), ('Q', 2, 5, 0), ('R', 4, 6, 1), ('S', 5, 8, 0), ('T', 7, 9, 1))):
    y = 22 + i * 36
    d.text(28, y + 13, nme, 'strong'); d.cell(X(s), y, X(f) - X(s), 27, 'take' if ok else 'skip', 'c' if ok else 'dim', size=13)
put(P, d, 'Sorted by finish time. Take a class if it starts after the last chosen one ends.')

# ---------------------------------------------------------------- databases
P = 'database-systems'
d = D(600, 215, 'demo-er', 'Student enrols in Course, many to many, with a grade on the relationship.')
ov = lambda x, y, t, key=0: (d.ellipse(x, y, 46, 19, '', 'front'), d.rich(x, y, f'<tspan text-decoration="underline">{t}</tspan>' if key else t, size=14))
for x, n, a, b in ((120, 'Student', 'sid', 'name'), (480, 'Course', 'cid', 'title')):
    d.cell(x - 60, 95, 120, 44, n, 'a')
    d.line(x, 95, x - 55, 44); d.line(x, 95, x + 55, 44); ov(x - 55, 28, a, 1); ov(x + 55, 28, b)
d.line(180, 117, 236, 117); d.line(364, 117, 420, 117); d.text(206, 103, 'M', 'strong'); d.text(394, 103, 'N', 'strong')
d.raw('<path class="dg-cell-b" d="M234,117 L300,82 L366,117 L300,152 Z"/>'); d.text(300, 117, 'enrols', 'b', size=14)
d.line(300, 152, 300, 176); ov(300, 194, 'grade')
put(P, d, 'The grade sits on the relationship, because it belongs to one student in one course.')

# ---------------------------------------------------------------- software engineering
P = 'software-engineering'
d = D(560, 190, 'demo-sdlc', 'Six stages in a loop: requirements, design, coding, testing, deployment, maintenance.')
S = ('1 Requirements', '2 Design', '3 Coding', '4 Testing', '5 Deployment', '6 Maintenance')
for i, s in enumerate(S):
    x = 10 + (i if i < 3 else 5 - i) * 195; y = 15 if i < 3 else 125
    d.cell(x, y, 150, 46, s, 'c' if i == 5 else 'a', size=14)
for x in (160, 355): d.line(x, 38, x + 43, 38, '', True); d.line(x + 45, 148, x + 2, 148, '', True)
d.line(475, 61, 475, 123, '', True); d.line(85, 125, 85, 63, '', True); d.text(97, 94, 'new needs', 'muted', 'start')
put(P, d, 'The stages form a cycle, because using the software always brings new needs.')

d = D(560, 260, 'demo-waterfall', 'Five steps going down: requirements, design, coding, testing, maintenance.')
for i, s in enumerate(('Requirements', 'Design', 'Coding', 'Testing', 'Maintenance')):
    x, y = 8 + i * 102, 8 + i * 50
    d.cell(x, y, 136, 38, s, 'a', size=14)
    if i < 4: d.path(f'M{x + 136},{y + 19} H{x + 170} V{y + 48}', '', True)
put(P, d, 'Each step begins only after the one above it is finished.')

d = D(620, 130, 'demo-scrum', 'Product backlog to sprint backlog to sprint to working product, then feedback.')
steps(d, 12, ('Product backlog', 'Sprint backlog', 'Sprint: 1–4 weeks', 'Working product'), 130, 28, kind='aabc', size=13.5)
d.path('M547,56 V100 H73 V60', '', True); d.text(310, 115, 'feedback goes back into the backlog', 'muted')
put(P, d, 'One sprint. Then the cycle starts again with what the team has learned.')

d = D(600, 260, 'demo-usecase', 'Customer connects to Withdraw cash and Check balance, which both include Log in. Print receipt extends Withdraw cash.')
d.panel(130, 10, 460, 240); d.text(360, 28, 'ATM', 'strong')
d.raw('<circle class="dg-outline" cx="50" cy="95" r="13"/><path class="dg-outline" d="M50,108 V145 M28,122 H72 M50,145 L32,172 M50,145 L68,172"/>'); d.text(50, 192, 'Customer', 'strong', size=14)
for x, y, t, k in ((235, 90, 'Withdraw cash', 'a'), (235, 190, 'Check balance', 'a'), (495, 145, 'Log in', 'c'), (495, 55, 'Print receipt', 'b')):
    d.ellipse(x, y, 78, 25, k, 'front'); d.text(x, y, t, k, size=14)
d.line(74, 118, 156, 93); d.line(74, 130, 158, 183)
d.line(312, 96, 420, 133, '', True, True); d.line(312, 184, 420, 157, '', True, True); d.line(418, 60, 308, 80, '', True, True)
d.text(372, 128, '«include»', 'muted', size=12.5, anchor='end'); d.text(385, 190, '«include»', 'muted', size=12.5); d.text(362, 54, '«extend»', 'muted', size=12.5)
put(P, d, 'Both goals always need a login. A receipt is printed only sometimes.')

d = D(620, 250, 'demo-class', 'Student inherits from Person; Department has Teachers; House owns Rooms.')
uml(d, 10, 8, 190, 'Person', ['− name'], ['+ getName()']); b = 8 + 30 + 31 * 2
uml(d, 10, 150, 190, 'Student', ['− id'], ['+ enrol()'], kind='c'); isa(d, 105, 150, 105, b)
for y, a, c, full, t in ((38, 'Department', 'Teacher', 0, 'aggregation: can live alone'), (160, 'House', 'Room', 1, 'composition: dies together')):
    d.cell(250, y, 120, 42, a, 'a'); d.cell(490, y, 120, 42, c, 'c'); d.line(394, y + 21, 490, y + 21); diamond(d, 370, y + 21, full, False)
    d.text(476, y + 9, '*', 'strong'); d.text(430, y + 62, t, 'muted')
put(P, d, 'The hollow triangle touches the parent. The diamond touches the whole, not the part.')

d = D(580, 205, 'demo-coupling', 'High coupling with many links against low coupling with few links.')
for x0, t, k, links in ((20, 'high coupling ✗', 'b', [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]), (320, 'low coupling ✓', 'c', [(0, 1), (1, 3), (3, 2)])):
    p = [(x0 + 50, 40), (x0 + 190, 40), (x0 + 50, 140), (x0 + 190, 140)]
    for i, j in links: d.line(*p[i], *p[j], 'b' if k == 'b' else '')
    for i, (x, y) in enumerate(p): d.cell(x - 34, y - 20, 68, 40, 'ABCD'[i], k)
    d.text(x0 + 120, 188, t, k)
put(P, d, 'On the left, a change in A can reach every module directly. On the right, it touches only B.')

d = D(560, 225, 'demo-levels', 'Four levels from unit at the bottom to acceptance at the top.')
for i, (t, w, k, s) in enumerate((('Acceptance', 130, 'c', 'the customer rides it'), ('System', 190, 'a', 'the whole bicycle'), ('Integration', 250, 'a', 'brake + wheel'), ('Unit', 310, 'a', 'brake alone, wheel alone'))):
    y = 8 + i * 53; d.cell(165 - w / 2, y, w, 44, t, k); d.text(345, y + 22, s, '', 'start', 14)
d.text(345, 218, 'start at the bottom', 'muted', 'start', 12.5)
put(P, d, 'Begin with small parts at the bottom and move up.')

d = D(560, 225, 'demo-mvc', 'User request goes to the Controller, which asks the Model and passes data to the View, which the user sees.')
d.cell(10, 90, 90, 44, 'User', ''); d.cell(190, 90, 130, 44, 'Controller', 'a'); d.cell(420, 15, 130, 44, 'Model', 'b'); d.cell(420, 165, 130, 44, 'View', 'c')
d.line(100, 112, 188, 112, '', True); d.text(144, 99, '① click', 'muted')
d.line(320, 98, 418, 42, '', True); d.text(352, 58, '② ask', 'muted'); d.line(426, 59, 328, 114, '', True); d.text(398, 98, '③ marks', 'muted', 'start')
d.line(320, 128, 418, 180, '', True); d.text(350, 168, '④ show', 'muted')
d.path('M420,196 H55 V136', '', True); d.text(215, 212, '⑤ the result page', 'muted')
put(P, d, 'Follow the numbers for one click on "Show my result".')

d = D(560, 190, 'demo-cpm', 'Network A to B to D to E and A to C to E, with the longer path highlighted.')
n = {'A': (50, 95), 'B': (190, 40), 'D': (350, 40), 'C': (270, 150), 'E': (500, 95)}
T = dict(A=2, B=4, C=3, D=3, E=1)
for a, b, k in (('A', 'B', 'b'), ('B', 'D', 'b'), ('D', 'E', 'b'), ('A', 'C', ''), ('C', 'E', '')): d.edge(n[a], n[b], 34, 34, k, True)
for k, (x, y) in n.items(): d.cell(x - 34, y - 20, 68, 40, f'{k}: {T[k]}', '' if k == 'C' else 'b')
put(P, d, 'Each box shows a task and its days. The amber path is the longest, so it decides the finish: 10 days.')

# ---------------------------------------------------------------- operating systems
P = 'operating-systems'
d = D(460, 225, 'demo-os', 'Layers: user, apps, operating system, hardware.')
for i, (t, s, k) in enumerate((('User', 'you', ''), ('Apps', 'browser, music, games', 'a'), ('Operating system', 'kernel mode', 'b'), ('Hardware', 'CPU, RAM, disk, devices', ''))):
    y = 6 + i * 55; d.cell(20, y, 200, 42, t, k); d.text(240, y + 21, s, 'muted', 'start', 14)
    if i: d.line(120, y - 13, 120, y - 2, '', True)
d.text(240, 109, '↓ system call', 'b', 'start', 13)
put(P, d, 'Apps never touch the hardware directly. They ask the operating system.')

d = D(620, 235, 'demo-states', 'Process states: new, ready, running, waiting, terminated.')
for x, y, t, k in ((8, 40, 'New', ''), (150, 40, 'Ready', 'a'), (340, 40, 'Running', 'c'), (505, 40, 'Terminated', ''), (245, 175, 'Waiting', 'b')): d.cell(x, y, 106, 44, t, k)
d.line(114, 62, 148, 62, '', True); d.line(256, 54, 338, 54, '', True); d.line(340, 72, 258, 72, '', True); d.line(446, 62, 503, 62, '', True)
d.text(297, 41, 'chosen', 'muted'); d.text(298, 88, 'time over', 'muted'); d.text(474, 48, 'done', 'muted')
d.path('M393,84 V197 H353', '', True); d.text(402, 145, 'needs input', 'muted', 'start')
d.path('M245,197 H203 V86', '', True); d.text(194, 145, 'input arrived', 'muted', 'end')
put(P, d, 'There is no arrow from Waiting to Running. A process must pass through Ready.')

d = D(560, 215, 'demo-threads', 'One process with shared code, data and files, and three threads, each with its own stack.')
d.panel(10, 10, 540, 195); d.text(280, 30, 'one process', 'strong')
d.cell(40, 48, 480, 42, 'shared:  code,  data,  open files', 'a')
for i, t in enumerate(('typing', 'spelling', 'saving')):
    x = 40 + i * 165; d.cell(x, 110, 150, 76, '', 'c'); d.text(x + 75, 130, f'thread: {t}', 'c', size=14); d.text(x + 75, 160, 'own stack, registers', 'muted')
put(P, d, 'Blue is shared by all threads. Teal belongs to one thread only.')

d = D(620, 190, 'demo-gantt', 'FCFS runs P1 then P2 then P3, average wait 17; SJF runs P2, P3, P1, average wait 3.')
X = lambda t: 75 + t * 17.5
for y, n, seq, avg in ((28, 'FCFS', (('P1', 24, 'b'), ('P2', 3, 'a'), ('P3', 3, 'c')), 17), (118, 'SJF', (('P2', 3, 'a'), ('P3', 3, 'c'), ('P1', 24, 'b')), 3)):
    d.text(8, y + 19, n, 'strong', 'start'); t = 0; d.text(X(0), y + 53, 0, 'muted')
    for p, l, k in seq: d.cell(X(t), y, l * 17.5, 38, p, k, rx=2); t += l; d.text(X(t), y + 53, t, 'muted')
    d.text(X(15), y - 13, f'average waiting time = {avg}', 'strong', size=14)
put(P, d, 'The same three jobs in two orders. Putting the long job last cuts the waiting.')

d = D(560, 92, 'demo-rr', 'Round robin with quantum 2: P1, P2, P3, P1, P2, P1, ending at time 9.')
X = lambda t: 20 + t * 57; t = 0; d.text(X(0), 72, 0, 'muted')
for p, l, k in (('P1', 2, 'b'), ('P2', 2, 'a'), ('P3', 1, 'c'), ('P1', 2, 'b'), ('P2', 1, 'a'), ('P1', 1, 'b')):
    d.cell(X(t), 12, l * 57, 42, p, k, rx=2); t += l; d.text(X(t), 72, t, 'muted')
put(P, d, 'Quantum = 2. P3 needs only 1, so it leaves early and P1 starts at once.')

d = D(560, 120, 'demo-pc', 'The baker puts bread on a shelf with three places and the customer takes it.')
d.cell(10, 30, 120, 50, 'Baker', 'a'); d.cell(430, 30, 120, 50, 'Customer', 'c')
d.row(200, 32, ['bread', 'bread', ''], ['b', 'b', 'dim'], cw=54, ch=46, size=13); d.line(130, 55, 197, 55, '', True); d.line(362, 55, 428, 55, '', True)
d.text(164, 42, 'put', 'muted'); d.text(395, 42, 'take', 'muted'); d.text(281, 100, 'full = 2, empty = 1', 'strong', size=14)
put(P, d, 'The baker sleeps when empty is 0. The customer sleeps when full is 0.')

d = D(460, 230, 'demo-deadlock', 'R1 is held by P1, P1 wants R2, R2 is held by P2, and P2 wants R1: a circle.')
d.cell(40, 20, 76, 50, 'R1', 'b'); d.cell(344, 160, 76, 50, 'R2', 'b'); d.circle(382, 45, 30, 'P1', 'a'); d.circle(78, 185, 30, 'P2', 'a')
d.line(116, 45, 349, 45, '', True); d.line(382, 75, 382, 157, 'b', True); d.line(344, 185, 111, 185, '', True); d.line(78, 155, 78, 73, 'b', True)
d.text(232, 30, 'held by', 'muted'); d.text(228, 200, 'held by', 'muted'); d.text(372, 116, 'wants', 'b', 'end'); d.text(90, 114, 'wants', 'b', 'start')
put(P, d, 'Follow the arrows: they form a circle. Nobody can move.')

d = D(560, 235, 'demo-paging', 'Pages 0, 1, 2 are mapped by the page table to frames 5, 2, 7.')
d.text(65, 14, 'program', 'strong'); d.text(260, 14, 'page table', 'strong'); d.text(480, 14, 'memory', 'strong')
for i, (f, k) in enumerate(((5, ''), (2, 'b'), (7, ''))):
    y = 60 + i * 46; d.cell(15, y, 100, 40, f'page {i}', k or 'a'); d.cell(210, y, 100, 40, f'{i}  →  {f}', k); d.line(115, y + 20, 208, y + 20, k, True)
for f in range(1, 8):
    y = 28 + (f - 1) * 29; pg = {5: 0, 2: 1, 7: 2}.get(f); d.cell(430, y, 100, 27, f'page {pg}' if pg is not None else '', 'dim' if pg is None else 'b' if f == 2 else 'a', rx=2, size=13); d.text(545, y + 14, f, 'muted')
for i, f in ((0, 5), (1, 2), (2, 7)): d.line(310, 80 + i * 46, 428, 42 + (f - 1) * 29, 'b' if f == 2 else '', True)
put(P, d, 'The pages sit in any free frame. The page table remembers where. Amber is page 1, used in the example.')

d = D(580, 190, 'demo-fault', 'Program, operating system, disk, RAM: the steps of a page fault.')
d.cell(10, 20, 120, 46, 'Program', 'a'); d.cell(230, 20, 120, 46, 'OS', 'b'); d.cell(450, 20, 120, 46, 'Disk', ''); d.cell(230, 130, 120, 46, 'RAM', 'c')
d.line(130, 43, 228, 43, '', True); d.text(179, 29, '① ② fault', 'muted'); d.line(350, 43, 448, 43, '', True); d.text(399, 29, '③ find', 'muted')
d.path('M510,66 V153 H352', '', True); d.text(430, 140, '④ load the page', 'muted'); d.path('M230,153 H70 V68', '', True); d.text(150, 140, '⑤ continue', 'muted')
put(P, d, 'The numbers match the five steps below.')

d = D(560, 250, 'demo-disk', 'Head paths from 50: FCFS zigzags for 250 tracks, SSTF moves 120.')
X = lambda t: 30 + t * 5
for t in range(0, 101, 10): d.text(X(t), 14, t, 'muted'); d.line(X(t), 24, X(t), 222, '', dash=True)
for seq, k in (((50, 90, 10, 80, 20), 'b'), ((50, 20, 10, 80, 90), 'a')):
    pts = [(X(t), 34 + i * 45) for i, t in enumerate(seq)]
    for p, q in zip(pts, pts[1:]): d.line(*p, *q, k)
    for p in pts: d.dot(*p, k)
put(P, d, 'Time runs downwards. A shorter line means less movement.', [('b', 'FCFS: 250'), ('a', 'SSTF: 120')])

# ---------------------------------------------------------------- AI
P = 'artificial-intelligence'
d = D(520, 180, 'demo-agent', 'The environment reaches the agent through sensors, and the agent acts through actuators.')
d.cell(40, 55, 150, 70, 'Agent: think', 'a'); d.cell(330, 55, 150, 70, 'Environment', 'c')
d.path('M405,55 V25 H115 V53', '', True); d.text(260, 12, 'sensors: what it sees', 'strong', size=14); d.path('M115,125 V155 H405 V127', '', True); d.text(260, 170, 'actuators: what it does', 'strong', size=14)
put(P, d, 'The loop never stops: sense, think, act, and sense again.')

d = D(560, 225, 'demo-search', 'The same tree numbered in BFS order and in DFS order.')
for x0, t, o in ((140, 'BFS: level by level', dict(S=1, A=2, B=3, C=4, D=5, G=6)), (420, 'DFS: deep first', dict(S=1, A=2, C=3, D=4, B=5, G=6))):
    p = {'S': (x0, 30), 'A': (x0 - 60, 95), 'B': (x0 + 60, 95), 'C': (x0 - 95, 160), 'D': (x0 - 25, 160), 'G': (x0 + 60, 160)}
    d.graph({k: (*v, k, 'c' if k == 'G' else '') for k, v in p.items()}, [('S', 'A'), ('S', 'B'), ('A', 'C'), ('A', 'D'), ('B', 'G')], r=18)
    for k, (x, y) in p.items(): d.text(x + 27, y - 12, o[k], 'b')
    d.text(x0, 208, t, 'strong')
put(P, d, 'The amber numbers show when each node is visited. G is the goal.')

d = D(460, 210, 'demo-astar', 'Graph S to A 1, S to B 2, A to G 7, B to G 5, with estimates h.')
n = {'S': (50, 105, 'S', ''), 'A': (220, 45, 'A', ''), 'B': (220, 165, 'B', ''), 'G': (400, 105, 'G', 'c')}
d.graph(n, [('S', 'A', '', '1'), ('S', 'B', 'a', '2'), ('A', 'G', '', '7'), ('B', 'G', 'a', '5')], r=20, directed=True)
for x, y, t in ((50, 142, 'h = 6'), (220, 14, 'h = 4'), (220, 199, 'h = 5'), (400, 142, 'h = 0')): d.text(x, y, t, 'b', size=14)
put(P, d, 'The number on each arrow is the real cost. The amber h is the guess of what remains.')

d = D(560, 210, 'demo-hill', 'A curve with a small hill on the left and a higher hill on the right.')
d.path('M20,190 C70,180 90,90 150,90 C210,90 220,165 270,165 C330,165 350,35 420,35 C480,35 500,180 540,190', 'a')
d.dot(60, 165, 'b', 7); d.text(40, 142, 'start', 'b'); d.dot(150, 90, 'b', 7); d.text(150, 66, 'stops here: local maximum', 'b', size=14); d.dot(420, 35, '', 7); d.text(420, 14, 'global maximum', 'strong', size=14)
put(P, d, 'From the left side, every step goes up until the small hill. The higher hill is never seen.')

def game(ident, title, cap, cut=False):
    d = D(600, 235, ident, title)
    K = ((105, '3', (3, 12, 8)), (300, '≤ 2' if cut else '2', (2, 4, 6)), (495, '2', (14, 5, 2)))
    for x, v, ls in K:
        d.edge((300, 32), (x, 115), 22, 22, 'a' if x == 105 else '')
        for j, l in enumerate(ls):
            lx = x + (j - 1) * 58; off = cut and x == 300 and j
            d.edge((x, 115), (lx, 195), 22, 18, '', dash=bool(off)); d.cell(lx - 20, 180, 40, 34, l, 'dim' if off else '', size=14)
            if off: d.text(lx, 226, 'skipped', 'b', size=12.5)
        d.circle(x, 115, 22, v, 'b', size=13)
    d.circle(300, 32, 22, '3', 'a'); d.text(345, 32, 'MAX ▲ (me)', 'a', 'start', 14); d.text(36, 96, 'MIN ▼', 'b', size=14)
    if cut: d.text(150, 50, 'α = 3', 'a', size=14)
    put(P, d, cap)
game('demo-minimax', 'Minimax tree: MIN values 3, 2, 2 and MAX value 3.', 'MIN takes the smallest of each group. MAX then takes the largest of the three.')
game('demo-alphabeta', 'The same tree: after seeing 2 in the middle, 4 and 6 are skipped.', 'MAX already has 3. The middle can give 2 at most, so 4 and 6 are never read.', True)

d = D(420, 215, 'demo-csp', 'Areas A, B, C, D as a graph; A red, B green, C blue, D red.')
n = {'A': (60, 108, 'A', ''), 'B': (210, 40, 'B', ''), 'C': (210, 176, 'C', ''), 'D': (360, 108, 'D', '')}
d.graph(n, [('A', 'B'), ('A', 'C'), ('B', 'C'), ('B', 'D'), ('C', 'D')], r=22)
for x, y, t in ((60, 145, 'red'), (265, 32, 'green'), (262, 184, 'blue'), (360, 145, 'red')): d.text(x, y, t, 'strong')
put(P, d, 'Each circle is an area, and a line means "these two touch". A and D do not touch, so both can be red.')

d = D(600, 220, 'demo-bayes', '1000 people split into 10 ill and 990 healthy; 9 and 99 test positive.')
d.cell(230, 6, 140, 40, '1000 people', ''); d.cell(90, 86, 130, 40, '10 ill', 'b'); d.cell(380, 86, 130, 40, '990 healthy', 'c')
d.line(270, 46, 165, 84, '', True); d.line(330, 46, 435, 84, '', True)
for x, t, k, p in ((20, '9 positive', 'b', 155), (165, '1 negative', '', 155), (310, '99 positive', 'b', 445), (455, '891 negative', '', 445)): d.cell(x, 168, 125, 40, t, k, size=14); d.line(p, 126, x + 62, 166, '', True)
put(P, d, 'Positive tests: 9 + 99 = 108 people. Only 9 of them are ill.')

d = D(560, 130, 'demo-chain', 'Fever and cough lead to flu by rule 1, and flu leads to rest by rule 2.')
d.cell(10, 12, 110, 40, 'fever', 'a'); d.cell(10, 76, 110, 40, 'cough', 'a'); d.cell(240, 44, 110, 40, 'flu', 'b'); d.cell(440, 44, 110, 40, 'rest', 'c')
d.line(120, 32, 238, 58, '', True); d.line(120, 96, 238, 70, '', True); d.line(350, 64, 438, 64, '', True); d.text(190, 64, 'R1', 'strong'); d.text(394, 50, 'R2', 'strong')
put(P, d, 'Forward chaining reads the arrows from left to right. Backward chaining starts at "rest" and goes left.')

d = D(560, 225, 'demo-fuzzy', 'Membership of hot: 0 up to 20 degrees, rising to 1 at 30 degrees.')
X = lambda t: 60 + (t - 10) * 16; Yv = lambda v: 180 - v * 140
d.line(60, 180, 540, 180); d.line(60, 180, 60, 25)
for v, s in ((0, '0'), (.5, '0.5'), (1, '1')): d.text(38, Yv(v), s, 'muted')
for t in (10, 15, 20, 25, 30, 35): d.text(X(t), 197, t, 'muted')
d.text(300, 216, 'temperature (°C)', 'muted'); d.path(f'M60,180 H{X(20)} L{X(30)},{Yv(1)} H540', 'a')
d.line(60, Yv(.5), X(25), Yv(.5), 'b', dash=True); d.line(X(25), Yv(.5), X(25), 180, 'b', dash=True); d.dot(X(25), Yv(.5), 'b', 6); d.text(X(25) + 14, Yv(.5) + 6, '25° is 0.5 hot', 'b', 'start', 14)
put(P, d, 'There is no sudden jump. Being "hot" grows slowly from 0 to 1.')

d = D(580, 205, 'demo-ml', 'Supervised: labelled points split by a line. Unsupervised: unlabelled points in two groups.')
d.panel(10, 30, 265, 165); d.panel(305, 30, 265, 165); d.text(142, 14, 'supervised', 'strong'); d.text(437, 14, 'unsupervised', 'strong')
for x, y in ((45, 65), (85, 90), (50, 120), (100, 55)): d.text(x, y, 'cat', 'a', size=14)
for x, y in ((180, 120), (230, 105), (205, 160), (240, 145)): d.text(x, y, 'dog', 'b', size=14)
d.line(75, 185, 205, 45, '', dash=True)
for x, y in ((350, 70), (375, 95), (345, 105), (390, 65), (490, 130), (520, 150), (485, 165), (525, 115)): d.dot(x, y, '', 6)
d.ellipse(367, 84, 46, 40, 'dim'); d.ellipse(505, 140, 46, 42, 'dim')
put(P, d, 'Left: the names are given, and the program learns the border. Right: no names, and it finds the groups itself.')
print(C.count, 'figures')
