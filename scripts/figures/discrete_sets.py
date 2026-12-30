"""Figures for Discrete Mathematics: logic, proofs, sets, functions and relations."""
import math

from _place import Course
from dg import D, ov, venn_region

C = Course('discrete-mathematics')


# ---------------------------------------------------------------- propositional logic
d = D(520, 230, 'dm-cond', 'Venn diagram: numbers divisible by 4 sit inside the even numbers.')
d.raw('<rect class="dg-cell" x="10" y="10" width="500" height="210" rx="6"/>')
d.raw('<ellipse class="dg-cell-a" cx="240" cy="118" rx="180" ry="92"/>')
d.raw('<ellipse class="dg-cell-b" cx="200" cy="130" rx="95" ry="55"/>')
d.text(240, 46, 'q: even', 'a')
d.text(200, 100, 'p: divisible by 4', 'b')
d.text(200, 138, '4, 8, 12', 'strong')
d.text(350, 124, '2, 6, 10', 'strong')
d.text(462, 124, '1, 3, 5', 'strong')
d.text(462, 34, 'integers', 'muted')
C.put('propositional-logic', d, 'p → q means the p region lies inside the q region. The converse fails because of numbers like 6: '
      'inside q but outside p. The contrapositive holds because anything outside q is also outside p.',
      after='- Contrapositive: "If a number is not even, it is not divisible by 4." True, like the original.')

d = D(520, 230, 'dm-four', 'The conditional and contrapositive are equivalent; the converse and inverse are equivalent.')
for x, y, a, b, k in ((20, 20, 'Conditional', 'p → q', 'a'), (330, 20, 'Converse', 'q → p', 'b'),
                      (20, 150, 'Inverse', '¬p → ¬q', 'b'), (330, 150, 'Contrapositive', '¬q → ¬p', 'a')):
    d.rect(x, y, 170, 60, k)
    d.text(x + 85, y + 20, a, 'muted')
    d.text(x + 85, y + 41, b, k)
d.line(190, 74, 330, 156, 'a')
d.line(190, 156, 330, 74, 'b')
d.text(260, 97, '≡', 'strong', size=22)
C.put('propositional-logic', d, 'The diagonals are equivalent pairs. Boxes of different colours are not equivalent to each other.',
      after='The converse and inverse are equivalent **to each other** (one is the contrapositive of the other).')

d = D(560, 150, 'dm-infer', 'Chain of inference from sunny to swimming to home late, then backwards from not home late.')
for x, a, b in ((10, 's', 'sunny'), (215, 'w', 'swimming'), (420, 'h', 'home late')):
    d.rect(x, 20, 130, 40, 'a')
    d.text(x + 65, 40, f'{a}: {b}', 'a')
d.line(140, 40, 213, 40, 'a', True)
d.line(345, 40, 418, 40, 'a', True)
d.cell(420, 100, 130, 40, '¬h (given)', 'b')
d.cell(10, 100, 130, 40, 'so ¬s', 'c')
d.line(420, 120, 142, 120, 'b', True)
d.text(280, 104, 'modus tollens on s → h', 'muted')
C.put('propositional-logic', d, 'The two conditionals chain forwards into s → h. Knowing ¬h, modus tollens runs the chain backwards to ¬s.',
      after='5. $\\neg s$ (modus tollens on 3, 4)')

# ---------------------------------------------------------------- predicate logic
d = D(620, 190, 'dm-quant', 'Every S is P: S inside P. Some S is P: S and P overlap. No S is P: S and P are apart.')
d.raw('<circle class="dg-cell-a" cx="105" cy="90" r="75"/><circle class="dg-cell-b" cx="105" cy="105" r="40"/>')
d.text(105, 38, 'P', 'a'); d.text(105, 105, 'S', 'b')
d.raw('<circle class="dg-cell-b" cx="275" cy="90" r="55"/><circle class="dg-cell-a" cx="345" cy="90" r="55"/>')
d.venn([(275, 90, 55), (345, 90, 55)], ['01'], 'c')
d.text(250, 90, 'S', 'b'); d.text(370, 90, 'P', 'a'); d.dot(310, 82); d.text(310, 100, 'x', 'strong')
d.raw('<circle class="dg-cell-b" cx="465" cy="90" r="45"/><circle class="dg-cell-a" cx="572" cy="90" r="45"/>')
d.text(465, 90, 'S', 'b'); d.text(572, 90, 'P', 'a')
for x, s in ((105, 'Every S is P'), (310, 'Some S is P'), (522, 'No S is P')):
    d.text(x, 180, s, 'strong')
