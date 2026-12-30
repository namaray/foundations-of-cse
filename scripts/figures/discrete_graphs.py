"""Figures for Discrete Mathematics: counting, recurrences, number theory, graphs, trees, Boolean algebra."""
import math

from _place import Course
from dg import D, N, ov, tidytree

C = Course('discrete-mathematics')


def ring(cx, cy, r, n, start=-90):
    return [(cx + r * math.cos(math.radians(start + 360 * i / n)), cy + r * math.sin(math.radians(start + 360 * i / n))) for i in range(n)]


# ---------------------------------------------------------------- counting
d = D(600, 235, 'dm-prod', 'Tree of choices: 3 shirts, then 2 trousers for each, gives 6 outfits.')
d.dot(300, 20, r=6)
for i in range(3):
    x = 105 + i * 195
    d.line(300, 20, x, 66)
    d.cell(x - 44, 66, 88, 34, f'shirt {i + 1}', 'a')
    for j in range(2):
        xx = x - 47 + j * 94
        d.line(x, 100, xx, 146)
        d.cell(xx - 42, 146, 84, 34, f'trouser {"AB"[j]}', 'b', size=13)
        d.text(xx, 200, f'{i + 1}{"AB"[j]}', 'strong')
d.text(300, 225, '3 × 2 = 6 outfits', 'muted')
C.put('counting', d, 'The product rule as a tree. Every shirt branches into every pair of trousers, so the number of leaves is 3 × 2.',
      before='## 2. The four basic counts')

d = D(600, 170, 'dm-perm', 'Six ordered pairs from A, B, C collapse to three unordered pairs.')
for i, (p, q) in enumerate(('AB', 'AC', 'BC')):
    x = 95 + i * 170
    d.cell(x, 20, 62, 38, f'{p} {q}', 'a'); d.cell(x + 74, 20, 62, 38, f'{q} {p}', 'a')
    d.line(x + 31, 58, x + 58, 116, '', True); d.line(x + 105, 58, x + 78, 116, '', True)
    d.cell(x + 23, 118, 90, 38, f'{{{p}, {q}}}', 'c')
d.text(80, 39, 'ordered', 'a', 'end'); d.text(80, 137, 'unordered', 'c', 'end')
C.put('counting', d, 'Choosing 2 letters from A, B, C. Each combination is counted 2! = 2 times among the permutations, once per order.',
      [('a', 'permutations: P(3, 2) = 6'), ('c', 'combinations: 6 ÷ 2! = 3')],
      before='### Stars and bars')

d = D(560, 115, 'dm-stars', 'Three stars, a bar, five stars, a bar, two stars: the solution 3, 5, 2.')
x, groups = 16, (3, 5, 2)
for g, n in enumerate(groups):
    x0 = x
    for _ in range(n):
        d.cell(x, 15, 40, 40, '★', 'a', rx=3); x += 44
    d.path(f'M{x0},64 v7 h{x - x0 - 4} v-7')
    d.text((x0 + x - 4) / 2, 92, f'x{"₁₂₃"[g]} = {n}', 'strong')
    if g < 2:
        d.cell(x, 15, 40, 40, '|', 'b', rx=3); x += 44
C.put('counting', d, 'The solution 3 + 5 + 2 = 10. There are 12 positions, and choosing which 2 hold the bars fixes the solution: C(12, 2) = 66.',
      [('a', 'star: one unit'), ('b', 'bar: separator')],
      after="**Example.** $x_1 + x_2 + x_3 = 10$ with $x_i \\ge 0$: $\\binom{12}{2} = 66$ solutions. If each $x_i \\ge 1$, substitute $y_i = x_i - 1$ to get $y_1 + y_2 + y_3 = 7$: $\\binom{9}{2} = 36$.")

d = D(560, 150, 'dm-pigeon', 'Numbers 1, 2, 3, 4, 6 in four boxes; the box {3, 6} gets two.')
for i, (lab, vs) in enumerate((('{1, 8}', '1'), ('{2, 7}', '2'), ('{3, 6}', '36'), ('{4, 5}', '4'))):
    x = 15 + i * 137
    d.rect(x, 15, 118, 78, 'b' if len(vs) == 2 else '')
    for j, v in enumerate(vs):
        d.circle(x + 59 + (j - (len(vs) - 1) / 2) * 46, 54, 18, v, 'b' if len(vs) == 2 else 'a')
    d.text(x + 59, 112, lab, 'strong'); 
