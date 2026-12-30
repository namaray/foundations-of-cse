"""Figures for Database Systems: indexing, query processing, transactions, concurrency, recovery, NoSQL."""
import math

from _place import Course
from _db import cylinder, steps, table
from dg import D, N, tidytree

C = Course('database-systems')


def panel(d, x, y, w, h, kind='', rx=10):
    """Background box drawn behind the arrows (rect() would cover them)."""
    d.raw(f'<rect class="dg-cell{"-" + kind if kind else ""}" x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}"/>', 'back')

# ---------------------------------------------------------------- indexing
def blocks(d, x, y, data, w=92, hot=()):
    """Data blocks stacked vertically; returns the left-edge point of every record."""
    pts, yy = [], y
    for b in data:
        for v in b:
            d.cell(x, yy, w, 24, v, 'c' if v in hot else '', rx=0, size=13); pts.append((x, yy + 12)); yy += 24
        yy += 12
    return pts
def index(d, x, y, keys, gap, to, w=50, kind='a'):
    for i, k in enumerate(keys):
        yy = y + i * gap
        d.cell(x, yy, w, 24, k, kind, rx=0, size=13); d.line(x + w, yy + 12, to[i][0] - 2, to[i][1], 'a', True)

SID = [['101 Rina', '102 Tanvir'], ['103 Mitu', '104 Arif'], ['105 Nila', '106 Omar']]
d = D(620, 235, 'db-dense', 'A dense index has an entry for every record; a sparse index has one per block.')
p = blocks(d, 160, 35, SID); index(d, 25, 35, range(101, 107), 28, p)
q = blocks(d, 490, 35, SID); index(d, 355, 60, (101, 103, 105), 48, [q[0], q[2], q[4]])
d.text(138, 16, 'dense: one entry per record', 'strong', size=13); d.text(468, 16, 'sparse: one entry per block', 'strong', size=13)
d.text(138, 222, 'works on any file', 'muted'); d.text(468, 222, 'file must be sorted on the key', 'muted')
C.put('indexing', d, 'To find 104 with the sparse index, take the largest entry that is not above it (103), then look inside that block. The sorted order of the file makes that possible.',
      before='**Example.** For the 50,000-block file above, a sparse primary index has one entry per block')

d = D(620, 250, 'db-cluster', 'A clustering index points in file order; a secondary index points all over the file.')
F = [['101 CSE', '102 EEE'], ['103 BBA', '104 CSE'], ['105 EEE', '106 CSE']]
p = blocks(d, 160, 35, F); index(d, 25, 60, (101, 103, 105), 48, [p[0], p[2], p[4]])
q = blocks(d, 490, 35, F, hot=('101 CSE', '104 CSE', '106 CSE'))
index(d, 335, 35, ('BBA', 'CSE', 'CSE', 'CSE', 'EEE', 'EEE'), 28, [q[2], q[0], q[3], q[5], q[1], q[4]], 54)
d.text(138, 16, 'clustering index on sid', 'strong', size=13); d.text(468, 16, 'secondary index on dept', 'strong', size=13)
d.text(138, 222, 'neighbours share a block', 'muted'); d.text(468, 222, 'the 3 CSE rows are in 3 blocks', 'muted'); 
C.put('indexing', d, 'The file is sorted by sid. A secondary index can follow the same key into many different blocks, which is why it may cost one block read per matching record.',
      before='**Trade-off:** indexes speed up searches')

def bnode(d, cx, y, keys, kinds=None, w=34, h=30):
    x = cx - len(keys) * w / 2
    for i, k in enumerate(keys): d.cell(x + i * w, y, w, h, k, (kinds or {}).get(k, ''), rx=0, size=14)
    return x, x + len(keys) * w
d = D(640, 265, 'db-bptree', 'A B+ tree with linked leaves; a range search from 20 to 40 descends once and then walks along the leaves.')
bnode(d, 290, 15, [25], {25: 'a'}); bnode(d, 130, 90, [15], {15: 'a'}); bnode(d, 450, 90, [35, 50], {35: '', 50: ''})
L = [(60, [5, 10]), (190, [15, 20]), (320, [25, 30]), (450, [35, 40, 45]), (585, [50, 55])]
e = [bnode(d, x, 170, ks, {k: 'c' for k in ks if 20 <= k <= 40}) for x, ks in L]
d.line(276, 45, 140, 88, 'a', True); d.line(304, 45, 440, 88, '', True); d.line(116, 120, 66, 168, '', True); d.line(144, 120, 186, 168, 'a', True)
d.line(420, 120, 330, 168, '', True); d.line(450, 120, 450, 168, '', True); d.line(480, 120, 580, 168, '', True)
for i in range(4): d.line(e[i][1], 185, e[i + 1][0] - 2, 185, 'b' if i in (1, 2) else '', True)
d.text(25, 30, 'root', 'muted', 'start'); d.text(25, 105, 'routing', 'muted', 'start'); d.text(320, 222, 'leaves: all the records, linked in key order', 'muted')
d.text(320, 246, 'WHERE k BETWEEN 20 AND 40', 'strong', size=14)
C.put('indexing', d, 'A range query goes down the tree once (blue) to find 20, then follows the leaf links (amber) until it passes 40. It never goes back up.',
      [('c', 'keys in the range'), ('a', 'search path')],
      before='**Fan-out.** A node fills one disk block.')