C.put('predicate-logic', d, '"Every" puts S inside P: nothing is in S and outside P. "Some" only needs one x in the overlap. '
      '"No S is P" is the negation of "Some S is P".',
      before='**Example.** Domain: all people. $S(x)$: "$x$ is a student"')


def cols(d, x, left, right, arrows, title=None, h=170, w=170, rx=30, y0=30, note=None, lk=None, rk=None, names=None):
    """Two ovals of points with arrows; arrows are (i, j[, kind])."""
    lx, rrx = x + 32, x + w - 32
    cy = y0 + h / 2
    d.ellipse(lx, cy, rx, h / 2)
    d.ellipse(rrx, cy, rx, h / 2)
    yy = lambda n, i: cy + (i - (n - 1) / 2) * (h - 50) / max(n - 1, 2) * (1 if n > 2 else 1.2)
    for i, v in enumerate(left):
        d.text(lx - 10, yy(len(left), i), v, (lk or {}).get(i, 'strong')); d.dot(lx + 8, yy(len(left), i))
    for i, v in enumerate(right):
        d.text(rrx + 10, yy(len(right), i), v, (rk or {}).get(i, 'strong')); d.dot(rrx - 8, yy(len(right), i))
    for a in arrows:
        i, j, k = (*a, 'a')[:3]
        d.edge((lx + 8, yy(len(left), i)), (rrx - 8, yy(len(right), j)), 6, 5, k, True)
    if names:
        d.text(lx, y0 - 13, names[0], 'muted'); d.text(rrx, y0 - 13, names[1], 'muted')
    if title:
        d.text(x + w / 2, y0 + h + 20, title, 'strong')
    if note:
        d.text(x + w / 2, y0 + h + 40, note, 'muted')


d = D(520, 250, 'dm-nested', 'For all x there exists y: each arrow may go to a different person. There exists y for all x: every arrow goes to the same person.')
P = ['Ali', 'Bea', 'Cy']
cols(d, 15, ['1', '2', '3'], ['a', 'b', 'c'], [(0, 1), (1, 0), (2, 2)], '∀x ∃y L(x, y)', note='each x has its own y', w=220, names=('x', 'y'))
cols(d, 285, ['1', '2', '3'], ['a', 'b', 'c'], [(0, 1, 'b'), (1, 1, 'b'), (2, 1, 'b')], '∃y ∀x L(x, y)', note='one y works for every x', w=220, names=('x', 'y'), rk={1: 'b'})
C.put('predicate-logic', d, 'An arrow from x to y means L(x, y). On the right, everyone also loves somebody, which is why ∃y ∀x implies ∀x ∃y. '
      'The left picture shows why the reverse fails.',
      after='The second statement implies the first, but not the other way round.')

# ---------------------------------------------------------------- proof techniques
d = D(600, 230, 'dm-domino', 'Induction as dominoes. With a base case all fall; without one, none is pushed.')
for row, (y, first, kind, lab) in enumerate(((20, 'b', 'c', 'Base case + inductive step: everything falls'),
                                             (135, 'dim', 'dim', 'Inductive step only: nothing starts the chain'))):
    for i, s in enumerate(['P(1)', 'P(2)', 'P(3)', 'P(4)', '…']):
        x = 60 + i * 105
        d.cell(x, y, 58, 58, s, first if i == 0 else kind, size=14)
        if i < 4:
            d.line(x + 58, y + 29, x + 103, y + 29, '' if row else 'a', True, dash=bool(row))
    if row == 0:
        d.line(15, y + 29, 58, y + 29, 'b', True)
    d.text(300, y + 76, lab, 'muted')
C.put('proof-techniques', d, 'Each arrow is the inductive step P(k) ⇒ P(k + 1). The base case is the push that makes the first one true.',
      [('b', 'base case'), ('c', 'proved by the chain'), ('dim', 'never proved')],
      after='Like dominoes: the first one falls, and each one knocks over the next, so they all fall.')

