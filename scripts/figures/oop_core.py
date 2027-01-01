"""Figures for Object-Oriented Programming, lessons 1 to 6: classes, objects and the four pillars."""
from _code import box, code, diamond, isa, uml
from _db import rel
from _place import Course
from dg import D

C = Course('object-oriented-programming')


def ptr(d, x, y, kind='a', w=44, h=36):
    """A pointer variable: a small box with a dot; returns the centre of the dot."""
    d.cell(x, y, w, h, '', kind, rx=3)
    d.dot(x + w / 2, y + h / 2, kind if kind in 'ab' else '')
    return x + w / 2, y + h / 2


# ---------------------------------------------------------------- OOP concepts
d = D(640, 235, 'oop-proc', 'Procedural functions all touch shared data; objects keep data and methods together.')
d.text(140, 14, 'procedural', 'strong'); d.text(490, 14, 'object-oriented', 'strong')
for i, f in enumerate(('deposit()', 'withdraw()', 'report()')):
    d.cell(10, 40 + i * 58, 110, 36, f, 'a', size=14)
    for j in range(2): d.line(120, 58 + i * 58, 188, 87 + j * 58, '', True)
for j, v in enumerate(('balances', 'owners')): d.cell(190, 69 + j * 58, 90, 36, v, 'b', size=14)
for i, n in enumerate(('account a', 'account b')):
    x = 350 + i * 150
    d.panel(x, 34, 130, 165); d.text(x + 65, 50, n, 'strong', size=14)
    d.cell(x + 15, 66, 100, 32, 'balance', 'b', size=14)
    for j, f in enumerate(('deposit()', 'withdraw()')): d.cell(x + 15, 110 + j * 40, 100, 32, f, 'a', size=14)
d.text(145, 222, 'any function can change any data', 'b', size=13); d.text(490, 222, 'data changes only through its own methods', 'c', size=13)
C.put('oop-concepts', d, 'On the left, a wrong balance could be the fault of any function. On the right, only the methods in the same box could have caused it.',
      before='## 2. Classes and objects')

d = D(600, 200, 'oop-class', 'One class BankAccount and two objects made from it with different values.')
uml(d, 10, 30, 200, 'BankAccount', ['owner', 'balance'], ['deposit()', 'getBalance()'])
uml(d, 380, 12, 210, 'a : BankAccount', ['owner = "Rina"', 'balance = 500'], kind='c')
uml(d, 380, 112, 210, 'b : BankAccount', ['owner = "Tanvir"', 'balance = 0'], kind='c')
d.line(210, 80, 378, 53, '', True, True); d.line(210, 115, 378, 153, '', True, True)
d.text(295, 46, 'new', 'muted', size=13); d.text(295, 152, 'new', 'muted', size=13); d.text(110, 184, 'the class: no values', 'muted', size=13)
C.put('oop-concepts', d, 'The class lists what every account has. Each object fills in its own values, while the methods are shared.',
      before='Every object has **state**')

d = D(600, 150, 'oop-message', 'main sends the messages deposit and getBalance to the object a and gets 500 back.')
d.cell(10, 15, 90, 120, 'main', '', size=14)
uml(d, 390, 15, 200, 'a : BankAccount', [('balance = 0 → 500', 'b')], ['deposit()', 'getBalance()'], kind='c')
d.line(100, 48, 388, 48, 'a', True); d.line(100, 86, 388, 86, 'a', True); d.line(390, 122, 102, 122, '', True, True)
code(d, 244, 35, 'a.deposit(500)', 'a', 'middle'); code(d, 244, 73, 'a.getBalance()', 'a', 'middle'); d.text(244, 109, 'answers 500', 'muted', size=13)
C.put('oop-concepts', d, 'main never touches balance. It sends a message and the object does the work on its own data.',
      before='## 3. The four pillars')

d = D(640, 330, 'oop-pillars', 'Encapsulation, abstraction, inheritance and polymorphism, each as a small picture.')
for i, (t, s) in enumerate((('Encapsulation', 'the data is reached only through methods'), ('Abstraction', 'you see what it does, not how'),
                            ('Inheritance', 'a savings account is an account, plus more'), ('Polymorphism', 'same call, different behaviour'))):
    x, y = 5 + i % 2 * 320, 5 + i // 2 * 165
    d.panel(x, y, 310, 155); d.text(x + 155, y + 18, t, 'strong'); d.text(x + 155, y + 140, s, 'muted', size=12.5)
d.cell(25, 62, 80, 34, 'caller', '', size=14); d.line(105, 79, 133, 79, 'a', True); d.cell(135, 62, 85, 34, 'deposit()', 'a', size=14); d.line(220, 79, 243, 79, 'a', True); d.cell(245, 58, 62, 42, 'balance', 'b', size=13)
d.cell(345, 62, 110, 34, '', 'a'); code(d, 400, 79, 'list.sort()', 'a', 'middle'); d.line(455, 79, 488, 79, 'a', True); d.cell(490, 52, 128, 54, 'some algorithm', 'dim', size=14)
d.cell(95, 200, 130, 30, 'BankAccount', 'a', size=14); d.cell(75, 260, 170, 30, 'SavingsAccount', 'c', size=14); isa(d, 160, 260, 160, 230)
d.cell(345, 228, 110, 34, '', 'a'); code(d, 400, 245, 'shape.area()', 'a', 'middle', 12.5)
d.line(455, 245, 493, 221, 'a', True); d.line(455, 245, 493, 269, 'a', True)
d.cell(495, 204, 122, 32, 'circle: πr²', 'c', size=14); d.cell(495, 254, 122, 32, 'square: s²', 'c', size=14)
C.put('oop-concepts', d, 'The four pillars side by side. In a viva, draw the picture first and the definition follows from it.',
      before='**One example for all four:**')