d = D(620, 250, 'db-split', 'Inserting 42 splits the full leaf 35 40 45 and copies 42 into the parent.')
bnode(d, 140, 45, [35, 50]); bnode(d, 50, 135, [25, 30]); bnode(d, 152, 135, [35, 40, 45], {k: 'b' for k in (35, 40, 45)}); bnode(d, 250, 135, [50, 55])
d.line(108, 75, 60, 133, '', True); d.line(140, 75, 150, 133, '', True); d.line(172, 75, 240, 133, '', True)
d.line(296, 115, 338, 115, '', True); d.text(317, 98, 'insert 42', 'strong', size=12.5)
bnode(d, 475, 45, [35, 42, 50], {42: 'c'}); bnode(d, 378, 135, [25, 30], w=30); bnode(d, 445, 135, [35, 40], w=30); bnode(d, 512, 135, [42, 45], {42: 'c'}, 30); bnode(d, 580, 135, [50, 55], w=30)
d.line(428, 75, 382, 133, '', True); d.line(458, 75, 446, 133, '', True); d.line(492, 75, 510, 133, 'a', True); d.line(522, 75, 574, 133, '', True)
d.text(152, 185, 'full: no room for 42', 'b', size=13); d.text(478, 185, 'split into two leaves', 'c', size=13)
d.text(150, 20, 'before', 'strong'); d.text(475, 20, 'after', 'strong')
d.text(310, 228, 'nodes hold at most 3 keys here', 'muted')
C.put('indexing', d, 'The four keys 35, 40, 42, 45 are shared between two leaves, and the first key of the new leaf (42) is copied up to the parent. If the parent were full, it would split in the same way.',
      before='## 4. Hash indexes')

d = D(560, 235, 'db-hash', 'Student ids hashed with sid mod 4 into four buckets.')
bk = {0: ['104'], 1: ['101', '105'], 2: ['102'], 3: ['103']}
for i, k in enumerate((101, 102, 103, 104, 105)):
    y = 18 + i * 40
    d.cell(20, y, 60, 28, k, 'a' if k == 105 else '', size=14); d.line(80, y + 14, 178, 113, 'a' if k == 105 else '', True)
d.cell(180, 88, 120, 50, 'sid mod 4', 'b')
for b, vs in bk.items():
    y = 22 + b * 50
    d.line(300, 113, 378, y + 17, 'a' if b == 1 else '', True); d.text(394, y + 17, b, 'strong')
    for j in range(2): d.cell(410 + j * 58, y, 58, 34, vs[j] if j < len(vs) else '', 'a' if vs[j:j + 1] == ['105'] else '', rx=0, size=14)
d.text(470, 222, 'buckets', 'muted')
C.put('indexing', d, 'Looking up 105 is one calculation and one bucket: 105 mod 4 = 1. But 101, 102 and 103 land in different buckets, so a range such as 101 to 103 cannot be read in order.',
      before='| | B+ tree | Hash index |')

# ---------------------------------------------------------------- query processing
d = D(640, 200, 'db-steps', 'A query passes through the parser, optimizer and evaluation engine.')
for x, s, k in ((85, 'Parser', 'a'), (265, 'Optimizer', 'a'), (445, 'Evaluation', 'a')):
    d.cell(x, 40, 110, 46, s, k)
d.text(4, 63, 'SQL', 'strong', 'start'); d.line(36, 63, 83, 63, '', True); d.line(195, 63, 263, 63, '', True); d.line(375, 63, 443, 63, '', True); d.line(555, 63, 588, 63, '', True); d.text(592, 63, 'result', 'strong', 'start', size=14)
d.text(229, 30, 'relational', 'muted', size=12); d.text(229, 45, 'algebra', 'muted', size=12); d.text(409, 45, 'plan', 'muted', size=12)
cylinder(d, 255, 125, 130, 58, 'b'); d.text(320, 160, 'statistics', 'b', size=14); d.line(320, 123, 320, 88, 'b', True)
cylinder(d, 435, 125, 130, 58, 'c'); d.text(500, 160, 'tables, indexes', 'c', size=13); d.line(500, 123, 500, 88, '', True)
C.put('query-processing', d, 'You write what you want in SQL. The optimizer uses table statistics to decide how to get it, and only the last step touches the data.',
      before='A **query plan** is a tree of relational algebra operators')

d = D(620, 215, 'db-bnl', 'Block nested loop: every block of Student triggers a full scan of Enrolled.')
for i, s in enumerate(('block 1', 'block 2', '…', 'block 100')):
    y = 40 + i * 38
    d.cell(25, y, 100, 30, s, 'b' if i == 0 else '', rx=2, size=13)
for i, s in enumerate(('1', '2', '3', '…', '400')):
    d.cell(290 + i * 60, 90, 56, 40, s, 'a', rx=2, size=14)
d.line(125, 55, 288, 98, 'b', True); d.line(125, 93, 288, 110, '', True); d.line(125, 169, 288, 122, '', True)
d.path('M292,142 H584', 'a', True); d.text(438, 160, 'scan all 400 blocks, 100 times', 'a', size=13)
d.text(75, 18, 'outer: Student', 'strong', size=14); d.text(438, 70, 'inner: Enrolled', 'strong', size=14)
d.text(438, 196, '100 × 400 + 100 = 40,100 transfers', 'strong', size=14)
C.put('query-processing', d, 'Each outer block costs one full scan of the inner relation. Fewer outer blocks means fewer scans, which is why the smaller relation goes outside.',
      before='### Indexed nested loop join')