d = D(460, 215, 'dm-stairs', 'Two copies of the staircase 1 + 2 + 3 + 4 fill a 4 by 5 rectangle.')
s = 36
for r in range(4):
    for c in range(5):
        d.cell(140 + c * s, 40 + r * s, s, s, '', 'a' if c <= r else 'b', rx=2)
for r in range(4):
    d.text(128, 40 + r * s + s / 2, r + 1, 'a', 'end')
d.text(140 + 2.5 * s, 22, 'n + 1 = 5 columns', 'strong')
d.text(335, 40 + 2 * s, 'n = 4 rows', 'strong', 'start')
d.text(230, 203, '2 × (1 + 2 + 3 + 4) = 4 × 5', 'strong')
C.put('proof-techniques', d, 'Why the formula is true for n = 4: two copies of 1 + 2 + 3 + 4 fill a rectangle of n(n + 1) squares, so one copy is half of it.',
      [('a', '1 + 2 + 3 + 4'), ('b', 'a second copy, turned round')],
      before='**Another example.** Prove that $3 \\mid (n^3 - n)$')

# ---------------------------------------------------------------- sets
d = D(620, 210, 'dm-numsets', 'Nested number sets: N inside Z inside Q inside R.')
for x, y, w, h, k, name, ex in ((10, 10, 600, 190, '', 'ℝ reals', '√2, π, −√5'),
                                (150, 30, 445, 150, 'a', 'ℚ rationals', '1/2, −3/4'),
                                (300, 50, 280, 110, 'b', 'ℤ integers', '−1, −2, −3'),
                                (440, 70, 125, 70, 'c', 'ℕ naturals', '1, 2, 3')):
    d.rect(x, y, w, h, k, rx=14)
    cx = x + (62 if k == 'c' else 70)
    d.text(cx, 92, name, k or 'strong')
    d.text(cx, 118, ex)
C.put('sets', d, 'Each set contains the next: ℕ ⊂ ℤ ⊂ ℚ ⊂ ℝ. The numbers shown in a box belong to that set but not to the next one in.',
      before='- **Cardinality** $|A|$: the number of elements.')


def pair(d, cx, cy, r=42, off=26):
    return [(cx - off, cy, r), (cx + off, cy, r)]


d = D(600, 170, 'dm-setrel', 'Three ways two sets can relate: subset, overlapping, disjoint.')
d.raw('<circle class="dg-cell-b" cx="100" cy="72" r="62"/><circle class="dg-cell-a" cx="100" cy="86" r="34"/>')
d.text(100, 30, 'B', 'b'); d.text(100, 86, 'A', 'a')
d.venn([(270, 72, 52), (330, 72, 52)]); d.text(246, 72, 'A', 'a'); d.text(354, 72, 'B', 'b')
d.raw('<circle class="dg-cell-a" cx="455" cy="72" r="42"/><circle class="dg-cell-b" cx="550" cy="72" r="42"/>')
d.text(455, 72, 'A', 'a'); d.text(550, 72, 'B', 'b')
for x, s in ((100, 'A ⊆ B'), (300, 'overlapping'), (502, 'disjoint')):
    d.text(x, 156, s, 'strong')
C.put('sets', d, 'Subset: every element of A is also in B. Overlapping: some elements are shared. Disjoint: none are.',
      before='The **power set** $\\mathcal{P}(A)$ is the set of all subsets of $A$.')