t = (C.dir / 'oop-concepts.md').read_text()
d = D(600, 176, 'oop-uml', 'UML box for BankAccount with private attributes owner and balance and public methods deposit and getBalance.')
uml(d, 185, 15, 230, 'BankAccount', ['- owner : String', '- balance : double'], ['+ deposit(amt : double)', '+ getBalance() : double'])
for y, s, r in ((30, 'name', None), (71, 'attributes', '− means private'), (123, 'methods', '+ means public')):
    d.text(165, y, s, 'strong', 'end', 14)
    if r: d.text(435, y, r, 'muted', 'start', 13)
C.put('oop-concepts', d, 'The three compartments always come in this order. You may leave out the lower two when they do not matter.',
      instead='```text\n' + t.split('```text\n')[1].split('```')[0] + '```' if '```text\n' in t else None)

d = D(640, 322, 'oop-uml-rel', 'The six UML relationships drawn between pairs of classes.')
for i, (a, b, n, s) in enumerate((('Savings', 'Account', 'Inheritance', 'a savings account is an account'), ('Circle', 'Drawable', 'Realisation', 'a circle keeps the promise "can be drawn"'),
                                  ('Room', 'House', 'Composition', 'no house, no rooms'), ('Professor', 'Department', 'Aggregation', 'professors outlive the department'),
                                  ('Student', 'Teacher', 'Association', 'they know each other'), ('Report', 'Printer', 'Dependency', 'uses it only for a moment'))):
    y = 27 + i * 53
    d.cell(10, y - 18, 100, 36, a, '', size=14); d.cell(230, y - 18, 105, 36, b, 'a', size=14)
    d.line(110, y, 230 - (14 if i < 2 else 24 if i < 4 else 0), y, dash=i in (1, 5))
    if i < 2: d.raw(f'<path class="dg-cell" d="M230,{y} l-14,-8 v16 Z"/>')
    elif i < 4: diamond(d, 230, y, i == 2)
    elif i == 5: d.path(f'M219,{y - 7} L229,{y} L219,{y + 7}')
    d.text(360, y - 9, n, 'strong', 'start', 14); d.text(360, y + 10, s, 'muted', 'start', 12.5)
C.put('oop-concepts', d, 'The symbol sits at the blue end: the parent, the interface or the whole. Dashed lines are kept for interfaces and for short-lived use.',
      before='**Aggregation or composition?**')

# ---------------------------------------------------------------- classes and constructors
d = D(640, 225, 'oop-memory', 'In C++ r is the object on the stack and p points to an object on the heap; in Java r is always a reference to a heap object.')
for x, w, t, s in ((5, 370, 'C++', 'you free the heap object with delete p'), (390, 245, 'Java', 'the garbage collector frees it')):
    d.text(x + w / 2, 14, t, 'strong'); d.panel(x, 30, w, 160); d.text(x + w / 2, 208, s, 'muted', size=13)
d.text(95, 48, 'stack', 'muted', size=13); d.text(290, 48, 'heap', 'muted', size=13); d.line(195, 40, 195, 180, dash=True)
code(d, 25, 86, 'r', 'strong'); d.row(50, 68, ['3', '4'], ['c', 'c'], cw=44, ch=36)
code(d, 25, 148, 'p', 'strong'); ptr(d, 50, 130); d.line(72, 148, 243, 148, 'a', True); d.row(245, 130, ['2', '5'], ['c', 'c'], cw=44, ch=36)
d.text(450, 48, 'stack', 'muted', size=13); d.text(575, 48, 'heap', 'muted', size=13); d.line(505, 40, 505, 180, dash=True)
code(d, 410, 116, 'r', 'strong'); ptr(d, 432, 98); d.line(454, 116, 526, 116, 'a', True); d.row(528, 98, ['3.0', '4.0'], ['c', 'c'], cw=47, ch=36)
C.put('classes-objects', d, 'In C++ the variable r is the object itself, while p only knows where one is. In Java every object variable works like p.',
      before='**What `new` does**, in three steps:')

d = D(560, 190, 'oop-access', 'private is visible only inside the class, protected also in derived classes, public everywhere.')
for j, s in enumerate(('private', 'protected', 'public')): code(d, 235 + j * 130, 18, s, 'strong', 'middle', 14)
for i, s in enumerate(('inside the class', 'in a derived class', 'anywhere else')):
    d.text(155, 54 + i * 50, s, '', 'end', 14)
    for j in range(3): d.cell(175 + j * 130, 35 + i * 50, 120, 40, 'yes' if j >= i else 'no', 'c' if j >= i else 'dim', size=14)
C.put('classes-objects', d, 'Who can use a member in C++. Each step to the right lets in one more group. Java is the same, except that protected also lets in the whole package.',
      before='**Which one to choose:**')