d = D(560, 235, 'db-merge', 'Sort-merge join: two pointers move down two sorted lists.')
A, B = (101, 102, 104, 106), (101, 101, 104, 105, 106)
ya = {i: 40 + i * 36 for i in range(5)}
for i, v in enumerate(A): d.cell(140, ya[i], 80, 30, v, 'b' if i == 2 else 'c' if v == 101 else 'dim' if v == 102 else '', rx=2)
for i, v in enumerate(B): d.cell(340, ya[i], 80, 30, v, 'b' if i == 2 else 'c' if v == 101 else '', rx=2)
for i, j in ((0, 0), (0, 1)): d.line(220, ya[i] + 15, 340, ya[j] + 15)
d.line(220, ya[2] + 15, 340, ya[2] + 15, 'b')
d.line(95, ya[2] + 15, 137, ya[2] + 15, 'b', True); d.line(465, ya[2] + 15, 423, ya[2] + 15, 'b', True); d.text(90, ya[2] + 15, 'pointer', 'b', 'end', 14); d.text(470, ya[2] + 15, 'pointer', 'b', 'start', 14)
d.text(180, 18, 'Student (sorted)', 'strong', size=14); d.text(380, 18, 'Enrolled (sorted)', 'strong', size=14)
C.put('query-processing', d, 'Compare the two current values, output on a match, and otherwise advance the smaller one. The pointers only move down, so one pass over each relation is enough.',
      [('c', 'already joined'), ('dim', 'no match, skipped'), ('b', 'being compared now')],
      before='### Hash join')

d = D(600, 235, 'db-hashjoin', 'Hash join: both relations are partitioned with the same function, then matching partitions are joined.')
d.cell(15, 85, 80, 50, 'r', 'a'); d.cell(505, 85, 80, 50, 's', 'b')
for i in range(3):
    y = 45 + i * 50
    d.cell(190, y, 70, 38, f'r{"₀₁₂"[i]}', 'a'); d.cell(340, y, 70, 38, f's{"₀₁₂"[i]}', 'b')
    d.line(95, 110, 188, y + 19, 'a', True); d.line(505, 110, 412, y + 19, 'b', True); d.line(260, y + 19, 340, y + 19); d.text(300, y + 7, '⋈', 'strong', size=15)
d.text(125, 60, 'h(sid)', 'a', size=13); d.text(478, 60, 'h(sid)', 'b', size=13)
d.text(300, 20, 'equal sids get the same number', 'muted'); d.text(300, 214, 'r₀ never needs to meet s₁ or s₂', 'muted')
C.put('query-processing', d, 'Equal sids always hash to the same number, so each partition of r is joined only with its partner in s. Each small partition fits in memory.',
      before='Matching tuples always land in partitions with the same number.')

d = D(640, 330, 'db-push', 'Query tree before and after pushing the selections below the join.')
def qtree(d, x, nodes, edges):
    for a, b, k in edges: d.line(x + nodes[a][0], nodes[a][1] + 17, x + nodes[b][0], nodes[b][1] - 17, k)
    for px, py, s, w, k in nodes.values(): d.cell(x + px - w / 2, py - 17, w, 34, s, k, size=13)
qtree(d, 0, {'p': (145, 50, 'π name', 80, ''), 's': (145, 115, "σ dept = 'CSE' ∧ cid = 'C1'", 230, 'b'), 'j': (145, 180, '⋈', 50, ''), 'a': (75, 280, 'Student', 90, 'a'), 'e': (215, 280, 'Enrolled', 90, 'a')},
      [('p', 's', ''), ('s', 'j', ''), ('j', 'a', ''), ('j', 'e', '')])
qtree(d, 335, {'p': (145, 50, 'π name', 80, ''), 'j': (145, 115, '⋈', 50, ''), 's1': (70, 200, "σ dept = 'CSE'", 126, 'b'), 's2': (220, 200, "σ cid = 'C1'", 112, 'b'), 'a': (70, 280, 'Student', 90, 'a'), 'e': (220, 280, 'Enrolled', 90, 'a')},
      [('p', 'j', ''), ('j', 's1', ''), ('j', 's2', ''), ('s1', 'a', ''), ('s2', 'e', '')])
d.line(284, 165, 330, 165, 'a', True)
d.text(145, 18, 'as written: join, then filter', 'strong', size=14); d.text(480, 18, 'optimized: filter, then join', 'strong', size=14)
d.text(145, 318, 'joins 5,000 × 20,000 rows', 'muted'); d.text(480, 318, 'joins only CSE rows with C1 rows', 'muted')
C.put('query-processing', d, 'Data flows upwards from the tables. Moving the filters (amber) below the join gives the same answer, but the expensive operation in the middle receives far fewer rows.',
      after='Now only CSE students and C1 enrolments are joined, not the whole tables.')

d = D(560, 230, 'db-leftdeep', 'A left-deep join tree and a bushy join tree over four relations.')
j = lambda *k: N('⋈', '', kids=list(k)); t = lambda s: N(s, 'a')
tidytree(d, j(j(j(t('r₁'), t('r₂')), t('r₃')), t('r₄')), 40, 28, gap=56, dy=50, r=16); tidytree(d, j(j(t('r₁'), t('r₂')), j(t('r₃'), t('r₄'))), 330, 28, gap=60, dy=60, r=16)
d.text(125, 215, 'left-deep', 'strong'); d.text(420, 215, 'bushy', 'strong')
C.put('query-processing', d, 'In a left-deep tree the right-hand input of every join is a stored table, so results can be pipelined upwards and its index can be used. It also leaves far fewer orders to consider.',
      before='You can see the chosen plan with `EXPLAIN` in most databases.')

