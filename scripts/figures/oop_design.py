"""Figures for Object-Oriented Programming, lessons 7 to 10: exceptions, generics, design, C++ vs Java."""
from _code import box, code, diamond, isa, uml
from _place import Course
from dg import D

C = Course('object-oriented-programming')


def mono(d, x, y, w, h, s, kind='', size=13):
    """A box with program text centred in it."""
    d.cell(x, y, w, h, '', kind)
    code(d, x + w / 2, y + h / 2, s, {'dim': 'muted'}.get(kind, kind), 'middle', size)


def ascii_tree(lesson):
    """The lesson's old text drawing, which a figure replaces (None once it is gone)."""
    t = (C.dir / f'{lesson}.md').read_text()
    return '```text\n' + t.split('```text\n')[1].split('```')[0] + '```' if '```text\n' in t else None


# ---------------------------------------------------------------- exceptions
d = D(620, 260, 'oop-try', 'divide(10, 2) runs the whole try block; divide(10, 0) jumps to catch. finally runs both times.')
for x, t, rows in ((20, 'divide(10, 2)', (('call divide', 'a'), ('print 5', 'a'), ('print "not reached"', 'a'), ('catch: skipped', 'dim'), ('finally: "Always runs"', 'c'))),
                   (350, 'divide(10, 0)', (('call divide: throws', 'b'), ('print: skipped', 'dim'), ('print: skipped', 'dim'), ('catch: "Error: ..."', 'b'), ('finally: "Always runs"', 'c')))):
    d.text(x + 110, 14, t, 'strong')
    for i, (s, k) in enumerate(rows): d.cell(x, 34 + i * 45, 220, 34, s, k, size=14)
    for i in range(5 - 1):
        if (x == 20 and i < 2) or (x == 350 and i == 3): d.line(x + 110, 68 + i * 45, x + 110, 77 + i * 45, 'a' if x == 20 else 'b', True)
d.path('M20,141 H6 V231 H18', 'a', True); d.path('M570,51 H595 V186 H572', 'b', True)
d.text(295, 96, 'try', 'muted', size=13); d.text(295, 186, 'catch', 'muted', size=13); d.text(295, 231, 'finally', 'muted', size=13)
C.put('exception-handling', d, 'The same code run twice. Both paths end in finally, which is why clean-up belongs there.',
      before='**Compare two calls.**')

d = D(600, 190, 'oop-catchorder', 'An ArithmeticException stops at the first catch that fits.')
for x, t, rows, s, k in ((10, 'specific first', (('ArithmeticException', 'c', 'fits: runs'), ('RuntimeException', 'dim', ''), ('Exception', 'dim', '')), 'each error gets its own treatment', 'c'),
                         (320, 'general first', (('Exception', 'b', 'fits: runs'), ('RuntimeException', 'dim', ''), ('ArithmeticException', 'dim', '')), 'the others can never run', 'b')):
    d.text(x + 130, 14, t, 'strong', size=14)
    for i, (n, q, r) in enumerate(rows): d.cell(x, 34 + i * 42, 175, 34, n, q, size=14); d.text(x + 185, 51 + i * 42, r, q, 'start', 13)
    d.text(x + 130, 175, s, k, size=14)
C.put('exception-handling', d, 'An ArithmeticException is also a RuntimeException and an Exception, so all three handlers fit. The first one in the list wins.',
      before='- **Order catch blocks from most specific to most general.**')

d = D(620, 215, 'oop-unwind', 'parse throws, parse and load are abandoned with their locals destroyed, and main catches.')
for i, (f, s, k) in enumerate((('parse()', 'throws here', 'b'), ('load()', 'no catch here', 'dim'), ('main()', 'try ... catch: handled', 'c'))):
    y = 30 + i * 62
    mono(d, 110, y, 150, 44, f, k, 14); d.text(275, y + 22, s, k if k != 'dim' else 'muted', 'start', 14)
    if i < 2: d.cell(460, y, 150, 44, f"~{'cb'[i]}() runs", 'a', size=14)