d = D(620, 175, 'oop-ctors', 'Three declarations and the constructor each one runs.')
for j, (x, s) in enumerate(((95, 'you write'), (330, 'constructor that runs'), (545, 'result'))): d.text(x, 14, s, 'muted', size=13)
for i, (s, k, v, c) in enumerate((('Rectangle a;', 'default', ('1', '1'), ''), ('Rectangle b(3, 4);', 'parameterised', ('3', '4'), 'a'), ('Rectangle c = b;', 'copy', ('3', '4'), 'c'))):
    y = 32 + i * 48
    code(d, 15, y + 18, s, 'strong', size=13.5); d.line(185, y + 18, 248, y + 18, '', True); d.cell(250, y, 160, 36, k, c, size=14)
    d.line(410, y + 18, 498, y + 18, '', True); d.row(500, y, v, [c, c], cw=45, ch=36)
C.put('classes-objects', d, 'The arguments decide which constructor runs: none, two numbers, or another Rectangle. This assumes the class has all three from the table.',
      before='- If you write **no** constructor, the compiler supplies a default one.')

d = D(640, 215, 'oop-copy', 'A shallow copy shares one heap block; a deep copy has its own block.')
for x0, t, s, k in ((5, 'shallow copy', 'both destructors free the same block', 'b'), (330, 'deep copy', 'each destructor frees its own block', 'c')):
    d.text(x0 + 152, 14, t, 'strong')
    for i, n in enumerate(('b1', 'b2')):
        y = 45 + i * 80
        code(d, x0 + 10, y + 18, n, 'strong'); ptr(d, x0 + 40, y)
        if k == 'c': d.line(x0 + 62, y + 18, x0 + 158, y + 18, 'a', True); d.row(x0 + 160, y, ['7', '8', '9'], ['c'] * 3, cw=44, ch=36)
        else: d.line(x0 + 62, y + 18, x0 + 158, 95 + i * 16, 'a', True)
    if k == 'b': d.row(x0 + 160, 85, ['7', '8', '9'], ['b'] * 3, cw=44, ch=36)
    d.text(x0 + 152, 198, s, k, size=14)
C.put('classes-objects', d, 'A shallow copy copies the pointer. A deep copy allocates a new block and copies the contents into it, so changing b2 cannot affect b1.',
      before='```cpp\nclass Buffer {')

d = D(600, 165, 'oop-lifetime', 'Object a lives from its constructor to the end of the block; b is built later and destroyed earlier.')
for x, s in ((60, 'build a'), (190, 'build b'), (410, 'destroy b'), (540, 'destroy a')): d.line(x, 20, x, 126, dash=True); d.text(x, 148, s, 'strong', size=13.5)
d.cell(60, 22, 480, 36, 'a is alive', 'c'); d.cell(190, 74, 220, 36, 'b is alive', 'a'); d.line(20, 126, 585, 126, '', True); d.text(475, 148, 'at }', 'muted', size=13)
C.put('classes-objects', d, 'Time runs from left to right, and both objects are destroyed at the closing brace. The life of b lies completely inside the life of a, so b can safely use a.',
      before='**Why the reverse order?**')

d = D(590, 190, 'oop-this', 'Inside the constructor, this points to the new object, and the parameters are separate variables.')
d.panel(5, 28, 260, 112, 'dim'); d.text(135, 14, 'inside the constructor', 'strong', size=14)
box(d, 25, 80, '', 'this', kind='a', w=52, h=36); d.dot(51, 98, 'a'); box(d, 110, 80, 3, 'x', w=56, h=36); box(d, 185, 80, 4, 'y', w=56, h=36)
uml(d, 400, 48, 180, 'the new Point', ['field x = 3', 'field y = 4'], kind='c')
d.path('M51,98 V162 H340 V100 H398', 'a', True); d.text(196, 178, 'this leads to the object, so this.x is its field', 'muted', size=12.5)
C.put('classes-objects', d, 'There are two things called x here. Plain x means the nearest one, the parameter. this.x means the one inside the object.',
      before='**What goes wrong without `this`:**')

d = D(600, 200, 'oop-static', 'One count in the class shared by two Student objects, each with its own name.')
d.cell(200, 14, 200, 42, 'Student.count = 2', 'b')
for x, n in ((70, 'A'), (350, 'B')):
    uml(d, x, 120, 180, f'student {n}', [f'name = "{n}"'], kind='c'); d.line(x + 90, 120, 260 if n == 'A' else 340, 59, 'b', True)
d.text(415, 35, 'one copy, in the class', 'muted', 'start', 13); d.text(300, 104, 'shared', 'b', size=13)
C.put('classes-objects', d, 'Each object has its own name, but both see the same count. It exists even before the first student is created.',
      before='**When should a member be static?**')

# ---------------------------------------------------------------- encapsulation
d = D(640, 195, 'oop-guard', 'Calls go through checks in the public methods; direct access to balance does not compile.')
d.panel(300, 5, 335, 185); d.text(595, 176, 'Account', 'muted', size=13)
for y, s, k in ((22, 'deposit(200)', 'a'), (80, 'withdraw(900)', 'a'), (138, 'balance = -1000', 'b')):
    d.cell(5, y, 165, 36, '', ''); code(d, 87, y + 18, s, '', 'middle'); d.line(170, y + 18, 318 if k == 'a' else 298, y + 18, k, True, k == 'b')