d.text(280, 138, '3 + 6 = 9', 'b')
C.put('counting', d, 'Five numbers, here 1, 2, 3, 4 and 6, go into four boxes, so one box must hold two. The two numbers in that box add up to 9.',
      before=':::tip[Spotting pigeonhole problems]')

d = D(560, 300, 'dm-pascal', "Pascal's triangle, rows 0 to 5, showing 4 + 6 = 10.")
for n in range(6):
    d.text(40, 28 + n * 48, f'n = {n}', 'muted')
    for k in range(n + 1):
        x, y = 305 + (k - n / 2) * 72, 28 + n * 48
        kind = 'a' if (n, k) in ((4, 1), (4, 2)) else 'b' if (n, k) == (5, 2) else ''
        d.circle(x, y, 19, math.comb(n, k), kind)
for k in (1, 2):
    d.edge((305 + (k - 2) * 72, 220), (305 + (2 - 2.5) * 72, 268), 19, 19, 'a', True)
C.put('counting', d, "Each entry is the sum of the two above it: C(4, 1) + C(4, 2) = 4 + 6 = 10 = C(5, 2). Row n lists the coefficients of (x + y)ⁿ.",
      instead="""```text
              1
            1   1
          1   2   1
        1   3   3   1
      1   4   6   4   1
    1   5  10  10   5   1
```""")

# ---------------------------------------------------------------- recurrences
d = D(640, 175, 'dm-hanoi', 'Tower of Hanoi with 3 discs in four pictures.')
states = [('start', '', [[3, 2, 1], [], []]), ('move 2 discs aside', 'H₂ = 3 moves', [[3], [2, 1], []]),
          ('move the largest', '1 move', [[], [2, 1], [3]]), ('move 2 discs on top', 'H₂ = 3 moves', [[], [], [3, 2, 1]])]
for i, (t, m, pegs) in enumerate(states):
    x0 = 4 + i * 161
    d.line(x0, 110, x0 + 149, 110)
    for p, discs in enumerate(pegs):
        px = x0 + 25 + p * 50
        d.line(px, 40, px, 110)
        for h, s in enumerate(discs):
            w = 14 + s * 11
            d.rect(px - w / 2, 94 - h * 16, w, 15, 'b' if s == 3 else 'a', rx=4)
    d.text(x0 + 75, 132, t, 'strong', size=14); d.text(x0 + 75, 154, m, 'muted')
C.put('recurrence-relations', d, 'H₃ = H₂ + 1 + H₂ = 3 + 1 + 3 = 7. The same three steps work for any number of discs, which gives Hₙ = 2Hₙ₋₁ + 1.',
      [('b', 'largest disc'), ('a', 'the n − 1 smaller discs')],
      before='**Bit strings with no two consecutive 0s.**')

d = D(560, 135, 'dm-bits', 'A valid string of length n is a valid string of length n-1 followed by 1, or of length n-2 followed by 10.')
d.cell(30, 15, 320, 40, 'any valid string of length n − 1'); d.cell(354, 15, 40, 40, '1', 'a')
d.cell(30, 75, 276, 40, 'any valid string of length n − 2'); d.cell(310, 75, 40, 40, '1', 'b'); d.cell(354, 75, 40, 40, '0', 'b')
d.text(412, 35, 'aₙ₋₁ strings', 'a', 'start'); d.text(412, 95, 'aₙ₋₂ strings', 'b', 'start')
C.put('recurrence-relations', d, 'Split by the last bit. If it is 0, the bit before it must be 1. The two cases never overlap, so the counts add.',
      before='So $a_3 = 5$, $a_4 = 8$: Fibonacci numbers again.')

# ---------------------------------------------------------------- number theory
d = D(640, 125, 'dm-div', 'Number line of multiples of 3: 11 is 2 past 9, and -11 is 1 past -12.')
X = lambda v: 25 + (v + 13) * 23.6
d.line(5, 70, 635, 70)
for v in range(-13, 13):
    big = v % 3 == 0
    d.line(X(v), 60 if big else 66, X(v), 80 if big else 74)
    if big:
        d.text(X(v), 95, str(v).replace('-', '−'), 'strong' if v in (-12, 9) else 'muted')