d.path('M110,52 H75 V176 H108', 'b', True); d.text(62, 104, 'goes', 'b', 'end', 13); d.text(62, 122, 'down', 'b', 'end', 13)
d.text(185, 14, 'call stack', 'muted', size=13); d.text(535, 14, 'locals destroyed', 'muted', size=13); d.text(535, 176, 'main carries on', 'c', size=13)
C.put('exception-handling', d, 'main called load, load called parse. The exception leaves the two upper functions, and each one destroys its local objects (c, then b) on the way out.',
      before='**An everyday picture:** a problem at work.')

d = D(640, 290, 'oop-extree', 'Throwable splits into Error and Exception; RuntimeException and its children are unchecked.')
def nd(x, y, s, k, w): d.cell(x - w / 2, y, w, 34, s, k, size=13)
for a, b, x, y in ((320, 42, 110, 76), (320, 42, 410, 76), (110, 110, 110, 146), (410, 110, 305, 146), (410, 110, 520, 146)): d.line(a, b, x, y)
nd(320, 8, 'Throwable', '', 120); nd(110, 76, 'Error', 'b', 120); nd(410, 76, 'Exception', 'a', 120)
nd(305, 146, 'IOException, SQLException', 'a', 190); nd(520, 146, 'RuntimeException', 'b', 150)
d.cell(35, 146, 150, 52, '', 'b'); d.text(110, 163, 'OutOfMemoryError', 'b', size=13); d.text(110, 182, 'StackOverflowError', 'b', size=13)
d.line(520, 180, 520, 200); d.cell(390, 200, 245, 84, '', 'b')
for i, s in enumerate(('NullPointerException', 'ArithmeticException', 'ArrayIndexOutOfBoundsException', 'IllegalArgumentException')): d.text(512, 213 + i * 19.5, s, 'b', size=12.5)
C.put('exception-handling', d, 'Everything that can be thrown in Java. To decide whether a class is checked, walk up: if you pass RuntimeException or Error, it is unchecked.',
      [('a', 'checked'), ('b', 'unchecked')], instead=ascii_tree('exception-handling'))

d = D(620, 160, 'oop-custom', 'withdraw(900) with a balance of 500 throws an exception object carrying the shortfall 400.')
mono(d, 5, 40, 140, 40, 'withdraw(900)', 'a'); d.text(75, 98, 'balance is 500', 'muted', size=13)
uml(d, 220, 15, 200, 'exception object', [('"Short by 400.0"', ''), ('shortfall = 400.0', 'b')], kind='b')
d.line(145, 60, 218, 60, 'b', True); d.text(181, 46, 'throw', 'b', size=13); d.line(420, 60, 483, 60, 'b', True); d.cell(485, 40, 130, 40, 'catch', 'c')
d.text(320, 120, 'built like any other object', 'muted', size=13); d.text(550, 98, 'reads both values', 'muted', size=13); d.text(310, 148, 'the balance is still 500', 'c', size=14)
C.put('exception-handling', d, 'An exception is an ordinary object that travels. Whatever you store in it arrives at the catch block.',
      before='**Trace:** with a balance of 500, `withdraw(900)`')

d = D(600, 150, 'oop-twr', 'The file is closed both when reading works and when it fails.')
for y, t, rows in ((10, 'all well', (('open', 'a'), ('read', 'a'), ('close', 'c'), ('go on', ''))), (80, 'error', (('open', 'a'), ('read fails', 'b'), ('close', 'c'), ('catch', 'b')))):
    d.text(70, y + 20, t, 'strong', 'end', 14)
    for i, (s, k) in enumerate(rows):
        d.cell(90 + i * 130, y, 95, 40, s, k, size=14)
        if i < 3: d.line(185 + i * 130, y + 20, 218 + i * 130, y + 20, 'b' if t == 'error' and i == 1 else '', True)
d.text(397, 138, 'closed on both paths', 'c', size=13)
C.put('exception-handling', d, 'try-with-resources and RAII give the same guarantee: there is no path that leaves the block without closing the file.',
      before='**Order of events:** with two resources')

# ---------------------------------------------------------------- templates and generics
d = D(600, 175, 'oop-generic-idea', 'Three almost identical functions become one template.')
d.text(110, 14, 'without', 'strong', size=14); d.text(465, 14, 'with a template', 'strong', size=14)
for i, t in enumerate(('int', 'double', 'string')): mono(d, 10, 32 + i * 46, 200, 36, f'max({t}, {t})', 'b'); d.line(210, 50 + i * 46, 358, 96, '', True)
mono(d, 360, 74, 210, 44, 'maximum(T, T)', 'c', 14); d.text(465, 138, 'one definition to test and fix', 'muted', size=13)
C.put('templates-generics', d, 'The three functions differ only in the type, so the type becomes a parameter, T.',
      before='**An everyday picture:** a cookie cutter.')