for y, s in ((22, '200 > 0 ?'), (80, '900 ≤ 700 ?')): d.cell(320, y, 110, 36, s, 'a', size=14)
d.line(430, 40, 518, 40, 'a', True); d.text(472, 28, 'yes', 'a', size=13); d.cell(520, 18, 105, 44, '500 → 700', 'c', size=14)
d.text(445, 98, 'no: exception', 'b', 'start', 14); d.text(315, 156, 'private: does not compile', 'b', 'start', 14)
C.put('encapsulation', d, 'Three attempts by outside code, tried from top to bottom. The methods are the only doors, and each door has a guard.',
      before='**Trace**, starting with a balance of 500:')

d = D(620, 190, 'oop-repr', 'The inside changes from a double in taka to a long in paisa, while the public methods stay the same.')
d.cell(5, 70, 120, 48, 'outside code', '', size=14)
for y, s in ((48, 'deposit()'), (104, 'getBalance()')): d.cell(215, y, 140, 36, s, 'c', size=14); d.line(125, 94, 213, y + 18, '', True)
d.text(285, 24, 'stays the same', 'c', size=14); d.text(530, 24, 'free to change', 'strong', size=14)
for y, s, n, k in ((48, 'double taka', 'before: 500.75', 'dim'), (114, 'long paisa', 'after: 50075', 'a')):
    d.cell(450, y, 160, 34, '', k); code(d, 530, y + 17, s, 'a' if k == 'a' else 'muted', 'middle'); d.text(530, y + 48, n, 'muted', size=12.5)
d.line(355, 66, 448, 66, '', True, True); d.line(355, 122, 448, 131, 'a', True)
C.put('encapsulation', d, 'Outside code talks only to the methods, so it never notices that the balance is now stored as a whole number of paisa.',
      before='**An everyday picture:** an ATM.')

d = D(640, 215, 'oop-leak', 'Returning the list itself lets a caller clear it; returning a read-only view does not.')
for x0, t, s, k in ((5, 'return courses;', 'the caller can empty the list', 'b'), (330, 'return a read-only view', 'clear() throws an exception', 'c')):
    (code if k == 'b' else d.text)(*((d, x0 + 150, 14, t, 'strong', 'middle', 14) if k == 'b' else (x0 + 150, 14, t, 'strong', 'middle', 14)))
    for i, n in enumerate(('student', 'caller')): d.text(x0 + 35, 40 + i * 86, n, 'muted', size=13); ptr(d, x0 + 13, 52 + i * 86, 'a' if i == 0 else 'b')
    for i, n in enumerate(('CSE 101', 'CSE 102')): d.cell(x0 + 190, 48 + i * 32, 100, 32, n, k, rx=2, size=14)
    d.line(x0 + 35, 70, x0 + 188, 70, 'a', True)
    if k == 'b': d.path(f'M{x0 + 35},156 H{x0 + 240} V114', 'b', True)
    else: d.line(x0 + 35, 156, x0 + 103, 156, 'b', True); d.cell(x0 + 105, 138, 80, 36, 'view', '', size=14); d.path(f'M{x0 + 185},156 H{x0 + 240} V114', '', True, True); d.text(x0 + 249, 140, 'read', 'muted', 'start', 12.5)
    d.text(x0 + 150, 200, s, k, size=14)
C.put('encapsulation', d, 'On the left the caller holds an arrow to the private list itself. On the right the view stands in between and only allows reading.',
      before='With plain `return courses;`, a caller could write')

d = D(605, 130, 'oop-immutable', 'a.add(b) leaves a and b unchanged and returns a new Money object.')
for x, n, v, k in ((5, 'a : Money', 500, 'a'), (195, 'b : Money', 200, 'a'), (445, 'a new Money', 700, 'c')): uml(d, x, 20, 150, n, [f'amount = {v}'], kind=k)
d.text(175, 50, '+', 'strong', size=22); d.line(345, 50, 443, 50, '', True); code(d, 394, 34, 'a.add(b)', 'muted', 'middle', 12.5)
d.text(175, 106, 'still 500 and still 200', 'muted', size=13); d.text(515, 106, 'the answer is a new object', 'c', size=13)
C.put('encapsulation', d, 'Nothing is ever changed, so two parts of a program can share the same Money object without worrying about each other.',
      before='Immutable objects are simple to reason about')

d = D(600, 165, 'oop-friend', 'The friend printWidth can read the private width of Box; another function cannot.')
d.panel(360, 8, 230, 150); d.text(475, 26, 'Box', 'strong'); d.cell(440, 52, 130, 42, 'width (private)', 'b', size=14); d.text(475, 138, 'friend: printWidth', 'c', size=13)
for y, s, k in ((55, 'printWidth(b)', 'c'), (108, 'otherFunction(b)', 'dim')): d.cell(10, y, 165, 36, '', k); code(d, 92, y + 18, s, 'c' if k == 'c' else 'muted', 'middle')
d.line(175, 73, 438, 73, 'a', True); d.text(267, 60, 'on the list: allowed', 'a', size=13); d.line(175, 126, 358, 126, 'b', True, True); d.text(267, 142, 'compile error', 'b', size=13)
C.put('encapsulation', d, 'The guest list is written inside Box. A function cannot make itself a friend from outside.',
      before='Friendship is **granted** by the class')