# ---------------------------------------------------------------- transactions
d = D(620, 210, 'db-states', 'Transaction state diagram.')
B = {'a': (15, 85, 90, 'active', 'a'), 'p': (185, 25, 180, 'partially committed', ''), 'c': (465, 25, 120, 'committed', 'c'), 'f': (215, 145, 120, 'failed', 'b'), 'x': (465, 145, 120, 'aborted', 'b')}
for x, y, w, s, k in B.values(): d.cell(x, y, w, 42, s, k, rx=20)
d.line(98, 90, 183, 52, '', True); d.line(98, 122, 213, 160, '', True); d.line(365, 46, 463, 46, '', True); d.line(335, 166, 463, 166, '', True); d.line(275, 67, 275, 143, '', True)
d.text(118, 55, 'last statement', 'muted', size=12); d.text(140, 158, 'error', 'muted', size=12); d.text(414, 32, 'log saved', 'muted', size=12); d.text(399, 152, 'rolled back', 'muted', size=12); d.text(284, 106, 'failure before the commit is logged', 'muted', 'start', size=12)
C.put('transactions', d, 'Partially committed is not yet safe: the transaction can still fail until its commit record is on disk. An aborted transaction leaves no changes behind and can be restarted.',
      before='## 2. Why run transactions concurrently?')

d = D(640, 265, 'db-anom', 'Lost update and dirty read shown as timelines.')
steps(d, 30, 40, ['T1', 'T2'], [(0, 'read A = 1000'), (1, 'read A = 1000'), (0, 'write A = 500'), (1, 'write A = 1200', 'b'), (0, 'commit'), (1, 'commit')], 126)
steps(d, 360, 40, ['T1', 'T2'], [(0, 'read A = 1000'), (0, 'write A = 500'), (1, 'read A = 500', 'b'), (1, 'commit'), (0, 'abort', 'b'), (0, 'A back to 1000')], 126)
d.text(160, 15, 'Lost update', 'strong'); d.text(490, 15, 'Dirty read', 'strong')
d.text(160, 253, "T1's −500 has vanished", 'b', size=13); d.text(490, 253, 'T2 used a value that never existed', 'b', size=13)
C.put('transactions', d, 'Time runs downwards. Left: T1 withdraws 500 and T2 deposits 200, so A should end at 700, but T2 overwrites T1 and leaves 1200. Right: T2 reads a change that is then undone.',
      before='## 3. Schedules')

d = D(620, 215, 'db-prec', 'Precedence graphs: Example 1 has one edge, Example 2 has a cycle.')
for x, ops, two, a, b in ((20, 'R1A W1A R2A W2A R1B W1B R2B W2B'.split(), False, 'Example 1: no cycle', 'serializable as T1, T2'), (380, 'R1A R2A W1A W2A'.split(), True, 'Example 2: cycle', 'not conflict serializable')):
    w = 39 if not two else 50
    for i, o in enumerate(ops): d.cell(x + i * w, 20, w - 3, 30, f'{o[0]}{"₁₂"[int(o[1]) - 1]}{o[2]}', 'a' if o[1] == '1' else 'c', rx=3, size=12.5)
    m = x + len(ops) * w / 2
    d.graph({1: (m - 60, 115, 'T1', 'a'), 2: (m + 60, 115, 'T2', 'c')}, [(1, 2, 'b', None, -34), (2, 1, 'b', None, -34)] if two else [(1, 2, 'a')], r=20, directed=True)
    d.text(m, 175, a, 'strong'); d.text(m, 197, b, 'muted')
C.put('transactions', d, 'An arrow Ti → Tj means Ti did a conflicting operation first, so Ti must come first in any equivalent serial order. A cycle asks each transaction to come before the other, which is impossible.',
      before='### View serializability')

d = D(620, 225, 'db-classes-sch', 'Nested classes of schedules for serializability and for recoverability.')
for x0, ls in ((10, ('all schedules', 'view serializable', 'conflict serializable', 'serial')), (320, ('all schedules', 'recoverable', 'cascadeless', 'strict'))):
    for i, s in enumerate(ls):
        d.rect(x0 + i * 16, 10 + i * 42, 290 - i * 32, 192 - i * 50 if i < 3 else 40, ('', 'a', 'b', 'c')[i], rx=10); d.text(x0 + 145, 32 + i * 42 - (2 if i == 3 else 0), s, ('strong', 'a', 'b', 'c')[i], size=14)
d.text(155, 216, 'is the result correct?', 'muted'); d.text(465, 216, 'can it survive an abort?', 'muted')
C.put('transactions', d, 'Two separate questions. A schedule can be conflict serializable and still not recoverable, so a DBMS has to guarantee both.',
      before='**Not recoverable:**')

d = D(560, 215, 'db-norec', 'T2 reads the uncommitted write of T1 and commits; then T1 aborts.')
steps(d, 90, 22, ['T1', 'T2'], [(0, 'write A', 'b'), (1, 'read A'), (1, 'commit'), (0, 'abort', 'b')], 130, 36)
d.text(385, 90, 'reads uncommitted data', 'muted', 'start', size=12.5); d.text(385, 126, 'too early to commit', 'b', 'start', size=13); d.text(385, 162, 'T2 cannot be undone', 'b', 'start', size=13)
d.text(280, 200, 'fix: T2 must wait to commit until T1 has committed', 'strong', size=14)
C.put('transactions', d, 'Once T2 has committed, durability forbids undoing it, even though the value it read never officially existed.',
      before='## 5. Isolation levels in SQL')