d = D(620, 185, 'oop-boxsafe', 'A box of Object fails at run time; Box<String> refuses the wrong value at compile time.')
for y, n, s2, k2, s3, k3, r in ((30, 'box of Object', 'accepts 42', 'dim', '(String) get()', 'b', 'crash while running'), (110, 'Box<String>', 'refuses 42', 'c', 'get()', 'c', 'always a String')):
    mono(d, 5, y, 140, 42, n, 'a'); d.line(145, y + 21, 218, y + 21, '', True); code(d, 181, y + 8, 'set(42)', 'muted', 'middle', 11.5)
    d.cell(220, y, 130, 42, s2, '' if k2 == 'dim' else k2, size=14); d.line(350, y + 21, 413, y + 21, '', True, k3 == 'c'); mono(d, 415, y, 150, 42, s3, k3)
    d.text(490, y + 57, r, k3, size=13)
d.text(285, 167, 'error while compiling', 'c', size=13); d.text(285, 87, 'no complaint yet', 'muted', size=13)
C.put('templates-generics', d, 'The mistake is the same in both rows. Generics only move the moment you find out, from your users\' screen to your own.',
      before='**What generics save you from:**')

d = D(620, 215, 'oop-pecs', '? extends Number covers Number and its subtypes; ? super Integer covers Integer and its supertypes.')
for a, b, x, y in ((310, 48, 310, 84), (310, 122, 220, 160), (310, 122, 400, 160)): d.line(a, b, x, y)
d.cell(250, 10, 120, 38, 'Object', 'b'); d.cell(250, 84, 120, 38, 'Number', 'c'); d.cell(160, 160, 120, 38, 'Integer', 'c'); d.cell(340, 160, 120, 38, 'Double', 'a')
d.path('M150,200 H136 V8 H150', 'b'); code(d, 126, 86, '? super', 'b', 'end'); code(d, 126, 104, 'Integer', 'b', 'end'); d.text(126, 124, 'safe to add', 'muted', 'end', 12.5)
d.path('M470,200 H484 V82 H470', 'a'); code(d, 494, 122, '? extends', 'a'); code(d, 494, 140, 'Number', 'a'); d.text(494, 160, 'safe to read', 'muted', 'start', 12.5)
C.put('templates-generics', d, 'extends looks down the tree from Number, super looks up from Integer. Double is allowed only by the first, Object only by the second.',
      [('a', 'extends only'), ('b', 'super only'), ('c', 'both')], before='Memory aid: **PECS**')

d = D(620, 180, 'oop-invariant', 'If a List<Number> variable could refer to a List<Integer>, a Double could be added to it.')
d.text(75, 14, 'two variables', 'muted', size=13); d.text(330, 14, 'one list', 'muted', size=13)
for y, s, k in ((34, 'List<Integer> a', 'a'), (102, 'List<Number> b', 'b')): mono(d, 5, y, 150, 38, s, k); 
d.line(155, 53, 243, 70, 'a', True); d.line(155, 121, 243, 88, 'b', True, True)
for i, (v, k) in enumerate((('1', 'a'), ('2', 'a'), ('2.5', 'b'))): d.cell(245 + i * 58, 60, 56, 38, v, k, rx=3)
code(d, 200, 150, 'b.add(2.5)', 'b', 'middle'); d.text(440, 70, 'a is promised only integers,', '', 'start', 13); d.text(440, 89, 'but now holds 2.5', 'b', 'start', 13)
d.text(440, 150, 'so Java forbids b = a', 'strong', 'start', 14)
C.put('templates-generics', d, 'What would happen if the dashed arrow were allowed. The compiler stops it at the assignment, before any harm is done.',
      before='**Primitives are not allowed** as type arguments')