# ---------------------------------------------------------------- inheritance
d = D(620, 212, 'oop-dog', 'Dog inherits from Animal, so a Dog object contains an Animal part and a Dog part.')
uml(d, 20, 10, 170, 'Animal', ['name'], ['eat()']); uml(d, 20, 145, 170, 'Dog', None, ['bark()'], kind='c'); isa(d, 105, 145, 105, 102)
d.text(440, 14, 'the object d in memory', 'strong', size=14); d.panel(320, 32, 240, 155, 'c')
d.cell(340, 50, 200, 66, '', 'a'); d.text(440, 68, 'Animal part', 'a', size=14); code(d, 440, 94, 'name = "Rex"', '', 'middle')
d.text(440, 140, 'Dog part', 'c', size=14); d.text(440, 163, 'no new fields here', 'muted', size=13)
C.put('inheritance', d, 'The hollow triangle points from child to parent. d.eat() works because there is a real Animal inside every Dog.',
      before='**What is inside a `Dog` object?**')

d = D(640, 205, 'oop-types', 'Shapes of single, multilevel, hierarchical, multiple and hybrid inheritance.')
def net(x0, pts, es, k):
    for a, b in es: d.edge(pts[a], pts[b], 17, 17, '', True)
    for n, (x, y) in pts.items(): d.circle(x, y, 17, n, k)
P = lambda x, **p: {n: (x + a, 30 + b * 56) for n, (a, b) in p.items()}
for x, t, pts, es, k in ((45, 'single', dict(A=(0, 0), B=(0, 1)), 'BA', 'c'), (150, 'multilevel', dict(A=(0, 0), B=(0, 1), C=(0, 2)), 'BA CB', 'c'), (275, 'hierarchical', dict(A=(0, 0), B=(-32, 1), C=(32, 1)), 'BA CA', 'c'),
                         (415, 'multiple', dict(A=(-32, 0), B=(32, 0), C=(0, 1)), 'CA CB', 'b'), (560, 'hybrid', dict(A=(0, 0), B=(-32, 1), C=(32, 1), D=(0, 2)), 'BA CA DB DC', 'b')):
    net(x, P(x, **pts), es.split(), k); d.text(x, 186, t, 'strong', size=14)
C.put('inheritance', d, 'Arrows point from child to parent. As soon as one class has two arrows leaving it, that is multiple inheritance, which Java does not allow for classes.',
      [('c', 'C++ and Java'), ('b', 'classes in C++ only')], before='## 3. Access modes in C++')

d = D(620, 150, 'oop-order', 'C obj prints A B C when built and ~C ~B ~A when destroyed.')
for i, (s, k) in enumerate((('A', 'a'), ('B', 'a'), ('C', 'a'), ('~C', 'b'), ('~B', 'b'), ('~A', 'b'))):
    x = 20 + i * 92 + (i > 2) * 50
    d.cell(x, 45, 64, 40, s, k)
    if i not in (2, 5): d.line(x + 64, 65, x + 90, 65, k, True)
d.line(268, 65, 344, 65, '', True, True); d.text(306, 50, 'obj is used', 'muted', size=12)
d.text(144, 22, 'building: base first', 'a', size=14); d.text(470, 22, 'destroying: base last', 'b', size=14)
d.text(310, 118, 'the second half is the first half in a mirror', 'muted', size=13)
C.put('inheritance', d, 'Like a house: foundation, walls, roof. To take it down you start with the roof.',
      before='**Why this order?**')

d = D(640, 215, 'oop-lookup', 'cat.sound() is found in Cat; cat.eat() is not, so the search moves up to Animal.')
uml(d, 290, 8, 190, 'Animal', None, ['eat()', 'sound()']); uml(d, 290, 140, 190, 'Cat', None, ['sound()'], kind='c'); isa(d, 385, 140, 385, 90)
for y, s, k in ((112, 'cat.eat()', 'b'), (176, 'cat.sound()', 'c')): d.cell(10, y, 130, 34, '', k); code(d, 75, y + 17, s, k, 'middle')
d.line(140, 193, 288, 185, 'a', True); d.text(212, 176, 'found here', 'a', size=13)
d.path('M140,129 H200 V154 H288', 'b', True); d.path('M480,160 H520 V53 H482', 'b', True); d.text(530, 98, 'not in Cat,', 'b', 'start', 13); d.text(530, 116, 'so go up', 'b', 'start', 13)
C.put('inheritance', d, 'The search starts at the object\'s own class and climbs until it finds the method. Overriding works because the child\'s version is met first.',
      before='**Trace:** `new Cat().both()` prints')

