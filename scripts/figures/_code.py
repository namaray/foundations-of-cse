"""Shapes shared by the programming courses: program text, variables, UML classes and arrows."""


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


def uml(d, x, y, w, name, attrs=None, methods=None, kind='a', note=None, size=12.5, rh=21):
    """UML class or object box: a title, then one compartment per list given. A row is text or
    (text, colour). note is the small line above the name, such as «interface».
    Returns the y of the bottom edge."""
    head = 44 if note else 30
    parts = [p for p in (attrs, methods) if p is not None]
    h = head + sum(len(p) * rh + 10 for p in parts)
    d.rect(x, y, w, h, '', rx=4)
    d.rect(x, y, w, head, kind, rx=4)
    if note:
        d.text(x + w / 2, y + 13, note, kind or 'muted', size=11.5)
    d.text(x + w / 2, y + head - 15, name, kind or 'strong', size=14)
    top = y + head
    for n, p in enumerate(parts):
        if n:
            d.raw(f'<line class="dg-line" x1="{x}" y1="{top}" x2="{x + w}" y2="{top}"/>')
        for i, r in enumerate(p):
            s, c = r if isinstance(r, tuple) else (r, '')
            code(d, x + 10, top + 5 + rh * (i + .5), s, c, size=size)
        top += len(p) * rh + 10
    return y + h


def isa(d, cx, cy, px, py, dash=False, mid=None):
    """UML inheritance arrow from the top of a child (cx, cy) up to the bottom of its parent (px, py)."""
    m = mid or (cy + py + 13) / 2
    d.path(f'M{cx},{cy} V{m} H{px}', dash=dash)
    d.path(f'M{px},{py + 13} V{m}', dash=dash)   # its own path, so siblings share one clean dashed trunk
    d.raw(f'<path class="dg-cell" d="M{px},{py} l-8,13 h16 Z"/>')


def diamond(d, x, y, full, left=True):
    """UML diamond, 24 wide, touching a box edge at (x, y); left says which side of the edge it is on."""
    s = -1 if left else 1
    d.raw(f'<path class="{"dg-head" if full else "dg-cell"}" d="M{x},{y} l{12 * s},-7 l{12 * s},7 l{-12 * s},7 Z"/>')