d = D(600, 125, 'oop-erasure', 'The source says Box<String>; after compiling it is Box with a cast.')
d.text(140, 14, 'what you write', 'strong', size=14); d.text(460, 14, 'what runs', 'strong', size=14)
for i, (a, b) in enumerate((('Box<String> b', 'Box b'), ('String s = b.get()', 'String s = (String) b.get()'))): mono(d, 10, 32 + i * 46, 250, 36, a, 'a'); d.line(260, 50 + i * 46, 328, 50 + i * 46, '', True); mono(d, 330, 32 + i * 46, 260, 36, b, 'c')
C.put('templates-generics', d, 'The compiler checks the types, then removes them and writes the casts for you. At run time nobody remembers that it was a box of strings.',
      before='You can see erasure for yourself:')

d = D(620, 190, 'oop-instantiate', 'C++ creates one copy of the code per type; Java keeps one copy for all types.')
for x0, t, src, outs, s in ((5, 'C++ templates', 'Stack<T>', ('Stack<int>', 'Stack<string>'), 'one compiled copy per type'), (330, 'Java generics', 'Box<T>', ('Box',), 'one compiled copy for all')):
    d.text(x0 + 142, 14, t, 'strong'); mono(d, x0 + 72, 32, 140, 38, src, 'a')
    for i, o in enumerate(outs):
        x = x0 + (i * 150 if len(outs) > 1 else 72); mono(d, x, 112, 135 if len(outs) > 1 else 140, 38, o, 'c'); d.line(x0 + 142, 70, x + (68 if len(outs) > 1 else 70), 110, '', True)
    d.text(x0 + 142, 174, s, 'muted', size=13)
C.put('templates-generics', d, 'Most rows of the table below follow from this picture: speed, primitive types and run-time type information.',
      before='| | C++ templates | Java generics |')

d = D(640, 255, 'oop-containers', 'Which container to choose for five common needs.')
for x, s in ((130, 'what you need'), (385, 'C++ / Java'), (580, 'main cost')): d.text(x, 12, s, 'muted', size=13)
for i, (a, b, c) in enumerate((('the element at position i', 'vector / ArrayList', 'O(1)'), ('find by key, any order', 'unordered_map / HashMap', 'O(1) average'), ('find by key, in sorted order', 'map / TreeMap', 'O(log n)'),
                               ('always the first in priority', 'priority_queue / PriorityQueue', 'O(log n)'), ('add and remove at both ends', 'deque / ArrayDeque', 'O(1)'))):
    y = 28 + i * 45
    d.cell(5, y, 220, 36, a, 'a', size=13.5); d.line(225, y + 18, 258, y + 18, '', True); d.cell(260, y, 250, 36, b, 'c', size=13.5); d.text(580, y + 18, c, '', size=13.5)
C.put('templates-generics', d, 'Start from what you need to do most often, not from the container you know best.',
      before='**Not sure which to pick?**')

d = D(620, 120, 'oop-stl', 'Algorithms reach containers through iterators.')
for x, t, s, k in ((5, 'algorithms', 'sort, find', 'a'), (225, 'iterators', 'begin(), end()', 'b'), (445, 'containers', 'vector, list, map', 'c')): d.cell(x, 30, 170, 62, '', k); d.text(x + 85, 50, t, k); d.text(x + 85, 73, s, k, size=13)
d.line(175, 61, 223, 61, '', True); d.line(395, 61, 443, 61, '', True); d.text(310, 12, 'the common language', 'muted', size=13)
C.put('templates-generics', d, 'One find works with a vector, a list or a set, because it only ever talks to iterators. (sort is pickier: it needs iterators that can jump, as vector\'s do.)',
      before='## Summary')

# ---------------------------------------------------------------- design principles
d = D(640, 235, 'oop-cohesion', 'Tangled classes with many links against focused classes with one link.')
for x0, t, s, k in ((5, 'low cohesion, high coupling', 'touch one, and everything moves', 'b'), (330, 'high cohesion, low coupling', 'each class can change alone', 'c')):
    d.text(x0 + 150, 14, t, 'strong', size=14); d.panel(x0 + 5, 40, 110, 150); d.panel(x0 + 185, 40, 110, 150); d.text(x0 + 150, 218, s, k, size=14)
    L = (('tax', 'print', 'email'), ('tax', 'email', 'print')) if k == 'b' else (('tax rate', 'tax sum', 'tax year'), ('font', 'page', 'print'))
    for c in range(2):
        for i in range(3): d.cell(x0 + 15 + c * 180, 52 + i * 45, 90, 34, L[c][i], k if k == 'b' else 'ac'[c], size=13)
    if k == 'b':
        for i, j in ((0, 0), (0, 2), (1, 2), (1, 1), (2, 1), (2, 0)): d.line(x0 + 105, 69 + i * 45, x0 + 195, 69 + j * 45, 'b')
    else: d.line(x0 + 105, 114, x0 + 193, 114, '', True)