t = (C.dir / 'inheritance.md').read_text()
d = D(640, 265, 'oop-diamond', 'The diamond: without virtual inheritance a D object holds two A parts, with it only one.')
pts = dict(A=(95, 40), B=(50, 112), C=(140, 112), D=(95, 184))
for a, b in ('BA', 'CA', 'DB', 'DC'): d.edge(pts[a], pts[b], 20, 20, '', True)
for n, (x, y) in pts.items(): d.circle(x, y, 20, n, 'b' if n == 'A' else '')
for x, t2, rows, s, k in ((215, 'ordinary inheritance', (('A (from B)', 'b'), ('B', ''), ('A (from C)', 'b'), ('C', ''), ('D', 'a')), 'two A parts: which one?', 'b'),
                          (440, 'virtual inheritance', (('B', ''), ('C', ''), ('D', 'a'), ('A (shared)', 'c')), 'one A part: no question', 'c')):
    d.text(x + 95, 14, t2, 'strong', size=14)
    for i, (n, q) in enumerate(rows): d.cell(x + 15, 34 + i * 36, 160, 34, n, q, rx=3, size=14)
    d.text(x + 95, 238, s, k, size=14)
d.text(95, 238, 'the class diagram', 'muted', size=13)
C.put('inheritance', d, 'Left: the shape that gives the problem its name. Middle and right: what is inside one D object, drawn as a simplified memory layout.',
      instead='```text\n' + t.split('```text\n')[1].split('```')[0] + '```' if '```text\n' in t else None)

d = D(620, 200, 'oop-compose', 'A Car has an Engine interface, which a PetrolEngine or an ElectricEngine can fill.')
d.cell(20, 30, 120, 44, 'Car', 'a'); uml(d, 330, 22, 190, 'Engine', None, ['ignite()'], kind='', note='«interface»')
d.line(164, 52, 330, 52); diamond(d, 140, 52, True, left=False); d.text(245, 38, 'has an', 'muted', size=13)
for x, n in ((240, 'PetrolEngine'), (450, 'ElectricEngine')): d.cell(x, 152, 150, 40, n, 'c', size=14); isa(d, x + 75, 152, 425, 97, True, 130)
C.put('inheritance', d, 'The car only knows that it has something with ignite(). Either engine fits, and Car does not change.',
      before='**Why this is flexible:** if `Engine` is an interface')

# ---------------------------------------------------------------- polymorphism
d = D(640, 205, 'oop-kinds', 'Polymorphism splits into compile-time and run-time kinds.')
d.cell(250, 8, 140, 38, 'Polymorphism', '', size=14)
d.cell(120, 82, 180, 40, 'compile time', 'a'); d.cell(440, 82, 180, 40, 'run time', 'b'); d.line(300, 46, 212, 80, '', True); d.line(340, 46, 528, 80, '', True)
for x, w, s in ((5, 140, 'function overloading'), (155, 145, 'operator overloading'), (310, 90, 'templates')): d.cell(x, 160, w, 36, s, 'a', size=13); d.line(210, 122, x + w / 2, 158, 'a', True)
d.cell(440, 160, 180, 36, 'overriding virtual functions', 'b', size=13); d.line(530, 122, 530, 158, 'b', True)
C.put('polymorphism', d, 'The dividing question is who decides: the compiler, before the program runs, or the object itself, while it runs.',
      before='**An everyday picture:** the "play" button.')

d = D(600, 165, 'oop-overload', 'Each call is matched to the area function with the same number and type of arguments.')
for i, (c, w, f, r) in enumerate((('area(4)', 'one int', 'area(int)', '16'), ('area(2.0)', 'one double', 'area(double)', '12.566'), ('area(3, 5)', 'two ints', 'area(int, int)', '15'))):
    y = 8 + i * 54
    d.cell(5, y, 120, 38, ''); code(d, 65, y + 19, c, '', 'middle'); d.line(125, y + 19, 278, y + 19, 'a', True); d.text(200, y + 8, w, 'a', size=13)
    d.cell(280, y, 160, 38, '', 'a'); code(d, 360, y + 19, f, 'a', 'middle'); d.line(440, y + 19, 498, y + 19, '', True); d.cell(500, y, 90, 38, r, 'c', size=14)
C.put('polymorphism', d, 'The compiler reads only the arguments. All three matches are fixed before the program starts.',
      before='**How the compiler chooses:**')

d = D(560, 150, 'oop-operator', 'a + b calls operator+ on a with b as the argument and returns a new Complex.')
for x, n, v, k, s in ((10, 'a', ('1', '2'), 'a', 'the object (this)'), (200, 'b', ('3', '4'), '', 'the argument (o)'), (430, 'a + b', ('4', '6'), 'c', 'a new object')):
    code(d, x + 55, 18, n, 'strong', 'middle', 14); d.row(x, 36, v, [k, k], cw=55, ch=38); d.text(x + 27, 90, 're', 'muted', size=12.5); d.text(x + 82, 90, 'im', 'muted', size=12.5); d.text(x + 55, 118, s, k or 'muted', size=13)
d.text(160, 55, '+', 'strong', size=22); d.line(318, 55, 426, 55, '', True); d.text(370, 42, 're + re, im + im', 'muted', size=12)
C.put('polymorphism', d, 'Adding 1 + 2i and 3 + 4i. The operator is an ordinary function with a short way to call it.',
      before='**What the compiler really sees:**')