# ---------------------------------------------------------------- concurrency control
d = D(640, 245, 'db-2pl', 'Locks held over time in basic two-phase locking and strict two-phase locking.')
for x0, pts, t in ((40, [(0, 0), (30, 1), (60, 2), (90, 3), (120, 4), (160, 4), (175, 3), (195, 2), (215, 1), (235, 0)], 'basic 2PL'), (365, [(0, 0), (30, 1), (60, 2), (90, 3), (120, 4), (225, 4), (225, 0)], 'strict 2PL')):
    d.line(x0, 185, x0 + 255, 185, '', True); d.line(x0, 185, x0, 35, '', True)
    p = f'M{x0 + pts[0][0]},{185 - pts[0][1] * 30}'
    for a, b in pts[1:]: p += f' H{x0 + a} V{185 - b * 30}'
    d.path(p, 'a'); d.line(x0 + 120, 50, x0 + 120, 185, 'b', dash=True); d.text(x0 + 120, 40, 'lock point', 'b', size=13)
    d.text(x0 + 60, 203, 'growing', 'c', size=13); d.text(x0 + 128, 14, t, 'strong'); d.text(x0 + 268, 172, 'time', 'muted', 'end')
d.text(228, 203, 'shrinking', 'a', size=13); d.text(545, 203, 'hold X locks', 'a', size=13)
d.line(275, 232, 275, 190, '', True); d.text(268, 232, 'commit', 'muted', 'end'); d.line(590, 232, 590, 190, '', True); d.text(583, 232, 'commit', 'muted', 'end')
C.put('concurrency-control', d, 'The height of the line is the number of locks held. In basic 2PL, locks are released before commit, so others can read uncommitted data. Strict 2PL keeps the X locks until commit, which closes that gap.',
      before='Strict 2PL is what most lock-based databases use.')

d = D(560, 205, 'db-waitfor', 'T1 holds A and wants B; T2 holds B and wants A; the wait-for graph has a cycle.')
for p, s, k in (((70, 50), 'T1', 'a'), ((250, 140), 'T2', 'c')): d.circle(*p, 21, s, k)
d.cell(232, 32, 36, 36, 'A', 'b'); d.cell(52, 122, 36, 36, 'B', 'b')
d.line(230, 50, 93, 50, '', True); d.line(90, 140, 227, 140, '', True); d.line(70, 73, 70, 120, 'b', True, True); d.line(250, 117, 250, 70, 'b', True, True)
d.text(160, 36, 'held by', 'muted'); d.text(160, 156, 'held by', 'muted'); d.text(62, 96, 'wants', 'b', 'end', 13); d.text(260, 96, 'wants', 'b', 'start', 13)
d.graph({1: (400, 95, 'T1', 'a'), 2: (500, 95, 'T2', 'c')}, [(1, 2, 'b', None, -40), (2, 1, 'b', None, -40)], r=21, directed=True)
d.text(160, 190, 'locks', 'strong'); d.text(450, 190, 'wait-for graph', 'strong')
C.put('concurrency-control', d, 'Each transaction waits for a lock that the other will never release. In the wait-for graph this is a cycle, and the only way out is to abort one of them.',
      before='**Prevention with timestamps.**')

d = D(640, 270, 'db-waitdie', 'Four cases of wait-die and wound-wait.')
for c, (s, x) in enumerate((('older T1 asks younger T2', 250), ('younger T2 asks older T1', 465))): d.text(x, 22, s, 'strong', size=13.5)
for r, (n, cs) in enumerate((('Wait-die', (('T1 waits', 'c', 'the old one is patient'), ('T2 dies', 'b', 'aborts and retries later'))), ('Wound-wait', (('T1 wounds T2', 'b', 'T2 aborts, T1 gets the lock'), ('T2 waits', 'c', 'the young one is patient'))))):
    y = 45 + r * 112
    d.text(15, y + 45, n, 'strong', 'start')
    for i, (a, k, b) in enumerate(cs):
        x = 150 + i * 215
        d.rect(x, y, 200, 90, k); d.text(x + 100, y + 32, a, k); d.text(x + 100, y + 60, b, 'muted', size=12)
C.put('concurrency-control', d, 'T1 started first, so it is older. In every aborting case the younger transaction is the one that restarts, and waiting always goes in one direction, so a cycle can never form.',
      [('c', 'waits'), ('b', 'someone aborts')],
      before='Memory aid: in **wait-die**')

d = D(620, 190, 'db-tso', 'Timestamp ordering: T5 writes Q too late because T8 has already read it.')
d.line(30, 95, 595, 95, '', True); d.text(590, 114, 'time', 'muted')
for x, a, b, k in ((110, 'T5 starts', 'TS = 5', ''), (235, 'T8 starts', 'TS = 8', ''), (360, 'T8 reads Q', 'R-TS(Q) = 8', 'c'), (500, 'T5 writes Q', 'rejected', 'b')):
    d.line(x, 70, x, 95); d.cell(x - 55, 36, 110, 34, a, k, size=13); d.text(x, 114, b, k or 'muted', size=13)