for v, q, lab in ((-11, -12, 'r = 1'), (11, 9, 'r = 2')):
    d.dot(X(v), 70, 'b', 5.5)
    d.path(f'M{X(q):.1f},60 Q{(X(v) + X(q)) / 2:.1f},34 {X(v):.1f},62', 'b', True)
    d.text((X(v) + X(q)) / 2, 30, lab, 'b'); d.text(X(v) + (4 if v < 0 else 0), 115, str(v).replace('-', '−'), 'b')
C.put('number-theory', d, 'Dividing by 3: go to the multiple of 3 at or just below the number, then count up. '
      '11 = 3 · 3 + 2, and −11 = 3 · (−4) + 1, so the remainder is never negative.',
      before='## 2. Primes')

d = D(560, 215, 'dm-sieve', 'Sieve of Eratosthenes up to 50 with the primes highlighted.')
isp = lambda n: n > 1 and all(n % k for k in range(2, n))
for n in range(1, 51):
    x, y = 15 + ((n - 1) % 10) * 53, 10 + ((n - 1) // 10) * 39
    d.cell(x, y, 49, 35, n, 'c' if isp(n) else 'dim' if n > 1 else '', rx=3)
    if n > 1 and not isp(n):
        d.raw(f'<line class="dg-line" x1="{x + 8}" y1="{y + 29}" x2="{x + 41}" y2="{y + 6}"/>')
C.put('number-theory', d, 'Up to 50. Cross out multiples of 2, 3, 5 and 7, then stop, because the next prime, 11, is greater than √50 ≈ 7.07. The 15 numbers left are the primes.',
      [('c', 'prime'), ('dim', 'crossed out'), ('plain', '1 is not prime')],
      after='- The **sieve of Eratosthenes** lists all primes up to $n$ by crossing out multiples of each prime in turn.')

d = D(520, 230, 'dm-gcdvenn', 'Prime factors of 252 and 198: common factors 2, 3, 3.')
d.venn([(200, 115, 95), (320, 115, 95)], ['01'], 'c')
for x, y, s in ((150, 95, 2), (150, 135, 7), (260, 78, 2), (260, 115, 3), (260, 152, 3), (370, 115, 11)):
    d.text(x, y, s, 'strong', size=18)
d.text(60, 40, '252', 'a', size=17); d.text(460, 40, '198', 'a', size=17)
C.put('number-theory', d, '252 = 2 · 2 · 3 · 3 · 7 and 198 = 2 · 3 · 3 · 11. The gcd multiplies the overlap: 2 · 3 · 3 = 18. '
      'The lcm multiplies everything shown once: 2 · 7 · 18 · 11 = 2772.',
      before='$a$ and $b$ are **relatively prime** (coprime)')

k = 1.6
d = D(560, 350, 'dm-euclid', 'A 252 by 198 rectangle cut into squares of side 198, 54, 36 and 18.')
ox, oy = 78, 26
def sq(x, y, s, kind, label=None):
    d.cell(ox + x * k, oy + y * k, s * k, s * k, label if label else s, kind, rx=0, size=13 if s == 18 else None)
sq(0, 0, 198, '')
for i in range(3): sq(198, i * 54, 54, 'a')
sq(198, 162, 36, 'b')
for i in range(2): sq(234, 162 + i * 18, 18, 'c')
d.text(ox + 126 * k, 13, '252', 'strong'); d.text(ox - 24, oy + 99 * k, '198', 'strong')
C.put('number-theory', d, 'The same steps as cutting a 252 × 198 rectangle into the largest possible squares: 1 of side 198, 3 of side 54, 1 of side 36, 2 of side 18. '
      'The last square size, 18, is the gcd.',
      after='The last non-zero remainder is $\\gcd(252, 198) = 18$. The algorithm takes $O(\\log \\min(a, b))$ steps.')

d = D(520, 296, 'dm-clock', 'Clock with 12 positions: counting 17 steps from 0 lands on 5.')
cx, cy = 260, 160
for i, (x, y) in enumerate(ring(cx, cy, 108, 12)):
    d.circle(x, y, 17, i, 'b' if i == 5 else 'a' if i == 0 else '')
pts = []
for s in range(0, 171 * 3 - 10, 6):
    a = math.radians(-90 + s); r = 58 + 20 * s / 510
    pts.append(f'{cx + r * math.cos(a):.1f},{cy + r * math.sin(a):.1f}')
d.path('M' + ' L'.join(pts), 'b', True)
d.text(cx, cy - 10, '17 steps', 'b'); d.text(cx, cy + 12, 'from 0', 'muted')
d.text(260, 18, '0, 12, 24, …', 'a')
d.text(400, 254, '5, 17, 29, …', 'b', 'start'); d.line(332, 254, 394, 254, 'b', dash=True)
C.put('number-theory', d, 'Modulo 12, counting goes round a circle. 17 steps is one full turn (12) plus 5 more, so 17 ≡ 5 (mod 12).',
      before='You can add, subtract and multiply congruences')

d = D(620, 190, 'dm-rsa', 'RSA: the sender encrypts 4 to 31 with the public key; the receiver decrypts 31 to 4 with the private key.')
for x, t in ((10, 'Sender'), (400, 'Receiver')):
    d.rect(x, 40, 210, 100, ''); d.text(x + 105, 22, t, 'strong')
d.text(115, 62, 'message m = 4'); d.cell(25, 85, 180, 40, '4³ mod 33 = 31', 'a')
d.text(505, 120, 'message m = 4'); d.cell(415, 55, 180, 40, '31⁷ mod 33 = 4', 'c')
d.line(222, 90, 398, 90, 'b', True); d.text(310, 74, 'c = 31', 'b'); d.text(310, 108, 'anyone may see this', 'muted', size=12)
d.text(115, 162, "receiver's public key (33, 3)", 'a'); d.text(505, 162, 'private key d = 7', 'c')
C.put('number-theory', d, "The sender uses the receiver's public key (n, e) = (33, 3). Anyone can encrypt with it, but only the holder of d can decrypt.",
      after='- Decrypt: $31^7 \\bmod 33$. Since $31 \\equiv -2$, this is $(-2)^7 = -128 \\equiv 4 \\pmod{33}$. The message is recovered.')

# ---------------------------------------------------------------- graph theory
CUBE = {'000': (0, 90), '001': (90, 90), '010': (0, 0), '011': (90, 0), '100': (38, 54), '101': (128, 54), '110': (38, -36), '111': (128, -36)}
def cube(d, ox, oy, s=1.0, r=15, label=True, hot=(), twocol=True):
    pos = {n: (ox + x * s, oy + y * s) for n, (x, y) in CUBE.items()}
    for a in pos:
        for b in pos:
            if a < b and sum(p != q for p, q in zip(a, b)) == 1:
                d.edge(pos[a], pos[b], r, r, 'b' if (a, b) in hot or (b, a) in hot else '')
    for n, (x, y) in pos.items():
        d.circle(x, y, r, n if label else '', ('a' if n.count('1') % 2 == 0 else 'b') if twocol else '', size=11)

d = D(640, 425, 'dm-special', 'Drawings of K5, C6, W5, Q3 and K3,3.')
p = ring(105, 85, 62, 5)
d.graph({i: (*q, '') for i, q in enumerate(p)}, [(i, j) for i in range(5) for j in range(i)], r=9)
p = ring(320, 85, 62, 6)
d.graph({i: (*q, '', 'ab'[i % 2]) for i, q in enumerate(p)}, [(i, (i + 1) % 6) for i in range(6)], r=9)
p = ring(535, 85, 62, 5)
d.graph({**{i: (*q, '') for i, q in enumerate(p)}, 'h': (535, 85, '', 'c')}, [(i, (i + 1) % 5) for i in range(5)] + [('h', i) for i in range(5)], r=9)
cube(d, 130, 268, 1.05)
d.graph({**{i: (385 + i * 65, 235, '', 'a') for i in range(3)}, **{i + 3: (385 + i * 65, 350, '', 'b') for i in range(3)}},
        [(i, j) for i in range(3) for j in range(3, 6)], r=9)
for x, y, a, b in ((105, 177, 'K₅', '5 vertices, 10 edges'), (320, 177, 'C₆', '6 vertices, 6 edges'), (535, 177, 'W₅', '6 vertices, 10 edges'),
                   (197, 398, 'Q₃', '8 vertices, 12 edges'), (450, 398, 'K₃,₃', '6 vertices, 9 edges')):
    d.text(x - 0, y - 4, a, 'strong'); d.text(x, y + 15, b, 'muted')
C.put('graph-theory', d, 'C₆, Q₃ and K₃,₃ are bipartite: every edge joins a blue vertex to an amber one. K₅ and W₅ contain triangles, so they are not.',
      [('a', 'one side of a bipartite graph'), ('b', 'the other side'), ('c', 'hub of the wheel')],
      after='A graph is **bipartite** if its vertices split into two sets with every edge crossing between them. Equivalently, it has **no odd cycle**. $C_6$ is bipartite; $C_5$ and $K_3$ are not.')

d = D(480, 210, 'dm-hand', 'A graph with 6 edges and degrees 3, 3, 2, 3, 1.')
g = {'A': (190, 40), 'B': (320, 40), 'C': (255, 165), 'D': (90, 120), 'E': (30, 40)}
deg = {'A': 3, 'B': 3, 'C': 2, 'D': 3, 'E': 1}
E = ['AB', 'AC', 'AD', 'BC', 'BD', 'DE']
assert all(sum(v in e for e in E) == n for v, n in deg.items())
d.graph({v: (x, y, v, 'b' if deg[v] % 2 else 'a') for v, (x, y) in g.items()}, E)
for i, v in enumerate(g):
    d.text(390, 35 + i * 27, f'deg({v}) = {deg[v]}', 'b' if deg[v] % 2 else 'a', 'start')
d.line(388, 160, 470, 160); d.text(390, 178, 'sum = 12', 'strong', 'start')
C.put('graph-theory', d, '6 edges, and the degrees add up to 12 = 2 × 6. Four vertices have odd degree, which is an even number, as the lemma requires.',
      [('b', 'odd degree'), ('a', 'even degree')],
      before='Each edge adds 2 to the total. Consequences:')

d = D(520, 215, 'dm-iso', 'A pentagon and a five-pointed star with matching labels: the same graph.')
for cx, order in ((130, 'abcde'), (390, 'adbec')):
    p = ring(cx, 100, 72, 5)
    pos = {v: (*p[i], v, 'a') for i, v in enumerate(order)}
    d.graph(pos, ['ab', 'bc', 'cd', 'de', 'ea'])
d.text(260, 100, '≅', 'strong', size=26)
d.text(130, 200, 'pentagon', 'muted'); d.text(390, 200, 'star', 'muted')
C.put('graph-theory', d, 'Both graphs have exactly the edges ab, bc, cd, de and ea. Only the drawing differs, so they are isomorphic.',
      before='A graph is **connected** if there is a path between every pair of vertices.')

d = D(520, 165, 'dm-bridge', 'Two triangles joined by one edge, which is a bridge.')
d.graph({'A': (50, 30, 'A'), 'B': (50, 130, 'B'), 'C': (180, 80, 'C', 'b'), 'D': (340, 80, 'D', 'b'), 'E': (470, 30, 'E'), 'F': (470, 130, 'F')},
        [('A', 'B'), ('A', 'C'), ('B', 'C'), ('C', 'D', 'b'), ('D', 'E'), ('D', 'F'), ('E', 'F')])
d.text(260, 62, 'bridge', 'b')
C.put('graph-theory', d, 'Removing edge CD splits the graph in two, so it is a bridge. C and D are cut vertices. No other edge or vertex disconnects it.',
      before='## 4. Euler paths and circuits')

BOW = {0: (0, -45), 1: (0, 45), 2: (65, 0), 3: (130, -45), 4: (130, 45)}
BOWE = [(0, 1), (1, 2), (0, 2), (2, 3), (3, 4), (2, 4)]
d = D(640, 235, 'dm-euler', 'Three graphs with degrees: Euler circuit, Euler path, and Konigsberg with neither.')
d.graph({i: (30 + x, 95 + y, 4 if i == 2 else 2, 'a') for i, (x, y) in BOW.items()}, BOWE, r=15)
H = {0: (255, 165), 1: (365, 165), 2: (255, 80), 3: (365, 80), 4: (310, 25)}
HE = [(0, 1), (0, 2), (1, 3), (0, 3), (1, 2), (2, 3), (2, 4), (3, 4)]
hd = {i: sum(i in e for e in HE) for i in H}
d.graph({i: (*H[i], hd[i], 'b' if hd[i] % 2 else 'a') for i in H}, HE, r=15)
K = {'B': (470, 30, 3, 'b'), 'A': (470, 95, 5, 'b'), 'C': (470, 165, 3, 'b'), 'D': (600, 95, 3, 'b')}
d.graph(K, [('A', 'B', '', None, 26), ('A', 'B', '', None, -26), ('A', 'C', '', None, 26), ('A', 'C', '', None, -26), 'AD', 'BD', 'CD'], r=15)
for x, a, b in ((95, 'Euler circuit', 'all degrees even'), (310, 'Euler path only', 'exactly two odd'), (530, 'neither', 'Königsberg: four odd')):
    d.text(x, 203, a, 'strong'); d.text(x, 223, b, 'muted')
C.put('graph-theory', d, 'The number in each vertex is its degree. In the middle graph, a path must start at one odd vertex and end at the other. '
      'In the Königsberg graph, vertices are land and edges are the seven bridges.',
      [('a', 'even degree'), ('b', 'odd degree')],
      before='Checking the degrees takes linear time')

d = D(520, 228, 'dm-ham', 'The cube has a Hamilton circuit but no Euler circuit; the bow tie has an Euler circuit but no Hamilton circuit.')
G = ['000', '001', '011', '010', '110', '111', '101', '100']
cube(d, 60, 70, 1.0, 14, False, hot=[(G[i], G[(i + 1) % 8]) for i in range(8)], twocol=False)
d.graph({i: (325 + x, 85 + y, '', 'b' if i == 2 else '') for i, (x, y) in BOW.items()}, BOWE, r=14)
for x, a, b in ((125, 'Hamilton, not Euler', 'every degree is 3 (odd)'), (390, 'Euler, not Hamilton', 'must cross the centre twice')):
    d.text(x, 194, a, 'strong'); d.text(x, 215, b, 'muted')
C.put('graph-theory', d, 'The two properties are independent. On the cube, the amber route visits all 8 vertices once and returns. '
      'On the bow tie, any closed tour of all the vertices has to pass through the centre vertex twice.',
      before='## 6. Planar graphs')

d = D(520, 235, 'dm-planar', 'K4 drawn with a crossing, then redrawn without crossings, with four faces numbered.')
d.graph({0: (50, 35, ''), 1: (190, 35, ''), 2: (190, 165, ''), 3: (50, 165, '')}, [(i, j) for i in range(4) for j in range(i)], r=11)
q = {0: (390, 25, ''), 1: (290, 180, ''), 2: (490, 180, ''), 3: (390, 125, '')}
d.graph(q, [(i, j) for i in range(4) for j in range(i)], r=11)
for x, y, s in ((360, 115, 1), (420, 115, 2), (390, 160, 3), (485, 70, 4)):
    d.text(x, y, s, 'b')
d.line(215, 100, 272, 100, 'a', True); d.text(243, 82, 'redraw', 'muted')
d.text(120, 215, 'K₄ with a crossing', 'strong'); d.text(390, 215, 'v − e + f = 4 − 6 + 4 = 2', 'strong')
C.put('graph-theory', d, 'K₄ is planar: moving one vertex inside removes the crossing. Its faces are 1, 2, 3 and the outer face 4.',
      before='**Consequences** for a connected simple planar graph with $v \\ge 3$:')

d = D(600, 190, 'dm-colour', 'C6 coloured with 2 colours, C5 with 3 and K4 with 4.')
for cx, n, cols, t in ((100, 6, 'ababab', 'C₆: χ = 2'), (300, 5, 'ababc', 'C₅: χ = 3')):
    p = ring(cx, 80, 62, n)
    d.graph({i: (*p[i], {'a': 1, 'b': 2, 'c': 3}[cols[i]], cols[i]) for i in range(n)}, [(i, (i + 1) % n) for i in range(n)], r=15)
    d.text(cx, 175, t, 'strong')
p = ring(500, 80, 66, 4, -135)
d.graph({i: (*p[i], i + 1, ['a', 'b', 'c', ''][i]) for i in range(4)}, [(i, j) for i in range(4) for j in range(i)], r=15)
d.text(500, 175, 'K₄: χ = 4', 'strong')
C.put('graph-theory', d, 'The numbers are colours. Going round an even cycle, two colours alternate perfectly. On an odd cycle the last vertex touches both, so it needs a third.',
      before='Finding $\\chi(G)$ is NP-hard in general.')

# ---------------------------------------------------------------- trees
d = D(620, 200, 'dm-istree', 'A tree, a graph with a cycle, and a forest.')
T = {0: (100, 30), 1: (50, 85), 2: (150, 85), 3: (20, 145), 4: (80, 145), 5: (150, 145)}
TE = [(0, 1), (0, 2), (1, 3), (1, 4), (2, 5)]
d.graph({i: (*p, '') for i, p in T.items()}, TE, r=11)
d.graph({i: (x + 210, y, '', 'b' if i in (0, 1, 2) else '') for i, (x, y) in T.items()}, [(0, 1, 'b'), (0, 2, 'b'), (1, 2, 'b')] + TE[2:], r=11)
d.graph({i: (x + 425, y, '') for i, (x, y) in T.items()}, [(0, 2)] + TE[2:], r=11)
for x, a, b in ((92, 'tree', '6 vertices, 5 edges'), (302, 'not a tree', '6 edges, one cycle'), (517, 'forest', '6 − 2 = 4 edges, 2 trees')):
    d.text(x, 172, a, 'strong'); d.text(x, 191, b, 'muted')
C.put('trees', d, 'Adding any edge to the tree creates a cycle (middle), and removing any edge disconnects it (right).',
      before='Every tree with at least 2 vertices has at least 2 **leaves**')

d = D(620, 240, 'dm-mary', 'A full 3-ary tree of height 2 with 3 internal vertices and 7 leaves.')
L = lambda: N('', 'c')
tidytree(d, N('', 'a', kids=[N('', 'a', kids=[L(), L(), L()]), L(), N('', 'a', kids=[L(), L(), L()])]), 40, 35, gap=62, dy=80, r=15)
for i, s in enumerate(('level 0 (root)', 'level 1', 'level 2')):
    d.text(490, 35 + i * 80, s, 'muted', 'start')
d.text(230, 228, 'n = 3 · 3 + 1 = 10,   l = 2 · 3 + 1 = 7', 'strong')
C.put('trees', d, 'A full 3-ary tree (m = 3) with i = 3 internal vertices. Every internal vertex has exactly 3 children, and the height is 2.',
      [('a', 'internal vertex'), ('c', 'leaf')],
      before='**Example: a chain letter.**')

d = D(640, 145, 'dm-span', 'The cycle C4 and its four spanning trees.')
for i in range(5):
    x0 = 25 + i * 130 + (0 if i == 0 else 8)
    q = [(x0, 25), (x0 + 65, 25), (x0 + 65, 90), (x0, 90)]
    for e in range(4):
        gone = i == e + 1
        d.edge(q[e], q[(e + 1) % 4], 10, 10, '' if gone or i == 0 else 'a', dash=gone)
    for p in q: d.circle(*p, 10, '')
    d.text(x0 + 32, 125, 'C₄' if i == 0 else f'tree {i}', 'strong')
C.put('trees', d, 'Each spanning tree of C₄ keeps 3 of the 4 edges (blue) and drops one (dashed), so there are 4.',
      after='**Example.** $C_n$ has $n$ spanning trees: remove any one of its $n$ edges.')

d = D(520, 215, 'dm-expr', 'Expression tree for (a + b) times (c - d).')
tidytree(d, N('×', 'a', kids=[N('+', 'a', kids=[N('a'), N('b')]), N('−', 'a', kids=[N('c'), N('d')])]), 35, 35, gap=68, dy=68)
for i, (a, b) in enumerate((('Infix', '(a + b) × (c − d)'), ('Prefix', '× + a b − c d'), ('Postfix', 'a b + c d − ×'))):
    d.text(330, 45 + i * 52, a, 'muted', 'start'); d.text(330, 66 + i * 52, b, 'strong', 'start')
C.put('trees', d, 'Operators are internal vertices and operands are leaves. No brackets are needed in prefix or postfix, because the order alone fixes the tree.',
      before='- **Game trees** for minimax search')

# ---------------------------------------------------------------- Boolean algebra
d = D(630, 180, 'dm-dist', 'Venn diagrams showing that x + yz equals (x + y)(x + z).')
for i, (sh, k, lab) in enumerate(((('0', '1', '01', '02', '12', '012'), '', 'x + y'), (('0', '2', '01', '02', '12', '012'), '', 'x + z'),
                                  (('0', '01', '02', '012', '12'), 'c', 'both = x + yz'))):
    x = 105 + i * 210
    d.venn([(x, 52, 40), (x - 24, 92, 40), (x + 24, 92, 40)], sh, k)
    d.text(x, 32, 'x', 'strong'); d.text(x - 42, 104, 'y', 'strong'); d.text(x + 42, 104, 'z', 'strong')
    d.text(x, 160, lab, 'strong')
d.text(210, 78, '·', 'strong', size=28); d.text(420, 78, '=', 'strong', size=20)
C.put('boolean-algebra', d, 'Each circle is where that variable is 1. The part shaded in both of the first two pictures is all of x, plus the overlap of y and z.',
      before='**Worked example.** Simplify $F = xy + x\\overline{y} + \\overline{x}y$.')

d = D(500, 310, 'dm-major', 'Venn diagram of the majority function: the four regions where at least two variables are 1.')
cs = [(200, 118, 85), (300, 118, 85), (250, 202, 85)]
d.venn(cs, ['01', '02', '12', '012'], 'c')
for x, y, s in ((250, 80, 'm6'), (190, 172, 'm5'), (310, 172, 'm3'), (250, 145, 'm7')):
    d.text(x, y, s, 'strong')
for x, y, s in ((100, 60, 'x'), (400, 60, 'y'), (350, 262, 'z')):
    d.text(x, y, s, 'a', size=18)
C.put('boolean-algebra', d, 'The four minterms fill the three overlaps. m6 and m7 together are the overlap xy, m5 and m7 are xz, and m3 and m7 are yz, which gives F = xy + yz + xz.',
      after='which simplifies to $F = xy + yz + xz$.')


def nand(d, x, y, k='a'):
    """NAND gate with its input side at x, centred on y; the output is at x + 58."""
    d.raw(f'<path class="dg-cell-{k}" d="M{x},{y - 20} h22 a20,20 0 0 1 0,40 h-22 Z"/><circle class="dg-cell-{k}" cx="{x + 47}" cy="{y}" r="5"/>')
    return x + 52

def wire(d, *p):
    d.path('M' + ' L'.join(f'{x},{y}' for x, y in p))

d = D(640, 215, 'dm-nand', 'NOT, AND and OR built from NAND gates.')
# NOT
d.text(12, 90, 'x', 'strong'); wire(d, (22, 90), (40, 90)); wire(d, (55, 80), (40, 80), (40, 100), (55, 100)); o = nand(d, 55, 90)
wire(d, (o, 90), (o + 18, 90)); d.rich(o + 28, 90, ov('x'), 'strong')
# AND
d.text(172, 78, 'x', 'strong'); d.text(172, 102, 'y', 'strong'); wire(d, (182, 78), (205, 78)); wire(d, (182, 102), (205, 102)); o = nand(d, 205, 90)
wire(d, (o, 90), (o + 16, 90)); wire(d, (o + 32, 80), (o + 16, 80), (o + 16, 100), (o + 32, 100)); o = nand(d, o + 32, 90)
wire(d, (o, 90), (o + 14, 90)); d.text(o + 28, 90, 'xy', 'strong')
# OR
for y, v in ((50, 'x'), (130, 'y')):
    d.text(422, y, v, 'strong'); wire(d, (432, y), (445, y)); wire(d, (460, y - 10), (445, y - 10), (445, y + 10), (460, y + 10)); o = nand(d, 460, y)
    wire(d, (o, y), (o + 14, y), (o + 14, 80 if y == 50 else 100), (o + 30, 80 if y == 50 else 100))
o = nand(d, o + 30, 90); wire(d, (o, 90), (o + 10, 90)); d.text(o + 26, 90, 'x+y', 'strong', size=13)
for x, a, b in ((75, 'NOT', '1 gate'), (270, 'AND', '2 gates'), (530, 'OR', '3 gates')):
    d.text(x, 180, a, 'strong'); d.text(x, 201, b, 'muted')
C.put('boolean-algebra', d, 'A NAND with its inputs tied together is a NOT. AND is NAND followed by NOT. OR inverts both inputs first, which works by De Morgan.',
      before='That is why real chips can be built entirely from NAND gates.')

print(C.count, 'figures placed')