d = D(640, 190, 'oop-dispatch', 'With virtual each shape runs its own area; without it both run Shape::area.')
for x, s in ((45, 'pointer'), (185, 'object'), (370, 'with virtual'), (550, 'without virtual')): d.text(x, 14, s, 'strong' if x > 200 else 'muted', size=14 if x > 200 else 13)
for i, (o, f, v) in enumerate((('Circle, r = 1', 'Circle::area', '3.14159'), ('Square, s = 2', 'Square::area', '4'))):
    y = 38 + i * 78
    d.cell(10, y, 70, 44, 'Shape *', 'a', size=13); d.line(80, y + 22, 118, y + 22, 'a', True); d.cell(120, y, 130, 44, o, 'c', size=14)
    for x, a, b, k in ((290, f, v, 'c'), (470, 'Shape::area', '0', 'b')): d.cell(x, y, 160, 44, '', k); code(d, x + 80, y + 15, a, k, 'middle', 12.5); d.text(x + 80, y + 32, v if k == 'c' else '0', k, size=13)
C.put('polymorphism', d, 'The same line s->area() in the loop, for both shapes. With virtual the object (teal) decides; without it the pointer (blue) decides.',
      before='**How to answer "what does this print?"**')

d = D(600, 165, 'oop-slice', 'Copying a Circle into a Shape variable keeps only the Shape part.')
d.text(110, 14, 'a Circle object', 'strong', size=14); d.cell(20, 32, 180, 42, 'Shape part', 'a'); d.cell(20, 74, 180, 42, 'r = 1', 'c')
code(d, 300, 60, 'Shape s = circle;', 'strong', 'middle', 13); d.line(205, 78, 398, 78, '', True)
d.text(490, 14, 'the variable s', 'strong', size=14); d.cell(400, 32, 180, 42, 'Shape part', 'a'); d.cell(400, 74, 180, 42, 'r is cut off', 'dim', size=14)
d.text(300, 146, 's.area() gives 0, because s is only a Shape', 'b', size=14)
C.put('polymorphism', d, 'A Shape variable has room for a Shape and nothing more. A pointer or reference has no such problem, because nothing is copied.',
      before='### How it works: vtables')

d = D(640, 215, 'oop-vtable', 'A virtual call follows the pointer to the object, its vptr to the class vtable, and the entry to the function.')
for x, s in ((36, 'pointer'), (190, 'objects'), (375, 'vtable of Circle'), (560, 'code')): d.text(x, 14, s, 'muted', size=13)
code(d, 36, 40, 's', 'strong', 'middle'); ptr(d, 10, 54, w=52)
for y, r, k in ((54, 1, 'c'), (146, 5, '')):
    d.cell(120, y, 66, 36, 'vptr', 'b', rx=2, size=14); d.cell(186, y, 74, 36, f'r = {r}', k, rx=2, size=14)
d.line(36, 72, 118, 72, 'a', True); d.text(90, 58, '1', 'a')
d.path('M153,54 V38 H300 V72 H313', 'b', True); d.text(286, 54, '2', 'b'); d.path('M153,146 V124 H300 V90 H313', 'b', True)
d.cell(315, 54, 120, 36, 'area', 'b', rx=2, size=14); d.cell(315, 90, 120, 36, 'destructor', 'b', rx=2, size=14)
for y, s in ((54, 'Circle::area'), (100, 'Circle::~Circle')): d.cell(490, y, 142, 36, '', 'c'); code(d, 561, y + 18, s, 'c', 'middle', 12.5)
d.line(435, 72, 488, 72, '', True); d.text(462, 58, '3', 'strong'); d.line(435, 110, 488, 117, '', True)
d.text(190, 200, 'another Circle: same vtable', 'muted', size=13)
C.put('polymorphism', d, 'Every object has its own vptr, but there is only one vtable per class. A Square would have a vptr leading to a different table.',
      before='**Following one call**, `s->area()`:')

d = D(620, 175, 'oop-vdtor', 'delete s destroys only the Shape part without a virtual destructor, and both parts with one.')
for x0, t, k, s in ((10, 'destructor not virtual', 'b', 'the Circle part is never cleaned up'), (325, 'virtual destructor', 'c', 'everything is cleaned up')):
    d.text(x0 + 142, 14, t, 'strong', size=14)
    for i, (n, f) in enumerate((('Circle part', '~Circle()'), ('Shape part', '~Shape()'))):
        ok = k == 'c' or i == 1; y = 34 + i * 52
        d.cell(x0, y, 130, 42, n, 'c' if ok else 'b', size=14)
        if ok: d.line(x0 + 180, y + 21, x0 + 132, y + 21, '', True); code(d, x0 + 190, y + 21, f, 'strong')
        else: d.text(x0 + 145, y + 21, 'forgotten', 'b', 'start', 14)
    d.text(x0 + 142, 158, s, k, size=14)
C.put('polymorphism', d, 'What delete s does when s is a Shape pointer to a Circle. With a virtual destructor, the order is derived first, then base.',
      before='**What prints**, if each destructor prints its name:')

d = D(600, 145, 'oop-downcast', 'dynamic_cast to Circle gives a pointer for a Circle and nullptr for a Square.')
for i, (o, r, k) in enumerate((('Circle', 'a pointer to the Circle', 'c'), ('Square', 'nullptr', 'b'))):
    y = 15 + i * 68
    d.cell(5, y, 80, 42, 'Shape *', 'a', size=14); d.line(85, y + 21, 138, y + 21, 'a', True); d.cell(140, y, 90, 42, o, '', size=14)
    d.line(230, y + 21, 398, y + 21, k if k == 'b' else '', True); d.text(314, y + 8, 'really a Circle?', 'muted', size=12.5); d.text(314, y + 36, 'yes' if i == 0 else 'no', k, size=13); d.cell(400, y, 190, 42, r, k, size=14)