d.path('M500,130 C480,165 380,165 362,130', 'b', True); d.text(431, 172, '5 < 8: this write should have come first', 'b', size=13)
C.put('concurrency-control', d, 'In timestamp order T5 comes before T8, so T8 should have seen the value written by T5. It has already read the old one, so the write is refused and T5 rolls back.',
      before='Timestamp ordering is **deadlock-free**')

d = D(620, 205, 'db-mvcc', 'Three versions of A; each reader sees the latest version committed before it started.')
d.line(20, 60, 600, 60, '', True); d.text(592, 78, 'time', 'muted')
for x, s, w in ((40, 'A = 100', 175), (217, 'A = 150', 200), (419, 'A = 90', 160)): d.cell(x, 26, w, 32, s, 'a' if x == 217 else '', rx=2, size=14)
for x, t in ((217, 'writer commits'), (419, 'writer commits')): d.line(x, 58, x, 80); d.text(x, 91, t, 'muted', size=12)
for x, y, w, s, v in ((130, 115, 330, 'R1', 'reads 100'), (320, 160, 240, 'R2', 'reads 150')):
    d.line(x + 8, y, x + 8, 62, '', True); d.cell(x, y, w, 32, f'{s} runs: always {v}', 'c', size=13)
    d.text(x - 8, y + 16, f'{s} starts', 'muted', 'end', 12)
C.put('concurrency-control', d, 'Old versions are kept for readers that still need them. R1 goes on reading 100 even after a writer commits 150, so neither of them ever waits.',
      before="PostgreSQL, Oracle and MySQL's InnoDB use MVCC.")

d = D(600, 260, 'db-gran', 'To lock one row in X mode, take IX on the database, table and page first.')
nd = {'db': (270, 30, 'database', 'a'), 't1': (170, 95, 'Student', 'a'), 't2': (390, 95, 'Course', ''), 'p1': (90, 160, 'page 1', ''), 'p2': (250, 160, 'page 2', 'a'), 'r1': (180, 225, 'row 101', ''), 'r2': (320, 225, 'row 102', 'b')}
for a, b in (('db', 't1'), ('db', 't2'), ('t1', 'p1'), ('t1', 'p2'), ('p2', 'r1'), ('p2', 'r2')): d.line(nd[a][0], nd[a][1] + 17, nd[b][0], nd[b][1] - 17, 'a' if nd[b][3] else '')
for x, y, s, k in nd.values(): d.cell(x - 48, y - 17, 96, 34, s, k, size=14)
for y, s, k in ((30, 'IX', 'a'), (95, 'IX', 'a'), (160, 'IX', 'a'), (225, 'X', 'b')):
    d.text(510, y, s, k, size=17)
d.text(535, 128, 'top to', 'muted', 'start'); d.text(535, 146, 'bottom', 'muted', 'start'); d.line(485, 25, 485, 230, '', True)
C.put('concurrency-control', d, 'Updating row 102 takes IX on each ancestor from the top down, then X on the row. Someone who wants to lock the whole Student table sees the IX there and waits, without checking any rows.',
      before='## Summary')

# ---------------------------------------------------------------- recovery
d = D(620, 260, 'db-wal', 'Memory holds buffered pages and log; the log must reach disk before the page.')
panel(d, 15, 35, 590, 85, 'a'); panel(d, 15, 160, 590, 85)
d.text(30, 20, 'memory (lost in a crash)', 'a', 'start', 14); d.text(30, 145, 'disk (survives)', 'strong', 'start', 14)
d.cell(130, 55, 170, 46, 'log: A, 1000 → 500', 'b', size=13); d.cell(380, 55, 170, 46, 'page: A = 500', 'c', size=14)
d.cell(130, 180, 170, 46, 'log file', 'b', size=14); d.cell(380, 180, 170, 46, 'data: A = 1000', 'c', size=14)
d.line(215, 101, 215, 178, 'b', True); d.line(465, 101, 465, 178, '', True, True)
d.text(226, 145, '1. first', 'b', 'start', 14); d.text(476, 145, '2. later', 'strong', 'start', 14)
C.put('recovery', d, 'The page may be written at any convenient time, as long as its log record has gone first. Then the old value 1000 is always available if the change has to be undone.',
      before='A transaction **is committed** at the moment')

d = D(620, 215, 'db-crash', 'Timelines of T1, T2 and T3 with a crash at the end.')
d.line(490, 20, 490, 172, 'b', dash=True); d.text(490, 188, 'crash', 'b')
for i, (s, a, b, w, act, k) in enumerate((('T1', 70, 270, 'A = 150', 'redo', 'c'), ('T2', 140, 490, 'B = 250, D = 450', 'undo', 'b'), ('T3', 330, 490, 'C = 350', 'undo', 'b'))):
    y = 25 + i * 50
    d.text(35, y + 17, s, 'strong'); d.cell(a, y, b - a, 34, w, k, rx=3, size=13); d.text(515, y + 17, act, k, 'start')
    if k == 'c': d.text(b + 10, y + 17, 'commit', 'c', 'start', 13)
d.line(60, 172, 600, 172, '', True); d.text(585, 188, 'time', 'muted')
C.put('recovery', d, 'Draw a bar from start to commit. If the bar ends before the crash, redo it; if the crash cuts it off, undo it.',
      after='- **T3** has start but no commit → **undo**: C = 300.')