C.put('design-principles', d, 'Each large box is a class. On the left, jobs are mixed and everything is tied to everything. On the right, each class has one subject and there is one link.',
      before='**Two quick tests:**')

d = D(620, 190, 'oop-srp', 'Report with three jobs is split into three classes with one job each.')
uml(d, 10, 40, 170, 'Report', None, ['calculate()', 'toHtml()', 'save()'], kind='b')
for i, (n, m, w) in enumerate((('ReportCalculator', 'calculate()', 'accountant'), ('ReportFormatter', 'toHtml()', 'designer'), ('ReportRepository', 'save()', 'administrator'))):
    y = 22 + i * 56
    d.cell(270, y, 160, 42, n, 'c', size=14); code(d, 445, y + 21, m); d.text(615, y + 21, w, 'muted', 'end', 13); d.line(180, 91, 268, y + 21, '', True)
d.text(615, 8, 'who asks for changes', 'muted', 'end', 12.5)
C.put('design-principles', d, 'After the split, a new page design touches only ReportFormatter. The calculations cannot break by accident.',
      before='**"Reason to change" means a person')

d = D(600, 195, 'oop-ocp', 'With an if chain a new shape changes area(); with an interface it only adds a class.')
d.text(125, 14, 'if chain', 'strong', size=14); d.text(430, 14, 'interface', 'strong', size=14)
uml(d, 10, 34, 230, 'area(Object s)', ['if Circle ...', 'if Square ...', ('if Triangle ...   edited', 'b')], kind='')
mono(d, 360, 34, 140, 38, 'Shape', 'a')
for x, n, k in ((278, 'Circle', ''), (382, 'Square', ''), (486, 'Triangle', 'c')): d.cell(x, 125, 96, 38, n, k, size=14); isa(d, x + 48, 125, 430, 72, True, 103)
d.text(125, 180, 'working code is opened again', 'b', size=13); d.text(534, 180, 'new file only', 'c', size=13)
C.put('design-principles', d, 'Adding a Triangle in both designs. Code that nobody edits cannot be broken by the edit.',
      before='Polymorphism is the usual way to achieve it.')

d = D(560, 205, 'oop-lsp', 'After setWidth(5) and setHeight(4) a rectangle has area 20, a square has 16.')
for x, c, r, t, s, k in ((60, 5, 4, 'Rectangle', '5 × 4 = 20, as expected', 'c'), (350, 4, 4, 'Square', '4 × 4 = 16, a surprise', 'b')):
    d.text(x + 70, 14, t, 'strong')
    for i in range(r):
        for j in range(c): d.cell(x + (0 if c == 5 else 14) + j * 28, 62 + i * 28, 28, 28, '', k, rx=0)
    d.text(x + 70, 192, s, k, size=14)
code(d, 280, 38, 'setWidth(5); setHeight(4);', 'muted', 'middle')
C.put('design-principles', d, 'The same two calls. In the square, setting the height to 4 silently changed the width as well, so code written for rectangles gets a wrong answer.',
      before='### I: Interface segregation principle')

d = D(620, 215, 'oop-isp', 'A fat Worker interface forces Robot to have eat(); two small interfaces do not.')
d.text(130, 14, 'one big interface', 'strong', size=14); d.text(455, 14, 'two small ones', 'strong', size=14)
uml(d, 60, 30, 140, 'Worker', None, ['work()', 'eat()'], kind='b'); mono(d, 315, 34, 130, 50, 'Workable', 'a'); mono(d, 475, 34, 130, 50, 'Eatable', 'a')
for x, n in ((10, 'Human'), (140, 'Robot')): d.cell(x, 150, 110, 38, n, '', size=14); isa(d, x + 55, 150, 130, 112, True, 137)
d.text(195, 204, 'eat() makes no sense', 'b', size=13)
d.cell(315, 150, 110, 38, 'Robot', 'c', size=14); d.cell(485, 150, 110, 38, 'Human', 'c', size=14)
isa(d, 365, 150, 365, 84, True); isa(d, 515, 150, 410, 84, True, 125); isa(d, 560, 150, 560, 84, True)
C.put('design-principles', d, 'On the right the robot promises only what it can do, and the human signs both contracts.',
      before='### D: Dependency inversion principle')