C.put('polymorphism', d, 'dynamic_cast<Circle *>(s) asks the object what it is before answering. That is why you must test the result for nullptr.',
      before='```java\n// Java 16+: test the type and get a Circle variable in one step')

# ---------------------------------------------------------------- abstraction
d = D(600, 190, 'oop-plug', 'printAll depends only on the List interface, which ArrayList and LinkedList implement.')
d.cell(10, 28, 140, 44, 'printAll(items)', 'a', size=14); uml(d, 310, 15, 180, 'List', None, ['get(), size(), ...'], kind='', note='«interface»')
d.line(150, 50, 308, 50, 'a', True); d.text(229, 36, 'knows only this', 'a', size=13)
for x, n in ((230, 'ArrayList'), (430, 'LinkedList')): d.cell(x, 142, 140, 40, n, 'c', size=14); isa(d, x + 70, 142, 400, 90, True, 122)
C.put('abstraction', d, 'printAll is connected to the promise, not to a particular list. A list class written next year will work with it too.',
      before='**An everyday picture:** a car\'s pedals.')

d = D(640, 225, 'oop-abstract', 'Employee writes printPayslip and leaves salary blank; Manager and Engineer fill it in.')
uml(d, 205, 8, 230, 'Employee', ['name'], ['printPayslip()  written', ('salary()        blank', 'b')], note='«abstract»')
for x, n, v in ((60, 'Manager', '80000'), (380, 'Engineer', '60000')): uml(d, x, 158, 200, n, None, [(f'salary()  {v}', 'c')], kind='c'); isa(d, x + 100, 158, 320, 135, mid=153)
code(d, 15, 60, 'new Employee()', 'muted'); d.text(15, 82, 'not allowed: a blank is left', 'b', 'start', 12.5)
code(d, 455, 60, 'new Manager(...)', 'muted'); d.text(455, 82, 'allowed: no blanks', 'c', 'start', 12.5)
C.put('abstraction', d, 'An abstract class is a form with a blank in it. Each subclass fills in the blank, and only then can objects be created.',
      before='**Trace:** `new Manager("Rina").printPayslip()`')

d = D(620, 205, 'oop-interface', 'Image implements both Drawable and Resizable.')
uml(d, 20, 8, 170, 'Drawable', None, ['draw()', 'drawTwice()'], kind='a', note='«interface»'); uml(d, 220, 8, 170, 'Resizable', None, ['resize()'], kind='b', note='«interface»')
d.cell(125, 156, 160, 42, 'Image', 'c'); isa(d, 170, 156, 105, 104, True, 138); isa(d, 240, 156, 305, 83, True, 138)
d.text(510, 30, 'one Image, seen through', 'muted', size=13)
for y, a, b, k in ((56, 'Drawable d', 'draw, drawTwice', 'a'), (106, 'Resizable r', 'resize only', 'b'), (156, 'Image i', 'everything', 'c')): code(d, 420, y + 8, a, k); d.text(420, y + 27, b, 'muted', 'start', 13)
C.put('abstraction', d, 'A class has one parent class but can sign several contracts. The type of the variable decides which contract you can use.',
      before='**Two things to notice:**')

d = D(640, 190, 'oop-layers', 'List promises the methods, AbstractList writes the common ones, ArrayList finishes the rest.')
for i, (n, t, full, s) in enumerate((('List', 'interface', 0, 'promises every method'), ('AbstractList', 'abstract class', 3, 'writes the common ones'), ('ArrayList', 'concrete class', 5, 'writes the rest'))):
    y = 12 + i * 62
    d.text(10, y + 11, n, 'strong', 'start', 14); d.text(10, y + 30, t, 'muted', 'start', 12.5)
    for j in range(5): d.cell(150 + j * 58, y, 54, 40, '', 'c' if j < full else 'dim')
    d.text(460, y + 20, s, '', 'start', 14)
C.put('abstraction', d, 'Each square is a method: dashed is only promised, teal is written. The abstract class saves every new list from writing the same common methods again.',
      before='## Summary')

d = D(600, 200, 'oop-choose', 'Choose an abstract class when classes share fields or code, otherwise an interface.')
rel(d, 150, 100, 'Do they share fields or code?', w=290, h=110)
d.path('M150,45 V26 H358', '', True); d.text(255, 13, 'yes', 'strong', size=13); d.cell(360, 5, 230, 44, 'abstract class', 'a')
d.path('M150,155 V174 H358', '', True); d.text(255, 188, 'no', 'strong', size=13); d.cell(360, 152, 230, 44, 'interface', 'c')
d.line(475, 49, 475, 150, '', True, True); d.text(465, 92, 'also needs other types?', 'muted', 'end', 13); d.text(465, 110, 'add interfaces', 'muted', 'end', 13)
C.put('abstraction', d, 'A quick way to decide. If you end up at the abstract class, the same class can still implement as many interfaces as it likes.',
      before='**Rules of thumb:**')
print(C.count, 'figures')