d = D(560, 325, 'db-scan', 'The log with undo scanning upwards and redo scanning downwards.')
LOG = (('T1 start', ''), ('T1, A, 100, 150', 'c'), ('T2 start', ''), ('T2, B, 200, 250', 'b'), ('T1 commit', ''), ('T3 start', ''), ('T3, C, 300, 350', 'b'), ('T2, D, 400, 450', 'b'))
for i, (s, k) in enumerate(LOG):
    y = 15 + i * 34
    d.cell(190, y, 180, 30, s, k, rx=2, size=13)
    r = {1: (375, 'A = 150', 'c', 'start')}.get(i)
    if k == 'b': d.text(178, y + 15, {3: 'B = 200', 6: 'C = 300', 7: 'D = 400'}[i], 'b', 'end', 13)
    if r: d.text(382, y + 15, r[1], 'c', 'start', 13)
d.line(90, 280, 90, 22, 'b', True); d.text(80, 150, 'undo', 'b', 'end'); d.line(470, 20, 470, 280, '', True); d.text(480, 150, 'redo', 'c', 'start')
d.text(280, 304, 'crash', 'b')
C.put('recovery', d, 'Undo reads upwards and restores old values of unfinished transactions: D, then C, then B. Redo reads downwards and reapplies new values of committed ones.',
      before='Undo is done first, scanning backwards')

d = D(620, 215, 'db-ckpt', 'Checkpoint: T1 finished before it, T2 spans it, T3 starts after it.')
d.line(250, 20, 250, 172, 'a', dash=True); d.text(250, 188, 'checkpoint {T2}', 'a'); d.line(500, 20, 500, 172, 'b', dash=True); d.text(500, 188, 'crash', 'b')
for i, (s, a, b, k, act) in enumerate((('T1', 70, 175, 'dim', 'nothing'), ('T2', 150, 400, 'c', 'redo'), ('T3', 310, 500, 'b', 'undo'))):
    y = 25 + i * 50
    d.text(35, y + 17, s, 'strong'); d.cell(a, y, b - a, 34, '', k, rx=3); d.text(520, y + 17, act, 'muted' if k == 'dim' else k, 'start')
    if k != 'b': d.text(b + 8, y + 17, 'commit', 'muted' if k == 'dim' else 'c', 'start', 12.5)
d.line(60, 172, 610, 172, '', True)
C.put('recovery', d, 'Suppose T2 commits before the crash and T3 does not. T1 finished before the checkpoint, so its changes are already on disk and recovery ignores it.',
      after='**Example.** In the log `… <T1 commit> <checkpoint {T2}> <T3 start> … crash`: T1 needs nothing; T2 and T3 are examined as above.')

d = D(620, 182, 'db-aries', 'ARIES passes over the log: analysis forward, redo forward, undo backward.')
d.rect(40, 25, 540, 28, '', rx=2); d.text(310, 39, 'log', 'muted')
for x, s, k in ((90, '', 'muted'), (225, '', 'muted'), (350, 'checkpoint', 'a'), (580, 'crash', 'b')): d.line(x, 18, x, 58, 'a' if k == 'a' else 'b' if k == 'b' else '')
d.text(90, 9, 'oldest unfinished start', 'muted', size=12); d.text(225, 9, 'oldest unsaved change', 'muted', size=12); d.text(350, 9, 'checkpoint', 'a', size=12.5); d.text(572, 9, 'crash', 'b', size=12.5)
for y, a, b, s, k, n in ((85, 350, 578, '1. analysis', 'a', 'who was active?'), (125, 225, 578, '2. redo', '', 'repeat everything'), (165, 578, 90, '3. undo', 'b', 'roll back the losers')):
    d.line(a, y, b, y, k, True); d.text(min(a, b) - 10, y, s, {'a': 'a', 'b': 'b'}.get(k, 'strong'), 'end', 13) if min(a, b) > 95 else d.text(330, y - 13, s + ': ' + n, 'b', size=13)
    if min(a, b) > 95: d.text((a + b) / 2, y - 13, n, 'muted', size=12.5)
C.put('recovery', d, 'Analysis starts at the last checkpoint. Redo starts at the oldest change that may not be on disk, and undo goes back to the first record of the oldest unfinished transaction.',
      before='**Shadow paging** avoids a log')

# ---------------------------------------------------------------- NoSQL
d = D(620, 205, 'db-scale', 'Vertical scaling makes one server bigger; horizontal scaling adds servers.')
d.cell(30, 110, 44, 44, '', 'a'); d.line(82, 132, 118, 132, '', True); d.cell(125, 50, 104, 104, 'bigger', 'a')
d.cell(320, 110, 44, 44, '', 'c'); d.line(372, 132, 408, 132, '', True)
for i in range(3):
    for j in range(2): d.cell(418 + i * 54, 56 + j * 54, 44, 44, '', 'c')
d.text(130, 20, 'vertical: one bigger server', 'strong', size=14); d.text(450, 20, 'horizontal: more servers', 'strong', size=14)
d.text(130, 184, 'simple, but there is a limit', 'muted'); d.text(450, 184, 'no fixed limit, but data is spread out', 'muted')
C.put('nosql', d, 'Spreading data over many machines is what makes joins and strict transactions hard, and it is the reason NoSQL systems give some of them up.',
      before='## 2. The four families')