d = D(640, 210, 'oop-dip', 'OrderService depends directly on MySqlDatabase, or both depend on the Database interface.')
d.text(110, 14, 'before', 'strong', size=14); d.text(340, 14, 'after', 'strong', size=14)
d.cell(35, 34, 150, 42, 'OrderService', 'a', size=14); d.cell(35, 156, 150, 42, 'MySqlDatabase', 'b', size=14); d.line(110, 76, 110, 154, 'b', True); d.text(120, 115, 'welded to it', 'b', 'start', 13)
d.cell(270, 34, 140, 42, 'OrderService', 'a', size=14); uml(d, 480, 26, 150, 'Database', None, None, kind='', note='«interface»'); d.line(410, 50, 478, 50, 'a', True); d.text(444, 36, 'uses', 'a', size=13)
for x, n, k in ((330, 'MySqlDatabase', 'c'), (500, 'FakeDatabase', 'c')): d.cell(x, 156, 135, 42, n, k, size=14); isa(d, x + 67, 156, 555, 70, True, 125)
d.text(315, 116, 'the arrow now', 'c', size=13); d.text(315, 134, 'points up', 'c', size=13)
C.put('design-principles', d, 'After the change both sides depend on the interface. The fake database is used in tests, so no real server is needed.',
      before='**What is being inverted?**')

d = D(560, 165, 'oop-singleton', 'Every call to getInstance returns the same Config object.')
for i, n in enumerate(('logger', 'server', 'screen')): d.cell(10, 8 + i * 52, 100, 38, n, '', size=14); d.line(110, 27 + i * 52, 198, 79, 'a', True)
mono(d, 200, 58, 150, 42, 'getInstance()', 'a'); d.line(350, 79, 408, 79, 'a', True); d.cell(410, 52, 140, 54, 'the one Config', 'c', size=14)
mono(d, 200, 8, 150, 32, 'new Config()', 'dim', 12.5); d.text(360, 24, 'constructor is private', 'b', 'start', 13)
C.put('design-principles', d, 'The only way in is getInstance(), and it always hands out the same object.',
      before='**Check:** `Config.getInstance()')

d = D(620, 170, 'oop-factory', 'The program asks the factory for "sms" and receives some Notification.')
d.cell(5, 60, 110, 44, 'program', '', size=14); d.cell(235, 60, 130, 44, 'factory', 'a', size=14); d.line(115, 74, 233, 74, 'a', True); code(d, 174, 60, 'create("sms")', 'a', 'middle', 12)
d.line(235, 94, 117, 94, 'b', True, True); d.text(174, 110, 'a Notification', 'b', size=13)
for y, n, k in ((20, 'EmailNotification', 'dim'), (100, 'SmsNotification', 'c')): d.cell(455, y, 160, 44, n, k, size=14); d.line(365, 82, 453, y + 22, '' if k == 'dim' else 'a', True, k == 'dim')
d.text(300, 154, 'only the factory knows these names', 'muted', size=13)
C.put('design-principles', d, 'The program orders by description and receives something it can call send() on.',
      before='**What it gives you:** the rest of the program')

d = D(600, 190, 'oop-observer', 'The weather station calls update(30) on each subscribed observer.')
d.cell(10, 62, 170, 60, '', 'a'); d.text(95, 82, 'WeatherStation', 'a', size=14); d.text(95, 104, '28 → 30', 'a', size=14)
for i, n in enumerate(('phone app', 'wall display', 'heating')):
    y = 10 + i * 62
    d.cell(430, y, 160, 44, n, 'dim' if i == 2 else 'c', size=14)
    if i < 2: d.line(180, 92, 428, y + 22, 'a', True)
code(d, 300, 40, 'update(30)', 'a', 'middle'); d.text(420, 156, 'not subscribed, not told', 'muted', 'end', 13)
C.put('design-principles', d, 'One change, one message to everyone on the list. New observers join the list without any change to the station.',
      before='**Trace:** a phone app and a wall display')

