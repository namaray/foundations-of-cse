"""Shapes shared by the Database Systems figures: tables, ER notation and timelines."""
from html import escape


def under(s):
    return f'<tspan text-decoration="underline">{escape(str(s))}</tspan>'


def table(d, x, y, cols, rows, w, title=None, hl=None, rh=28, keys=(), size=13, title_kind='strong'):
    """Draw a table; w is one width or a list. hl maps (row, col), (row, None) or (None, col) to a kind.
    Returns at(row, col) -> centre of a cell, with row -1 for the header."""
    hl = hl or {}
    ws = w if isinstance(w, (list, tuple)) else [w] * len(cols)
    xs = [x + sum(ws[:i]) for i in range(len(ws))]
    if title:
        d.text(x, y - 13, title, title_kind, 'start', size=14)
    for i, c in enumerate(cols):
        d.rect(xs[i], y, ws[i], rh, 'head', rx=0)
        d.rich(xs[i] + ws[i] / 2, y + rh / 2, under(c) if c in keys else escape(c), 'strong', size=size)
    late = []
    for r, row in enumerate(rows):
        for i, v in enumerate(row):
            k = hl.get((r, i), hl.get((r, None), hl.get((None, i), '')))
            a = (xs[i], y + (r + 1) * rh, ws[i], rh, v, k, 0, size)
            late.append(a) if k else d.cell(*a)
    for a in late:
        d.cell(*a)
    return lambda r, c: (xs[c] + ws[c] / 2, y + (r + 1.5) * rh)


# ---- entity-relationship notation; every position is a centre ----
def ent(d, x, y, label, weak=False, w=None):
    w = w or 9 * len(label) + 32
    d.rect(x - w / 2, y - 21, w, 42, 'a', rx=2)
    if weak:
        d.rect(x - w / 2 + 5, y - 16, w - 10, 32, 'a', rx=1)
    d.text(x, y, label, 'a')


def rel(d, x, y, label, weak=False, w=None, h=62):
    w = w or 8.6 * len(label) + 62
    for q in ((0, 6) if weak else (0,)):
        a, b = w / 2 - q * 1.7, h / 2 - q
        d.raw(f'<path class="dg-cell-b" d="M{x - a:.1f},{y} L{x},{y - b:.1f} L{x + a:.1f},{y} L{x},{y + b:.1f} Z"/>')
    d.text(x, y, label, 'b', size=14)


def att(d, x, y, label, t='', rx=None):
    """t: '', 'key', 'partial' (weak entity's key), 'multi' (double oval) or 'derived' (dashed oval)."""
    rx = rx or 4.3 * len(label) + 17
    dash = ' stroke-dasharray="5 4"' if t == 'derived' else ''
    d.raw(f'<ellipse class="dg-cell" cx="{x}" cy="{y}" rx="{rx:.1f}" ry="18"{dash}/>')
    if t == 'multi':
        d.raw(f'<ellipse class="dg-cell" cx="{x}" cy="{y}" rx="{rx - 5:.1f}" ry="13.5"/>')
    d.rich(x, y, under(label) if t == 'key' else escape(label), size=13)
    if t == 'partial':
        h = 3.4 * len(label)
        d.raw(f'<line class="dg-line" x1="{x - h:.1f}" y1="{y + 9}" x2="{x + h:.1f}" y2="{y + 9}" stroke-dasharray="3 2.5"/>')


def link(d, p, q, total=False, label=None, at=.5, off=12):
    """Line between two centres, double for total participation; label (1, N, M) sits at fraction `at`."""
    (x1, y1), (x2, y2) = p, q
    L = ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** .5
    nx, ny = -(y2 - y1) / L, (x2 - x1) / L
    for s in ((-2.5, 2.5) if total else (0,)):
        d.line(x1 + nx * s, y1 + ny * s, x2 + nx * s, y2 + ny * s)
    if label:
        d.text(x1 + (x2 - x1) * at + nx * off, y1 + (y2 - y1) * at + ny * off, label, 'strong')


def cylinder(d, x, y, w, h, kind=''):
    """Database drum with its top-left corner at (x, y)."""
    c = 'dg-cell' + (f'-{kind}' if kind else '')
    r = 9
    d.raw(f'<path class="{c}" d="M{x},{y + r} v{h - 2 * r} a{w / 2},{r} 0 0 0 {w},0 v{-(h - 2 * r)} a{w / 2},{r} 0 0 0 {-w},0 a{w / 2},{r} 0 0 0 {w},0"/>')


def steps(d, x, y, names, ops, w=120, rh=30, gap=8):
    """Two or more transactions as columns with time going down. ops: (column, text[, kind])."""
    for i, n in enumerate(names):
        d.text(x + i * (w + gap) + w / 2, y, n, 'strong')
    n = len(ops)
    d.line(x - 12, y + 14, x - 12, y + 18 + n * rh, '', True)
    for r, o in enumerate(ops):
        c, t, k = (*o, '')[:3]
        d.cell(x + c * (w + gap), y + 16 + r * rh, w, rh - 5, t, k, rx=4, size=13)