d = D(630, 350, 'dm-setops', 'Venn diagrams of union, intersection, both differences, complement and symmetric difference.')
for i, (name, sh) in enumerate((('A ∪ B', ['0', '1', '01']), ('A ∩ B', ['01']), ('A ⊕ B', ['0', '1']),
                                ('A − B', ['0']), ('B − A', ['1']), ('c', ['1', '']))):
    x, y = 10 + (i % 3) * 210, 10 + (i // 3) * 175
    cs = pair(d, x + 95, y + 72)
    d.venn(cs, sh, rect=(x, y, 190, 130))
    d.text(x + 42, y + 72, 'A', 'strong'); d.text(x + 148, y + 72, 'B', 'strong')
    d.text(x + 176, y + 15, 'U', 'muted')
    if name == 'c':
        d.rich(x + 95, y + 148, ov('A') + ' (complement of A)', 'strong')
    else:
        d.text(x + 95, y + 148, name, 'strong')
C.put('sets', d, 'The shaded region is the result. The rectangle is the universal set U.',
      before='**Example.** $U = \\{1, \\dots, 8\\}$')

d = D(460, 230, 'dm-setex', 'Venn diagram of A = {1,2,3,4} and B = {3,4,5,6} in U = {1..8}.')
cs = [(180, 118, 82), (280, 118, 82)]
d.venn(cs, ['01'], rect=(10, 10, 440, 210))
d.text(120, 28, 'A', 'strong'); d.text(340, 28, 'B', 'strong'); d.text(434, 28, 'U', 'muted')
for x, y, s in ((135, 98, 1), (135, 138, 2), (230, 98, 3), (230, 138, 4), (325, 98, 5), (325, 138, 6), (415, 98, 7), (415, 138, 8)):
    d.text(x, y, s)
C.put('sets', d, 'Each element goes in exactly one region. 3 and 4 are in both sets, so they go in the overlap; 7 and 8 are in neither.',
      after='- $A - B = \\{1, 2\\}$, $\\;\\overline{A} = \\{5, 6, 7, 8\\}$, $\\;A \\oplus B = \\{1, 2, 5, 6\\}$')

d = D(630, 175, 'dm-demorgan', 'De Morgan: outside A, intersected with outside B, is everything outside A union B.')
for i, (sh, k, lab) in enumerate(((['1', ''], '', ov('A')), (['0', ''], '', ov('B')),
                                  ([''], 'c', f"{ov('A')} ∩ {ov('B')} = {ov('A ∪ B')}"))):
    x = 10 + i * 210
    d.venn(pair(d, x + 95, 82), sh, k, rect=(x, 10, 190, 130))
    d.text(x + 42, 82, 'A', 'strong'); d.text(x + 148, 82, 'B', 'strong')
    d.rich(x + 95, 160, lab, 'strong')
d.text(210, 75, '∩', 'strong', size=18); d.text(420, 75, '=', 'strong', size=18)
C.put('sets', d, 'De Morgan in pictures. Shade everything outside A, then everything outside B. '
      'The part shaded in both is exactly what lies outside A ∪ B.',
      before='**Proving an identity by membership.**')

d = D(400, 175, 'dm-cart', 'The Cartesian product of {1,2} and {x,y} as a 2 by 2 grid of pairs.', 0)
d.text(70, 20, 'A × B', 'muted')
for i, b in enumerate('xy'):
    d.text(165 + i * 110, 20, b, 'b')
for r, a in enumerate('12'):
    d.text(80, 65 + r * 60, a, 'a')
    for i, b in enumerate('xy'):
        d.cell(115 + i * 110, 40 + r * 60, 100, 50, f'({a}, {b})')
C.put('sets', d, 'One row for each element of A and one column for each element of B, so |A × B| = 2 × 2 = 4.',
      before='A **relation** from $A$ to $B$ is any subset of $A \\times B$.')

d = D(500, 330, 'dm-incexc', 'Three-set Venn diagram: 27, 14 and 7 in one set only, 13, 7 and 3 in two, 3 in all three, 26 outside.')
cs = [(200, 125, 88), (300, 125, 88), (250, 210, 88)]
d.venn(cs, ['01', '02', '12'], rect=(10, 10, 480, 310))
d.raw(f'<path class="dg-region-b" d="{venn_region(cs, {0, 1, 2})}"/>')
for x, y, r in cs:
    d.raw(f'<circle class="dg-outline" cx="{x}" cy="{y}" r="{r}"/>')
for x, y, s in ((160, 105, 27), (340, 105, 14), (250, 258, 7), (250, 88, 13), (190, 182, 7), (310, 182, 3), (250, 153, 3), (440, 290, 26)):
    d.text(x, y, s, 'strong', size=17)
d.text(100, 50, 'by 2', 'a'); d.text(400, 50, 'by 3', 'a'); d.text(365, 262, 'by 5', 'a'); d.text(440, 268, 'none', 'muted')
C.put('sets', d, 'The same count region by region. Fill the centre first (3), then the pairs (16 − 3 = 13, 10 − 3 = 7, 6 − 3 = 3), '
      'then the singles (for example 50 − 13 − 7 − 3 = 27). The seven regions add up to 74.',
      [('b', 'divisible by all three'), ('a', 'by exactly two'), ('plain', 'by one or none')],
      after='So 74 numbers are divisible by at least one of them, and $100 - 74 = 26$ by none.')

d = D(480, 235, 'dm-cantor', 'Cantor diagonal: change the i-th digit of the i-th number to build a number not in the list.')
rows = ['5103', '3333', '1415', '7182']
for r, ds in enumerate(rows):
    y = 12 + r * 38
    d.text(70, y + 17, f'{r + 1}st 2nd 3rd 4th'.split()[0] if r == 0 else ['2nd', '3rd', '4th'][r - 1], 'muted')
    d.text(125, y + 17, '0.', 'strong')
    for i, c in enumerate(ds):
        d.cell(145 + i * 46, y, 42, 34, c, 'b' if i == r else '', rx=3)
    d.text(350, y + 17, '…', 'muted')
d.text(70, 205, 'new', 'c'); d.text(125, 205, '0.', 'strong')
for i, r in enumerate(range(4)):
    d.cell(145 + i * 46, 188, 42, 34, int(rows[r][i]) + 1, 'c', rx=3)
d.text(350, 205, '…', 'muted')
C.put('sets', d, 'Here each diagonal digit is increased by 1. The new number differs from the 1st in digit 1, from the 2nd in digit 2, and so on, so it is nowhere in the list.',
      before='The same diagonal idea shows $|\\mathcal{P}(A)| > |A|$')

d = D(460, 210, 'dm-class', 'C only 15, both 10, Java only 10, neither 5.')
d.venn([(180, 108, 78), (280, 108, 78)], ['01'], rect=(10, 10, 440, 190))
for x, y, s in ((140, 108, 15), (230, 108, 10), (320, 108, 10), (415, 170, 5)):
    d.text(x, y, s, 'strong', size=17)
d.text(85, 40, 'C', 'a'); d.text(375, 40, 'Java', 'a')
C.put('sets', d, 'Start with the overlap (10), then 25 − 10 = 15 and 20 − 10 = 10. That leaves 40 − 35 = 5 outside.',
      after='$|C \\cup J| = 25 + 20 - 10 = 35$, so $40 - 35 = 5$ study neither.')

# ---------------------------------------------------------------- functions
d = D(630, 250, 'dm-func', 'A valid function, and two rules that are not functions.')
cols(d, 5, 'abc', '123', [(0, 0), (1, 1), (2, 1)], 'function', w=190, names=('A', 'B'), note='range {1, 2}, 3 is unused', rk={0: 'c', 1: 'c'})
cols(d, 220, 'abc', '123', [(0, 0), (1, 1)], 'not a function', w=190, names=('A', 'B'), note='c has no output', lk={2: 'b'})
cols(d, 435, 'abc', '123', [(0, 0, 'b'), (0, 1, 'b'), (1, 1), (2, 2)], 'not a function', w=190, names=('A', 'B'), note='a has two outputs', lk={0: 'b'})
C.put('functions', d, 'Every input needs exactly one arrow. It is fine for outputs to be shared or unused: the range is the part of the codomain that is hit.',
      after='A rule fails to be a function if some input has **no** output, or **more than one**.')

d = D(640, 235, 'dm-inj', 'Four arrow diagrams: one-to-one only, onto only, bijection, neither.')
for i, (l, r, a, t, n) in enumerate((('abc', '1234', [(0, 0), (1, 2), (2, 3)], 'one-to-one only', '2 is never hit'),
                                     ('abcd', '123', [(0, 0), (1, 1), (2, 1), (3, 2)], 'onto only', '2 is hit twice'),
                                     ('abc', '123', [(0, 1), (1, 0), (2, 2)], 'bijection', 'each hit exactly once'),
                                     ('abc', '123', [(0, 0), (1, 0), (2, 1)], 'neither', '1 hit twice, 3 missed'))):
    cols(d, i * 160, l, r, a, t, w=160, y0=10, note=n, rx=28)
C.put('functions', d, 'Look at the right-hand side. One-to-one: no point has two arrows coming in. Onto: no point is left without an arrow.',
      before='**Examples** with domain and codomain as stated:')

d = D(560, 230, 'dm-comp', 'Composition: g sends 1 to 2, then f sends 2 to 4, so f after g sends 1 to 4.')
for x, vs, k in ((70, '123', ''), (280, '234', ''), (490, ['4', '9', '16'], '')):
    d.ellipse(x, 95, 42, 78)
    for i, v in enumerate(vs):
        d.text(x, 50 + i * 45, v, 'strong')
for i in range(3):
    d.line(88, 50 + i * 45, 262, 50 + i * 45, 'a', True)
    d.line(298, 50 + i * 45, 470, 50 + i * 45, 'b', True)
d.text(175, 30, 'g(x) = x + 1', 'a'); d.text(385, 30, 'f(x) = x²', 'b')
d.path('M70,176 C130,222 430,222 488,177', '', True)
d.text(280, 194, '(f ∘ g)(x) = (x + 1)²', 'strong')
C.put('functions', d, 'f ∘ g means g first, then f. Follow 1: g sends it to 2, and f sends 2 to 4.',
      before='Composition is **not** commutative in general')

d = D(640, 130, 'dm-floor', 'Number line: floor moves left, ceiling moves right.')
X = lambda v: 320 + v * 74
d.line(10, 80, 630, 80)
for v in range(-4, 5):
    d.line(X(v), 74, X(v), 86); d.text(X(v), 102, str(v).replace('-', '−'), 'strong' if v in (-3, -2, 2, 3) else 'muted')
for v in (-2.7, 2.7):
    d.dot(X(v), 80, 'b', 5.5); d.text(X(v), 122, str(v).replace('-', '−'), 'b')
    f, c = math.floor(v), math.ceil(v)
    d.path(f'M{X(v):.1f},72 Q{(X(v) + X(f)) / 2:.1f},38 {X(f):.1f},70', 'a', True)
    d.path(f'M{X(v):.1f},72 Q{(X(v) + X(c)) / 2:.1f},38 {X(c):.1f},70', 'b', True)
    d.text(X(f) - 6, 38, 'floor', 'a', 'end' if v > 0 else 'middle'); d.text(X(c) + 8, 38, 'ceiling', 'b', 'middle' if v > 0 else 'start')
C.put('functions', d, 'Floor always moves left and ceiling always moves right. That is why ⌊−2.7⌋ is −3, not −2.',
      before='They appear throughout algorithm analysis')

# ---------------------------------------------------------------- relations
d = D(560, 260, 'dm-divrel', 'The relation divides on {1,2,3,4} as a matrix and as a directed graph.')
for i in range(4):
    d.text(75 + i * 42, 38, i + 1, 'a'); d.text(35, 72 + i * 42, i + 1, 'a')
    for j in range(4):
        on = (j + 1) % (i + 1) == 0
        d.cell(54 + j * 42, 51 + i * 42, 42, 42, int(on), ('b' if i == j else 'a') if on else '', rx=2)
d.text(138, 242, 'matrix', 'strong')
nodes = {1: (350, 75, '1'), 2: (490, 75, '2'), 3: (350, 185, '3'), 4: (490, 185, '4')}
d.graph(nodes, [(1, 2), (1, 3), (1, 4), (2, 4)], directed=True)
for n, a in ((1, 135), (2, 45), (3, 225), (4, 315)):
    d.loop(*nodes[n][:2], 18, a, 'b')
d.text(420, 242, 'directed graph', 'strong')
C.put('relations', d, 'Row a, column b is 1 when a divides b. Each 1 off the diagonal is an arrow; each 1 on the diagonal is a loop.',
      [('a', 'pair with a ≠ b'), ('b', 'pair (a, a)')],
      after='- **Directed graph:** one vertex per element, an arrow $a \\to b$ for each pair, and a loop for $(a, a)$.')

d = D(640, 185, 'dm-props', 'Small digraphs showing reflexive, symmetric, antisymmetric and transitive.')
g = {1: (45, 85, 'a'), 2: (115, 85, 'b')}
d.graph(g, [(1, 2)], directed=True)
for n in g: d.loop(*g[n][:2], 18, 90, 'b')
d.graph({1: (205, 85, 'a'), 2: (285, 85, 'b')}, [(1, 2, 'a', None, -32), (2, 1, 'a', None, -32)], directed=True)
d.graph({1: (365, 85, 'a'), 2: (445, 85, 'b')}, [(1, 2, 'a')], directed=True)
d.graph({1: (525, 105, 'a'), 2: (570, 45, 'b'), 3: (615, 105, 'c')}, [(1, 2), (2, 3), (1, 3, 'b')], directed=True)
for x, s, n in ((80, 'reflexive', 'loop on every vertex'), (245, 'symmetric', 'always two-way'),
                (405, 'antisymmetric', 'never two-way'), (565, 'transitive', 'shortcut a → c')):
    d.text(x, 148, s, 'strong'); d.text(x, 170, n, 'muted')
C.put('relations', d, 'What to look for in the directed graph.', before='**Examples on $\\mathbb{Z}$:**')

d = D(600, 190, 'dm-closure', 'Transitive closure of 1 to 2 to 3 to 4 adds 1 to 3, 2 to 4 and 1 to 4.')
for x0, extra, t in ((35, 0, 'R'), (340, 1, 'transitive closure of R')):
    n = {i: (x0 + (i - 1) * 75, 90, str(i)) for i in range(1, 5)}
    e = [(1, 2), (2, 3), (3, 4)]
    if extra: e += [(1, 3, 'b', None, -75), (2, 4, 'b', None, 75), (1, 4, 'b', None, -140)]
    d.graph(n, e, directed=True)
    d.text(x0 + 112, 172, t, 'strong')
C.put('relations', d, 'The added arrows (amber) join every pair that was already connected by a longer path.',
      before='## 4. Equivalence relations')

d = D(560, 185, 'dm-classes', 'The integers split into three classes modulo 3.')
for i, (k, vs) in enumerate((('a', '−3 0 3 6'), ('b', '−2 1 4 7'), ('c', '−1 2 5 8'))):
    x = 10 + i * 180
    d.rect(x, 10, 180, 135, k, rx=0)
    d.text(x + 90, 32, f'[{i}]', k)
    for j, v in enumerate(vs.split()):
        d.text(x + 60 + (j % 2) * 60, 68 + (j // 2) * 32, v, 'strong')
    d.text(x + 90, 128, '…', 'muted')
    d.text(x + 90, 168, f'remainder {i}', 'muted')
C.put('relations', d, 'Every integer is in exactly one class: no gaps and no overlaps. Two numbers are related exactly when they are in the same box.',
      before='## 5. Partial orders')

d = D(400, 320, 'dm-hasse12', 'Hasse diagram of divisibility on 1, 2, 3, 4, 6, 12.', 0)
d.graph({12: (200, 30, '12', 'b'), 4: (120, 110, '4'), 6: (240, 110, '6'), 2: (160, 200, '2'), 3: (300, 200, '3'), 1: (220, 285, '1', 'c')},
        [(1, 2), (1, 3), (2, 4), (2, 6), (3, 6), (4, 12), (6, 12)])
d.text(230, 30, 'greatest', 'b', 'start'); d.text(250, 285, 'least', 'c', 'start')
C.put('relations', d, 'Read upwards: a number divides everything you can reach by going up. 4 and 6 are not joined by an upward path, so they are incomparable.',
      instead="""```text
        12
       /  \\
      4    6
      |  /  \\
      2      3
       \\    /
         1
```""")

d = D(460, 330, 'dm-hassep', 'Hasse diagram of the subsets of {a, b, c} ordered by inclusion.')
pos = {'': (230, 300), 'a': (100, 215), 'b': (230, 215), 'c': (360, 215), 'ab': (100, 120), 'ac': (230, 120), 'bc': (360, 120), 'abc': (230, 35)}
for s in pos:
    for t in pos:
        if len(t) == len(s) + 1 and set(s) <= set(t):
            d.line(pos[s][0], pos[s][1] - 16, pos[t][0], pos[t][1] + 16)
for s, (x, y) in pos.items():
    d.cell(x - 42, y - 17, 84, 34, '{' + ', '.join(s) + '}' if s else '∅', {0: 'c', 3: 'b'}.get(len(s), ''))
C.put('relations', d, 'All 8 subsets of {a, b, c} ordered by ⊆. Each step up adds one element. The join of two sets is their union, and the meet is their intersection.',
      after='A **lattice** is a poset where every pair has both a join and a meet. Divisibility on the divisors of 12 is a lattice.')

print(C.count, 'figures placed')