d = D(600, 190, 'oop-strategy', 'Checkout holds a PaymentStrategy that can be a CardPayment or a BkashPayment.')
d.cell(10, 30, 120, 48, 'Checkout', 'a', size=14); uml(d, 290, 22, 190, 'PaymentStrategy', None, None, kind='', note='«interface»')
d.line(154, 54, 290, 54); diamond(d, 130, 54, False, left=False)
for x, n in ((230, 'CardPayment'), (400, 'BkashPayment')): d.cell(x, 140, 145, 42, n, 'c', size=14); isa(d, x + 72, 140, 385, 66, True, 113)
d.text(70, 110, 'complete(500) calls', 'muted', size=13); d.text(70, 128, 'strategy.pay(500)', 'muted', size=13)
C.put('design-principles', d, 'Checkout has one slot, and setStrategy changes what is in it. There is no if anywhere in Checkout.',
      before='**Factory or Strategy?**')

d = D(640, 215, 'oop-wrap', 'An adapter changes the interface; a decorator keeps it and adds behaviour.')
d.text(150, 14, 'Adapter', 'strong'); d.text(480, 14, 'Decorator', 'strong')
d.cell(5, 80, 70, 44, 'caller', '', size=14); d.line(75, 102, 113, 102, 'a', True); d.panel(115, 50, 180, 106, 'a'); d.text(205, 68, 'print(text)', 'a', size=14); d.cell(135, 92, 140, 46, 'oldPrint(bytes)', 'b', size=14)
d.cell(335, 80, 70, 44, 'caller', '', size=14); d.line(405, 102, 443, 102, 'a', True); d.panel(445, 50, 190, 106, 'a'); d.text(540, 68, 'read() + buffering', 'a', size=14); d.cell(465, 92, 150, 46, 'read()', 'a', size=14)
d.text(150, 190, 'outside and inside differ', 'b', size=14); d.text(480, 190, 'outside and inside match', 'a', size=14)
C.put('design-principles', d, 'Both wrap one object in another. Look at the two names: an adapter translates, a decorator adds something and passes the call on.',
      before='**Telling them apart:** an adapter')

# ---------------------------------------------------------------- C++ vs Java
d = D(640, 235, 'oop-compile', 'C++ is compiled separately for each platform; Java is compiled once and run by each JVM.')
for y0, n, src in ((10, 'C++', 'main.cpp'), (130, 'Java', 'Main.java')):
    d.text(5, y0 + 46, n, 'strong', 'start'); d.cell(60, y0 + 24, 100, 44, src, '', size=14)
for i, o in enumerate(('Windows', 'Linux')):
    y = 10 + i * 50
    d.cell(240, y, 160, 42, f'machine code', 'b', size=14); d.line(160, 56, 238, y + 21, '', True); d.cell(530, y, 100, 42, o, 'c', size=14); d.line(400, y + 21, 528, y + 21, '', True)
    y += 120
    d.cell(435, y, 60, 42, 'JVM', 'a', size=14); d.cell(530, y, 100, 42, o, 'c', size=14); d.line(360, 176, 433, y + 21, 'a', True); d.line(495, y + 21, 528, y + 21, '', True)
d.cell(240, 154, 120, 44, 'bytecode', 'a', size=14); d.line(160, 176, 238, 176, '', True)
d.text(320, 114, 'compile once per system', 'b', size=13); d.text(300, 222, 'compile once', 'a', size=13)
C.put('cpp-vs-java', d, 'In C++ the difference between systems is handled when you compile. In Java it is handled by the JVM installed on each system.',
      before='**Why does Java stop half-way, at bytecode?**')

d = D(600, 130, 'oop-shared', 'A shared_ptr count goes 1, 2, 1, 0 and the object is deleted at 0.')
for i, (s, n, k) in enumerate((('p created', 1, 'a'), ('q = p', 2, 'a'), ('q ends', 1, 'a'), ('p ends', 0, 'b'))):
    x = 10 + i * 150
    d.text(x + 60, 14, s, 'strong', size=14); d.cell(x, 32, 120, 44, f'count = {n}', k, size=14)
    if i < 3: d.line(x + 120, 54, x + 148, 54, '', True)