d = D(640, 305, 'db-nosql4', 'Key-value, document, column-family and graph data models.')
for x, y, s in ((10, 10, 'key-value'), (325, 10, 'document'), (10, 158, 'column-family'), (325, 158, 'graph')):
    panel(d, x, y, 305, 138, 'dim', 8); d.text(x + 12, y + 18, s, 'strong', 'start', 14)
for i, (k, v) in enumerate((('cart:101', '…bytes…'), ('session:7', '…bytes…'))):
    y = 48 + i * 42; d.cell(30, y, 95, 32, k, 'a', size=13); d.line(125, y + 16, 163, y + 16, '', True); d.cell(165, y, 130, 32, v, '', size=13)
d.cell(345, 60, 50, 32, '101', 'a', size=13); d.line(395, 76, 420, 76, '', True); d.rect(422, 32, 196, 106, '')
for i, s in enumerate(('name: Rina', 'dept: CSE', 'courses: [ C1, C2 ]')): d.text(436, 56 + i * 28, s, '', 'start', 13)
for i, (k, cs) in enumerate((('101', ('name', 'dept', 'email')), ('102', ('name', 'phone')))):
    y = 208 + i * 42; d.cell(25, y, 46, 32, k, 'a', size=13)
    for j, c in enumerate(cs): d.cell(80 + j * 72, y, 68, 32, c, 'c' if c in ('name', 'dept') else 'b', size=13)
g = {'R': (385, 250, 'Rina', 'a'), 'T': (480, 205, 'Tanvir', 'a'), 'M': (580, 250, 'Mitu', 'a')}
d.edge(g['R'][:2], g['T'][:2], 26, 27, '', True); d.edge(g['T'][:2], g['M'][:2], 27, 26, '', True)
for x, y, s, k in g.values(): d.circle(x, y, 26, s, k, size=12.5)
d.text(480, 272, 'friend of a friend', 'muted', size=12.5)
C.put('nosql', d, 'Key-value stores cannot look inside the value; document stores can. In a column-family store each row may have different columns. A graph stores the connections themselves.',
      before='A document example:')

d = D(620, 215, 'db-shard', 'Replication keeps the same data on every machine; sharding splits it.')
for i in range(3):
    cylinder(d, 25 + i * 90, 50, 74, 100, 'a'); cylinder(d, 345 + i * 90, 50, 74, 100, 'abc'[i])
    for j, s in enumerate(('1–100', '101–200', '201–300')): d.text(62 + i * 90, 84 + j * 22, s, 'a', size=12)
    d.text(382 + i * 90, 106, ('1–100', '101–200', '201–300')[i], 'abc'[i], size=12.5)
d.text(152, 24, 'replication: 3 full copies', 'strong', size=14); d.text(472, 24, 'sharding: 3 different parts', 'strong', size=14)
d.text(152, 176, 'survives failures, faster reads', 'muted'); d.text(472, 176, 'more storage, faster writes', 'muted'); d.text(310, 203, 'numbers are user IDs', 'muted', size=12)
C.put('nosql', d, 'Real systems combine the two: the data is split into shards, and each shard is then replicated on several machines.',
      before='## 4. The CAP theorem')

d = D(560, 260, 'db-cap', 'CAP triangle with CP and AP systems on the sides that include partition tolerance.')
c, a, p = (280, 40), (90, 205), (470, 205)
d.edge(c, a, 34, 34); d.edge(c, p, 34, 34, 'a'); d.edge(a, p, 34, 34, 'b')
for q, s, k in ((c, 'C', ''), (a, 'A', ''), (p, 'P', 'c')): d.circle(*q, 30, s, k, size=19)
d.text(395, 108, 'CP: HBase', 'a', 'start'); d.text(280, 224, 'AP: Cassandra, DynamoDB', 'b'); d.text(165, 108, 'CA: one site only', 'muted', 'end')
d.text(322, 32, 'consistency', 'muted', 'start'); d.text(90, 248, 'availability', 'muted'); d.text(470, 248, 'partition tolerance', 'muted')
C.put('nosql', d, 'Each side of the triangle is a pair you can have together. A system spread over a network cannot avoid partitions, so the real choice is between the two sides that touch P.',
      before='Network partitions **will** happen in real distributed systems')

d = D(620, 250, 'db-partition', 'During a partition, a CP system refuses a read and an AP system answers with old data.')
for x0, t, r, k, n in ((10, 'CP choice', 'refuses', 'a', 'consistent, not available'), (325, 'AP choice', 'answers x = 1', 'b', 'available, but stale')):
    d.text(x0 + 142, 18, t, 'strong')
    d.cell(x0 + 15, 45, 90, 54, 'x = 2', 'c'); d.cell(x0 + 180, 45, 90, 54, 'x = 1', '')
    d.line(x0 + 105, 72, x0 + 180, 72, '', dash=True); d.text(x0 + 142, 72, '✗', 'b', size=22)
    d.text(x0 + 60, 114, 'new value', 'muted'); d.text(x0 + 225, 114, 'old copy', 'muted')
    d.line(x0 + 225, 178, x0 + 225, 126, '', True); d.text(x0 + 214, 158, 'read x', 'strong', 'end', 13)
    d.cell(x0 + 160, 180, 125, 32, r, k, size=13); d.text(x0 + 142, 234, n, 'muted')
C.put('nosql', d, 'The link between the nodes is broken, so the right-hand node missed the update x = 2. When a client asks it for x, it must either refuse or give an old answer.',
      before='When there is no partition, a system can offer both')

print(C.count, 'figures placed')