d.text(520, 100, 'object deleted', 'b', size=13); d.text(220, 100, 'the object stays alive', 'muted', size=13)
C.put('cpp-vs-java', d, 'The life of one object with two shared_ptr owners, p and q. Nobody writes delete.',
      before='**Java:** objects are created with `new` and never explicitly freed.')

d = D(620, 195, 'oop-gc', 'A and B are reachable from a variable; C and D point at each other but nothing reaches them.')
d.text(65, 20, 'variables', 'muted', size=13); d.text(375, 20, 'heap', 'muted', size=13)
d.cell(15, 42, 100, 40, 'list', '', size=14); d.cell(15, 126, 100, 40, 'old = null', 'dim', size=14)
for x, y, n, k in ((270, 62, 'A', 'c'), (400, 62, 'B', 'c'), (270, 146, 'C', 'b'), (400, 146, 'D', 'b')): d.circle(x, y, 22, n, k)
d.line(115, 62, 246, 62, 'a', True); d.edge((270, 62), (400, 62), 22, 22, 'a', True); d.edge((270, 146), (400, 146), 22, 22, 'b', True, bend=-16); d.edge((400, 146), (270, 146), 22, 22, 'b', True, bend=-16)
d.text(440, 62, 'reachable: kept', 'c', 'start', 14); d.text(440, 146, 'unreachable: collected', 'b', 'start', 14)
C.put('cpp-vs-java', d, 'The collector starts at the variables and follows every arrow. What it never reaches is rubbish, even if the objects still point at each other.',
      before='**A classic question: two objects that point only at each other.**')

d = D(640, 170, 'oop-refs', 'A C++ pointer holds an address, a C++ reference is a second name, a Java reference points to an object.')
for x, t, s in ((105, 'C++ pointer', 'can move, can be null'), (330, 'C++ reference', 'never moves, never null'), (540, 'Java reference', 'can move, can be null')): d.text(x, 14, t, 'strong', size=14); d.text(x, 152, s, 'muted', size=13)
box(d, 20, 66, '', 'p', kind='a', w=50); d.dot(45, 85, 'a'); d.line(45, 85, 138, 85, 'a', True); box(d, 140, 66, 1, 'x', kind='c', w=56)
d.cell(298, 66, 64, 38, 1, 'c', rx=3); code(d, 330, 53, 'x and r', 'strong', 'middle'); d.text(330, 122, 'one box, two names', 'c', size=13)
box(d, 455, 66, '', 's', kind='a', w=50); d.dot(480, 85, 'a'); d.line(480, 85, 553, 85, 'a', True); d.cell(555, 64, 76, 42, 'object', 'c', size=14)
C.put('cpp-vs-java', d, 'A C++ reference and a Java reference share a name, but the Java one behaves much more like a C++ pointer.',
      before='**Trace:** with `int x = 1, y = 7; int &r = x;`')

d = D(640, 205, 'oop-passing', 'append changes the shared object; reassigning sb only moves the local copy of the reference.')
for x0, t in ((5, 'after sb.append(" world")'), (330, 'after sb = new StringBuilder("new")')):
    code(d, x0 + 150, 14, t, 'strong', 'middle', 12.5)
    for y, n, w, k in ((45, 's', 'caller', 'a'), (125, 'sb', 'method', 'b')):
        code(d, x0 + 40, y + 11, n, 'strong', 'end'); d.text(x0 + 40, y + 29, w, 'muted', 'end', 11.5); d.cell(x0 + 50, y, 46, 38, '', k, rx=3); d.dot(x0 + 73, y + 19, k)
    d.cell(x0 + 170, 45, 130, 38, 'hello world', 'c', size=14); d.line(x0 + 73, 64, x0 + 168, 64, 'a', True)
d.line(78, 144, 200, 85, 'b', True); d.cell(500, 125, 130, 38, 'new', '', size=14); d.line(403, 144, 498, 144, 'b', True)
d.text(155, 190, 'the caller sees the change', 'c', size=14); d.text(480, 190, 'the caller sees nothing', 'muted', size=14)
C.put('cpp-vs-java', d, 'Two arrows to one object, then the method turns its own arrow away. The caller\'s arrow never moves.',
      before='**An everyday picture:** the reference is a house key.')
print(C.count, 'figures')
