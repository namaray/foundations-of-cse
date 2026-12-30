"""Figures for Database Systems: ER model, relational model, algebra, SQL, dependencies, normalization."""
from _place import Course
from _db import att, cylinder, ent, link, rel, table, under
from dg import D

C = Course('database-systems')

# ---------------------------------------------------------------- ER model
d = D(620, 235, 'db-files', 'Separate files copy the same data; a DBMS gives all programs one shared database.')
for i, s in enumerate(('Admissions', 'Exams', 'Library')):
    y = 45 + i * 58
    d.cell(10, y, 104, 38, s, 'a', size=14); d.line(114, y + 19, 158, y + 19, '', True)
    d.cell(160, y, 104, 38, 'Rina, CSE', 'b', size=13)
    d.cell(330, y, 104, 38, s, 'a', size=14); d.line(434, y + 19, 466, 122 + (i - 1) * 16, '', True)
d.cell(468, 84, 62, 76, 'DBMS', 'c', size=14); d.line(530, 122, 550, 122, '', True)
cylinder(d, 552, 82, 60, 80, 'b'); d.text(582, 124, 'one', 'b', size=13); d.text(582, 141, 'copy', 'b', size=13)
d.text(137, 20, 'Files: one per program', 'strong'); d.text(470, 20, 'Shared database', 'strong')
d.text(137, 224, '3 copies that can disagree', 'muted'); d.text(470, 224, '1 copy, rules checked centrally', 'muted')
C.put('er-model', d, 'If Rina changes department, the file approach needs three separate updates, and missing one leaves the data inconsistent. A DBMS stores the fact once.',
      before='## 2. Levels of abstraction')

d = D(620, 262, 'db-levels', 'Three levels of abstraction: views, logical schema, physical storage.')
for i, s in enumerate(('Student view', 'Teacher view', 'Accounts view')):
    d.cell(20 + i * 135, 15, 125, 42, s, 'a', size=14); d.line(82 + i * 135, 57, 150 + i * 67, 103)
d.cell(20, 105, 395, 48, 'Logical: tables, columns, constraints', 'b')
d.line(217, 153, 217, 201)
d.cell(20, 203, 395, 48, 'Physical: files, blocks, indexes', 'c')
for y, a, b in ((80, 'Logical data independence', 'change tables, keep the views'), (178, 'Physical data independence', 'change storage, keep the tables')):
    d.line(20, y, 425, y, '', dash=True); d.text(432, y - 9, a, 'strong', 'start', size=13); d.text(432, y + 10, b, 'muted', 'start', size=11.5)
C.put('er-model', d, 'Each dashed line is a boundary that hides the level below it. Adding an index changes only the bottom box, so nothing above it notices.',
      before='- **Physical data independence:** changing the physical level')

d = D(620, 270, 'db-attrs', 'A Student entity with a key, simple, composite, multivalued and derived attribute.')
c = (310, 140)
for x, y, s, t in ((190, 40, 'sid', 'key'), (430, 40, 'cgpa', ''), (125, 140, 'name', ''), (505, 140, 'phone_number', 'multi'), (190, 232, 'date_of_birth', ''), (430, 232, 'age', 'derived')):
    d.line(*c, x, y); att(d, x, y, s, t)
for y, s in ((85, 'first'), (195, 'last')):
    d.line(125, 140, 45, y); att(d, 45, y, s)
ent(d, *c, 'Student')
for x, y, s in ((255, 40, 'key'), (492, 40, 'simple'), (72, 140, ''), (508, 173, 'multivalued'), (125, 172, 'composite'), (490, 232, 'derived')):
    if s: d.text(x, y, s, 'muted', 'middle' if s in ('multivalued', 'composite') else 'start' if s != 'key' else 'middle')
C.put('er-model', d, 'Every attribute type on one entity. The key is underlined, the multivalued oval is double, the derived oval is dashed, and the composite one has its own sub-ovals.',
      before='## 4. Relationships')

def mapping(d, x, left, right, pairs, title, names):
    for cx, vs, nm in ((x + 32, left, names[0]), (x + 148, right, names[1])):
        d.ellipse(cx, 98, 32, 70); d.text(cx, 14, nm, 'muted')
        for i, v in enumerate(vs):
            d.dot(cx + (10 if cx == x + 32 else -10), 58 + i * 40, 'a'); d.text(cx + (-8 if cx == x + 32 else 9), 58 + i * 40, v, size=13)
    for i, j in pairs:
        d.line(x + 42, 58 + i * 40, x + 138, 58 + j * 40, 'a')
    d.text(x + 90, 188, title, 'strong')
d = D(620, 215, 'db-card', 'One-to-one, one-to-many and many-to-many mappings.')
mapping(d, 5, ['D1', 'D2'], ['P1', 'P2', 'P3'], [(0, 0), (1, 2)], '1 : 1  headed by', ('Department', 'Professor'))
mapping(d, 220, ['D1', 'D2'], ['P1', 'P2', 'P3'], [(0, 0), (0, 1), (1, 2)], '1 : N  employs', ('Department', 'Professor'))
mapping(d, 435, ['S1', 'S2', 'S3'], ['C1', 'C2', 'C3'], [(0, 0), (0, 1), (1, 0), (2, 1), (2, 2)], 'M : N  enrolls in', ('Student', 'Course'))
C.put('er-model', d, 'Count the lines leaving each point. In 1:1 nobody has more than one. In 1:N a department can have many lines, but each professor has only one. In M:N both sides can have many.',
      before='### Participation')

d = D(640, 455, 'db-er', 'ER diagram of a university: Student enrolls in Course, Course offered by Department, Department employs and is headed by Professor.')
S, K, DP, P = (105, 105), (535, 105), (535, 350), (105, 350)
for (ex, ey), ats in ((S, ((45, 35, 'sid', 'key'), (118, 35, 'name', ''), (195, 35, 'cgpa', ''))),
                      (K, ((425, 35, 'cid', 'key'), (500, 35, 'title', ''), (590, 35, 'credits', ''))),
                      (DP, ((475, 425, 'dept_id', 'key'), (575, 425, 'name', ''))),
                      (P, ((60, 425, 'pid', 'key'), (140, 425, 'name', '')))):
    for x, y, s, t in ats:
        d.line(ex, ey, x, y); att(d, x, y, s, t)
d.line(320, 105, 320, 35); att(d, 320, 35, 'grade')
link(d, S, (320, 105), label='M', at=.32); link(d, (320, 105), K, label='N', at=.68)
link(d, K, (535, 228), True, 'N', .32, -16); link(d, (535, 228), DP, label='1', at=.65, off=-14)
link(d, DP, (320, 290), label='1', at=.36, off=12); link(d, (320, 290), P, label='1', at=.66, off=12)
link(d, DP, (320, 400), label='1', at=.36, off=-13); link(d, (320, 400), P, label='N', at=.66, off=-13)
rel(d, 320, 105, 'enrolls'); rel(d, 535, 228, 'offered by', w=165); rel(d, 320, 290, 'headed by', w=155); rel(d, 320, 400, 'employs')
for p, s in ((S, 'Student'), (K, 'Course'), (DP, 'Department'), (P, 'Professor')): ent(d, *p, s)
C.put('er-model', d, 'Read it along the lines: a student enrolls in many courses (M:N, with a grade for each pair), a department employs many professors (1:N) and is headed by one (1:1). '
      'The double line means every course must be offered by some department.',
      [('a', 'entity set'), ('b', 'relationship set'), ('plain', 'attribute')],
      before='## 5. Weak entities')

d = D(620, 175, 'db-weak', 'Dependent is a weak entity identified by its owner Employee.')
E, W = (110, 115), (505, 115)
for x, y, s, t, o in ((60, 40, 'emp_id', 'key', E), (150, 40, 'name', '', E), (460, 40, 'name', 'partial', W), (550, 40, 'age', '', W)):
    d.line(*o, x, y); att(d, x, y, s, t)
link(d, E, (305, 115), label='1', at=.42); link(d, (305, 115), W, True, 'N', .5, -16)
rel(d, 305, 115, 'has', True, 120, 70); ent(d, *E, 'Employee'); ent(d, *W, 'Dependent', True)
C.put('er-model', d, 'Double shapes mark the weak side: Dependent has only a partial key (dashed underline), so its full key is (emp_id, name). The double line shows it cannot exist without an employee.',
      before='## 6. Specialization and generalization')

d = D(620, 270, 'db-isa', 'Person specialised into Student and Faculty with an ISA triangle.')
for x, y, s, t, o in ((185, 32, 'person_id', 'key', (310, 60)), (420, 35, 'name', '', (310, 60)), (60, 235, 'cgpa', '', (150, 190)), (150, 248, 'major', '', (150, 190)),
                      (470, 248, 'salary', '', (470, 190)), (570, 235, 'rank', '', (470, 190))):
    d.line(*o, x, y); att(d, x, y, s, t)
d.line(310, 60, 310, 110); d.line(310, 140, 150, 190); d.line(310, 140, 470, 190)
d.raw('<path class="dg-cell-c" d="M310,98 L352,154 L268,154 Z"/>'); d.text(310, 138, 'ISA', 'c', size=13)
ent(d, 310, 60, 'Person'); ent(d, 150, 190, 'Student'); ent(d, 470, 190, 'Faculty')
d.text(125, 118, 'specialization ↓', 'muted'); d.text(500, 118, 'generalization ↑', 'muted')
C.put('er-model', d, 'Student and Faculty inherit person_id and name from Person and add their own attributes. Going down is specialization; going up is generalization.',
      before="Drawn with an \"ISA\" triangle.")

# ---------------------------------------------------------------- relational model
ST = [(101, 'Rina', 'CSE', '3.75'), (102, 'Tanvir', 'EEE', '3.40'), (103, 'Mitu', 'CSE', '3.90')]
d = D(620, 195, 'db-anatomy', 'The Student table with its attributes, tuples, degree and cardinality labelled.')
table(d, 120, 55, ['sid', 'name', 'dept', 'cgpa'], ST, 95, hl={(1, None): 'a'}, keys=('sid',), rh=30)
d.text(310, 38, '4 attributes, so the degree is 4', 'strong', size=13); d.path('M120,50 v-4 h380 v4')
d.text(104, 130, 'a tuple', 'a', 'end'); d.path('M508,85 h5 v90 h-5')
d.text(522, 122, '3 tuples, so', 'strong', 'start', size=13); d.text(522, 140, 'cardinality 3', 'strong', 'start', size=13)
d.text(104, 70, 'schema', 'muted', 'end')
C.put('relational-model', d, 'The header row is the schema, which rarely changes. The rows below it are the instance, which changes all the time.',
      before='Because a relation is a **set**')

d = D(600, 240, 'db-keys', 'Keys nested: primary key inside candidate keys inside superkeys.')
d.rect(10, 10, 580, 220, 'a', rx=16); d.rect(215, 45, 355, 165, 'b', rx=14); d.rect(390, 80, 160, 105, 'c', rx=12)
d.text(110, 35, 'superkeys', 'a'); d.text(300, 70, 'candidate keys', 'b'); d.text(470, 105, 'primary key', 'c')
for i, s in enumerate(('{sid, name}', '{email, dept}', '{sid, email}')): d.text(110, 85 + i * 32, s)
d.text(300, 133, '{email}'); d.text(470, 142, '{sid}')
d.text(110, 200, 'unique', 'muted'); d.text(300, 190, 'unique and minimal', 'muted'); d.text(470, 168, 'the chosen one', 'muted')
C.put('relational-model', d, 'Every candidate key is a superkey with nothing left to remove. {sid, name} is unique, but only because sid already is, so it is not minimal.',
      before='Attributes that belong to some candidate key are **prime** attributes')

d = D(620, 235, 'db-fk', 'Enrolled.sid refers to Student.sid; a row with sid 999 is rejected.')
a = table(d, 20, 45, ['sid', 'name', 'dept'], [r[:3] for r in ST], 72, 'Student', hl={(None, 0): 'a'}, keys=('sid',))
b = table(d, 385, 45, ['sid', 'cid', 'grade'], [(101, 'C1', 'A'), (101, 'C2', 'B+'), (103, 'C1', 'A−'), (999, 'C1', 'B')], 72, 'Enrolled',
          hl={(None, 0): 'a', (3, None): 'b', (3, 0): 'b'}, keys=('sid', 'cid'))
for r, t in ((0, 0), (1, 0), (2, 2)):
    d.line(383, b(r, 0)[1], 238, a(t, 0)[1], 'a', True)
d.line(383, b(3, 0)[1], 300, b(3, 0)[1], 'b', True, True); d.text(292, b(3, 0)[1], 'no student 999', 'b', 'end')
d.text(128, 190, 'referenced (primary key)', 'muted'); d.text(493, 215, 'referencing (foreign key)', 'muted')
C.put('relational-model', d, 'Referential integrity: every sid in Enrolled must point to a real student. The DBMS refuses the last row because student 999 does not exist.',
      before='When a referenced row is deleted or its key updated')

d = D(620, 300, 'db-mapmn', 'Student enrolls in Course becomes three tables, with Enrolled holding both keys.')
link(d, (100, 45), (310, 45), label='M', at=.4); link(d, (310, 45), (520, 45), label='N', at=.6)
d.line(310, 45, 420, 97); att(d, 420, 97, 'grade')
ent(d, 100, 45, 'Student'); rel(d, 310, 45, 'enrolls'); ent(d, 520, 45, 'Course')
for x in (100, 520): d.line(x, 68, x, 176, '', True, True)
d.line(310, 78, 310, 176, 'b', True)
t1 = table(d, 15, 200, ['sid', 'name', 'cgpa'], [('101', 'Rina', '3.75')], 58, 'Student', keys=('sid',))
t2 = table(d, 223, 200, ['sid', 'cid', 'grade'], [('101', 'C1', 'A')], 58, 'Enrolled', hl={(0, 0): 'a', (0, 1): 'a'}, keys=('sid', 'cid'))
t3 = table(d, 431, 200, ['cid', 'title', 'credits'], [('C1', 'Databases', '3')], [40, 80, 56], 'Course', keys=('cid',))
d.path('M252,258 V280 H44 V260', 'a', True); d.path('M310,258 V280 H451 V260', 'a', True)
d.text(148, 292, 'foreign key', 'a', size=12); d.text(382, 292, 'foreign key', 'a', size=12)
C.put('relational-model', d, 'An M:N relationship becomes its own table. Its primary key is the two foreign keys together, and the relationship attribute (grade) goes there too.',
      before='**Example.** *Department* (1:N) **employs** *Professor* gives')

d = D(620, 275, 'db-map1n', 'Department employs Professor becomes a dept_id foreign key in Professor.')
link(d, (110, 45), (310, 45), label='1', at=.45); link(d, (310, 45), (505, 45), label='N', at=.55)
ent(d, 110, 45, 'Department'); rel(d, 310, 45, 'employs'); ent(d, 505, 45, 'Professor')
d.line(110, 68, 110, 106, '', True, True); d.line(505, 68, 505, 106, '', True, True)
a = table(d, 20, 130, ['dept_id', 'name'], [('D1', 'CSE'), ('D2', 'EEE')], 85, 'Department', keys=('dept_id',))
b = table(d, 385, 130, ['pid', 'name', 'dept_id'], [('P1', 'Karim', 'D1'), ('P2', 'Sultana', 'D1'), ('P3', 'Hasan', 'D2')], 74, 'Professor', hl={(None, 2): 'a'}, keys=('pid',))
for r, t in ((0, 0), (1, 0), (2, 1)):
    d.line(383, b(r, 0)[1], 192, a(t, 0)[1], 'a', True)
d.text(290, 262, 'the relationship has no table of its own', 'muted')
C.put('relational-model', d, 'A 1:N relationship needs no new table. Each professor has only one department, so one extra column on the "many" side is enough.',
      before='## Summary')

# ---------------------------------------------------------------- relational algebra
def grid(d, x, y, r, c, hot, k='a', cw=22, ch=18):
    for i in range(r):
        for j in range(c):
            d.cell(x + j * cw, y + i * ch, cw, ch, '', k if hot(i, j) else '', rx=0)
d = D(620, 175, 'db-ops', 'Selection keeps rows, projection keeps columns, product pairs every row.')
grid(d, 35, 25, 5, 4, lambda i, j: i in (1, 3)); grid(d, 220, 25, 5, 4, lambda i, j: j in (0, 2))
grid(d, 372, 25, 2, 2, lambda i, j: True); d.text(432, 43, '×', 'strong', size=18); grid(d, 448, 25, 3, 2, lambda i, j: True, 'b'); d.text(508, 43, '=', 'strong', size=18)
for i in range(6):
    for j in range(4): d.cell(524 + j * 22, 15 + i * 18, 22, 18, '', 'a' if j < 2 else 'b', rx=0)
for x, a, b in ((79, 'σ selection', 'some rows'), (264, 'π projection', 'some columns'), (490, '× product', '2 × 3 = 6 rows')):
    d.text(x, 143, a, 'strong'); d.text(x, 164, b, 'muted')
C.put('relational-algebra', d, 'Selection cuts a table horizontally and projection cuts it vertically. The product puts every row of one table beside every row of the other.',
      before='Union, difference and intersection need **union-compatible** relations')

d = D(600, 145, 'db-setops', 'Venn diagrams of union, intersection and difference of two relations.')
for i, (s, sh) in enumerate((('R ∪ S', ['0', '1', '01']), ('R ∩ S', ['01']), ('R − S', ['0']))):
    x = 100 + i * 200
    d.venn([(x - 27, 58, 45), (x + 27, 58, 45)], sh); d.text(x - 48, 58, 'R', 'strong'); d.text(x + 48, 58, 'S', 'strong'); d.text(x, 128, s, 'strong')
C.put('relational-algebra', d, 'Each circle is a set of rows, so these work exactly as they do for sets, and duplicates disappear.',
      before='Conditions in $\\sigma$ can use')

d = D(640, 345, 'db-join', 'Natural join of Student and Enrolled on sid, then the left outer join that also keeps Mitu.')
a = table(d, 20, 35, ['sid', 'name'], [(101, 'Rina'), (102, 'Tanvir'), (103, 'Mitu')], [55, 75], 'Student', hl={(2, None): 'b'}, keys=('sid',))
b = table(d, 250, 35, ['sid', 'cid'], [(101, 'C1'), (101, 'C2'), (102, 'C1')], 55, 'Enrolled', keys=('sid', 'cid'))
for i, j in ((0, 0), (0, 1), (1, 2)): d.line(150, a(i, 1)[1], 248, b(j, 0)[1], 'a')
d.text(400, 78, 'Mitu has no matching row,', 'b', 'start', size=13); d.text(400, 98, 'so only an outer join', 'b', 'start', size=13); d.text(400, 118, 'keeps this student.', 'b', 'start', size=13)
J = [(101, 'Rina', 'C1'), (101, 'Rina', 'C2'), (102, 'Tanvir', 'C1')]
table(d, 20, 190, ['sid', 'name', 'cid'], J, [55, 75, 70], 'Student ⋈ Enrolled'); table(d, 340, 190, ['sid', 'name', 'cid'], J + [(103, 'Mitu', 'NULL')], [55, 75, 70], 'Student ⟕ Enrolled', hl={(3, None): 'b'})
C.put('relational-algebra', d, 'Each line joins two rows with the same sid. The natural join keeps only matched pairs; the left outer join adds the unmatched student with NULL.',
      after='$\\text{Student} ⟕ \\text{Enrolled}$ lists every student, including those enrolled in nothing (with NULL course and grade).')

d = D(640, 145, 'db-outer', 'Which rows each join keeps: inner, left, right and full.')
for i, (s, sh) in enumerate((('inner', ['01']), ('left outer', ['0', '01']), ('right outer', ['1', '01']), ('full outer', ['0', '1', '01']))):
    x = 80 + i * 160
    d.venn([(x - 24, 55, 40), (x + 24, 55, 40)], sh); d.text(x - 43, 55, 'R', 'strong'); d.text(x + 43, 55, 'S', 'strong'); d.text(x, 122, s, 'strong')
C.put('relational-algebra', d, 'The overlap stands for rows that find a match. The outer joins also keep the shaded unmatched rows and fill the missing columns with NULL.',
      before='## 3. Division')

d = D(520, 205, 'db-div', 'Division: students 1 and 3 have a tick under every required course C1 and C2.')
for j, s in enumerate(('C1', 'C2', 'C3')): d.text(165 + j * 62, 40, s, 'b' if j < 2 else 'muted')
d.text(196, 17, 'required: S = {C1, C2}', 'b', size=13)
for i, (n, t) in enumerate(((1, '110'), (2, '100'), (3, '111'))):
    y = 55 + i * 42; ok = t[:2] == '11'
    d.text(85, y + 18, f'student {n}', 'c' if ok else '')
    for j, v in enumerate(t): d.cell(136 + j * 62, y, 58, 36, '✓' if v == '1' else '✗' if j < 2 else '–', ('c' if v == '1' else 'b') if j < 2 else 'dim')
    d.text(340, y + 18, 'in R ÷ S' if ok else 'not in R ÷ S: C2 is missing', 'c' if ok else 'muted', 'start')
C.put('relational-algebra', d, 'A student is in the result only if every required column has a tick. Extra courses such as C3 make no difference.',
      before='Division can be written with the basic operators:')

# ---------------------------------------------------------------- SQL
d = D(620, 195, 'db-order', 'SQL evaluation order from FROM to LIMIT.')
for i, (s, n, k) in enumerate((('FROM', 'build rows', 'a'), ('WHERE', 'filter rows', 'a'), ('GROUP BY', 'form groups', 'b'), ('HAVING', 'filter groups', 'b'),
                               ('SELECT', 'compute columns', 'c'), ('DISTINCT', 'drop duplicates', 'c'), ('ORDER BY', 'sort', 'c'), ('LIMIT', 'take the first few', 'c'))):
    x, y = 15 + (i % 4) * 152, 15 + (i // 4) * 98
    d.cell(x, y, 118, 40, f'{i + 1}. {s}', k, size=14); d.text(x + 59, y + 56, n, 'muted', size=12.5)
    if i % 4 < 3: d.line(x + 118, y + 20, x + 150, y + 20, '', True)
d.path('M590,35 h16 v55 h-601 v43 h8', '', True)
C.put('sql', d, 'You write SELECT first, but it runs fifth. Anything created in a later step, such as an aggregate or an alias, does not exist yet in an earlier one.',
      [('a', 'works on rows'), ('b', 'works on groups'), ('c', 'builds the output')],
      before='That is why `WHERE AVG(cgpa) > 3` is an error')

d = D(640, 240, 'db-group', 'Six rows form three groups by department; HAVING removes the group with one row.')
rows = [('CSE', '3.8'), ('CSE', '3.6'), ('CSE', '3.4'), ('EEE', '3.0'), ('BBA', '3.2'), ('BBA', '3.6')]
kd = {'CSE': 'a', 'EEE': '', 'BBA': 'c'}
a = table(d, 10, 35, ['dept', 'cgpa'], rows, 62, 'Student', hl={(i, None): kd[r[0]] for i, r in enumerate(rows) if kd[r[0]]})
b = table(d, 215, 63, ['dept', 'AVG', 'COUNT'], [('CSE', '3.6', '3'), ('EEE', '3.0', '1'), ('BBA', '3.4', '2')], [55, 50, 62], 'after GROUP BY', hl={(0, None): 'a', (1, None): 'dim', (2, None): 'c'})
table(d, 470, 77, ['dept', 'AVG', 'COUNT'], [('CSE', '3.6', '3'), ('BBA', '3.4', '2')], [55, 50, 62], 'after HAVING', hl={(0, None): 'a', (1, None): 'c'})
for r0, r1, g in ((0, 2, 0), (3, 3, 1), (4, 5, 2)):
    d.path(f'M138,{a(r0, 0)[1] - 9:.0f} h6 V{a(r1, 0)[1] + 9:.0f} h-6'); d.line(146, (a(r0, 0)[1] + a(r1, 0)[1]) / 2, 213, b(g, 0)[1], '', True)
d.line(384, 119, 468, 119, '', True); d.text(425, 200, 'HAVING COUNT(*) > 1', 'muted'); d.text(425, 219, 'drops EEE', 'muted')
C.put('sql', d, 'GROUP BY dept squeezes each group into one row. That is why every selected column must be the grouping column or an aggregate: one output row cannot show three different names.',
      before='### Evaluation order')

d = D(600, 180, 'db-null', 'WHERE cgpa > 3.5 is true, false and unknown for three rows; only the true row is kept.')
a = table(d, 20, 40, ['name', 'cgpa'], [('Rina', '3.8'), ('Tanvir', '3.1'), ('Mitu', 'NULL')], [80, 70], 'Student', rh=32, hl={(2, 1): 'b'})
for i, (s, k, r, rk) in enumerate((('TRUE', 'c', 'kept', 'c'), ('FALSE', 'dim', 'dropped', 'muted'), ('UNKNOWN', 'b', 'dropped', 'muted'))):
    y = a(i, 0)[1]
    d.line(170, y, 288, y, '', True); d.cell(290, y - 13, 100, 26, s, k, size=13); d.line(390, y, 448, y, '', True); d.text(456, y, r, rk, 'start')
d.text(228, 28, 'cgpa > 3.5', 'strong')
C.put('sql', d, 'Mitu\'s row is not false, but it is not true either, so WHERE drops it. The condition NOT (cgpa > 3.5) would drop it as well.',
      before='- Aggregates **ignore** NULLs')

d = D(620, 200, 'db-view', 'The view CSE_Toppers shows some rows and columns of Student.')
a = table(d, 15, 40, ['sid', 'name', 'dept', 'cgpa'], [(101, 'Rina', 'CSE', '3.75'), (102, 'Tanvir', 'EEE', '3.40'), (103, 'Mitu', 'CSE', '3.90'), (104, 'Arif', 'CSE', '3.10')], 64, 'Student (stored)',
          hl={(r, c): 'a' for r in (0, 2) for c in (0, 1, 3)})
b = table(d, 415, 68, ['sid', 'name', 'cgpa'], [(101, 'Rina', '3.75'), (103, 'Mitu', '3.90')], 62, 'CSE_Toppers (view)', hl={(0, None): 'a', (1, None): 'a'}, title_kind='a')
d.line(273, 110, 413, 110, 'a', True); d.text(343, 95, 'saved query', 'a', size=13); d.text(508, 175, 'no data of its own', 'muted')
C.put('sql', d, 'The view stores only the query, so it always reflects the current Student table. A user who can see only the view never sees the other students or the dept column.',
      before='Views simplify complex queries')

# ---------------------------------------------------------------- functional dependencies
d = D(620, 190, 'db-fd', 'Rows that agree on dept agree on dept_head, but rows that agree on name differ in sid.')
R = [(101, 'Rina', 'CSE', 'Karim'), (102, 'Tanvir', 'CSE', 'Karim'), (103, 'Rina', 'EEE', 'Sultana')]
table(d, 15, 45, ['sid', 'name', 'dept', 'dept_head'], R, [48, 62, 55, 88], 'dept → dept_head holds', hl={(0, 2): 'c', (1, 2): 'c', (0, 3): 'c', (1, 3): 'c'}, title_kind='c')
table(d, 345, 45, ['sid', 'name', 'dept', 'dept_head'], R, [48, 62, 55, 88], 'name → sid fails', hl={(0, 1): 'b', (2, 1): 'b', (0, 0): 'b', (2, 0): 'b'}, title_kind='b')
d.text(141, 178, 'same dept, same head', 'muted'); d.text(471, 178, 'same name, different sid', 'muted')
C.put('functional-dependencies', d, 'To test X → Y, look for two rows that agree on X. If they ever disagree on Y, the dependency fails.',
      before='FDs come from the **meaning** of the data')

d = D(620, 145, 'db-closure', 'Closure of AD grows from AD to ABD to ABCD to ABCDE.')
for i, (s, new, f) in enumerate((('AD', '', ''), ('AD', 'B', 'A → B'), ('ABD', 'C', 'B → C'), ('ABCD', 'E', 'CD → E'))):
    x = 12 + i * 160
    for j, ch in enumerate(sorted(s + new)): d.cell(x + j * 23, 45, 23, 34, ch, 'c' if ch == new else 'a', rx=2, size=14)
    if i < 3:
        end = x + len(s + new) * 23
        d.line(end + 3, 62, x + 157, 62, '', True)
    if f: d.text(x - 24 + (8 if i > 1 else 0), 27, f, 'strong', size=13)
d.text(12, 27, 'start', 'muted', 'start'); d.text(310, 118, 'All five attributes are reached, so AD is a superkey.', 'muted')
C.put('functional-dependencies', d, 'Computing {A, D}⁺ one dependency at a time. Each step uses an FD whose whole left side is already in the set.',
      [('a', 'already in the closure'), ('c', 'just added')],
      before='**Uses of attribute closure:**')

d = D(560, 195, 'db-cycle', 'With B present, A gives C, C gives D and D gives A.')
g = {'A': (180, 40), 'C': (380, 40), 'D': (280, 150)}
d.edge(g['A'], g['C'], 19, 19, 'a', True); d.edge(g['C'], g['D'], 19, 19, 'a', True); d.edge(g['D'], g['A'], 19, 19, 'a', True)
for k, p in g.items(): d.circle(*p, 19, k, 'a')
d.circle(280, 88, 17, 'B', 'b'); d.line(280, 71, 280, 45, 'b', True)
d.text(280, 20, 'AB → C', 'strong'); d.text(350, 103, 'C → D', 'strong', 'start'); d.text(208, 103, 'D → A', 'strong', 'end')
C.put('functional-dependencies', d, 'A, C and D form a loop, so having any one of them together with B gives the rest. B has no arrow coming in, so every key must contain it: AB, BC and BD.',
      before='Each is minimal (neither attribute alone works)')

d = D(560, 135, 'db-cover', 'A to C is redundant because A to B and B to C already give it.')
for x0, dash in ((40, True), (340, False)):
    p = {k: (x0 + i * 85, 60) for i, k in enumerate('ABC')}
    d.edge(p['A'], p['B'], 18, 18, 'a', True); d.edge(p['B'], p['C'], 18, 18, 'a', True)
    if dash: d.edge(p['A'], p['C'], 18, 18, 'b', True, bend=-70, dash=True)
    for k, q in p.items(): d.circle(*q, 18, k, 'a')
d.line(245, 60, 300, 60, '', True)
d.text(125, 115, 'A → C is implied', 'b'); d.text(425, 115, 'minimal cover', 'strong')
C.put('functional-dependencies', d, 'Step 3 as a picture: the dashed arrow can be removed because the path A → B → C already gives the same information.',
      before='Minimal covers are the starting point for the 3NF synthesis algorithm')

# ---------------------------------------------------------------- normalization
d = D(620, 185, 'db-anomaly', 'The big enrolment table with repeated facts highlighted.')
table(d, 100, 20, ['sid', 'name', 'cid', 'title', 'grade'], [(101, 'Rina', 'C1', 'Databases', 'A'), (101, 'Rina', 'C2', 'Networks', 'B+'), (102, 'Tanvir', 'C1', 'Databases', 'A−')], [70, 85, 65, 110, 75],
      hl={(0, 1): 'a', (1, 1): 'a', (0, 3): 'b', (2, 3): 'b'}, keys=('sid', 'cid'))
d.text(215, 155, '"101 is Rina" stored twice', 'a', size=13); d.text(425, 155, '"C1 is Databases" stored twice', 'b', size=13)
d.text(310, 175, 'one fact should be stored in one place', 'muted')
C.put('normalization', d, 'Each colour is a single fact stored more than once. Every anomaly below comes from these repeats.',
      before='- **Update anomaly:** renaming course C1')

d = D(620, 250, 'db-nested-nf', 'Normal forms nested from 1NF down to 4NF.')
for i, (s, n, k) in enumerate((('1NF', 'atomic values', ''), ('2NF', 'no partial dependencies', 'a'), ('3NF', 'no transitive dependencies', 'b'), ('BCNF', 'every determinant is a superkey', 'c'))):
    d.rect(10 + i * 32, 10 + i * 55, 600 - i * 64, 230 - i * 62 if i < 3 else 48, k, rx=12)
    d.text(28 + i * 32, 34 + i * 55, s, k or 'strong', 'start'); d.text(90 + i * 32, 34 + i * 55, n, '', 'start', size=14)
C.put('normalization', d, 'Each box adds a rule to the one around it, so a relation in BCNF is automatically in 3NF, 2NF and 1NF.',
      before='A relation whose candidate keys are all single attributes is automatically in 2NF')

def attrs(d, y, items, kinds, w=92, x0=20, gap=14):
    pos = {}
    for i, s in enumerate(items):
        x = x0 + i * (w + gap)
        d.rect(x, y, w, 36, kinds.get(s, '')); d.rich(x + w / 2, y + 18, under(s) if kinds.get(s) == 'a' else s, kinds.get(s, ''), size=14)
        pos[s] = x + w / 2
    return pos
d = D(560, 280, 'db-2nf', 'Partial dependencies on sid and cid, and the three tables that remove them.')
p = attrs(d, 75, ['sid', 'cid', 'name', 'title', 'grade'], {'sid': 'a', 'cid': 'a'})
d.path(f'M{p["sid"]},73 V28 H{p["name"]} V71', 'b', True); d.path(f'M{p["cid"]},113 V150 H{p["title"]} V115', 'b', True)
d.path(f'M{p["sid"] + 25},73 V52 H{p["cid"] - 25} V73'); d.path(f'M{(p["sid"] + p["cid"]) / 2},52 V12 H{p["grade"]} V71', '', True)
d.text(178, 164, 'partial', 'b', size=13); d.text(152, 40, 'partial', 'b', size=13)
d.line(270, 172, 270, 200, '', True)
for x, w, t, cs, ks in ((20, 55, 'Student', ['sid', 'name'], ('sid',)), (200, 55, 'Course', ['cid', 'title'], ('cid',)), (370, 55, 'Enrolled', ['sid', 'cid', 'grade'], ('sid', 'cid'))):
    table(d, x, 235, cs, [], w, t, keys=ks, rh=32)
C.put('normalization', d, 'The amber arrows start from only half of the key: these are the partial dependencies. Each one moves into its own table, and only grade, which needs the whole key, stays.',
      [('a', 'part of the key'), ('b', 'partial dependency')],
      before='**2NF but not 3NF.**')

d = D(560, 195, 'db-3nf', 'Transitive dependency eid to dept to dept_head, and the two tables that remove it.')
p = attrs(d, 25, ['eid', 'dept', 'dept_head'], {'eid': 'a'}, w=110, gap=80, x0=35)
d.line(145, 43, 223, 43, 'a', True); d.line(335, 43, 413, 43, 'b', True)
d.text(280, 85, 'eid reaches dept_head only through dept', 'muted'); d.line(280, 98, 280, 122, '', True)
table(d, 90, 150, ['eid', 'dept'], [], 75, 'Employee', keys=('eid',), rh=32); table(d, 310, 150, ['dept', 'dept_head'], [], [75, 95], 'Department', keys=('dept',), rh=32)
C.put('normalization', d, 'The amber arrow starts from a non-key attribute, so the head is repeated for every employee of a department. Splitting at dept stores each head once.',
      before='**3NF but not BCNF.**')

d = D(560, 210, 'db-bcnf', 'Teaches: student and course determine instructor, and instructor determines course.')
p = attrs(d, 50, ['student', 'course', 'instructor'], {'student': 'a', 'course': 'a'}, w=110, gap=50, x0=65)
d.path(f'M{p["student"]},48 V30 H{p["course"]} V48'); d.path(f'M{(p["student"] + p["course"]) / 2},30 V14 H{p["instructor"]} V46', '', True)
d.path(f'M{p["instructor"]},88 V112 H{p["course"]} V90', 'b', True); d.text((p['instructor'] + p['course']) / 2, 126, 'not a superkey on the left', 'b', size=13)
table(d, 80, 165, ['instructor', 'course'], [], 85, 'piece 1', keys=('instructor',), rh=32); table(d, 310, 165, ['student', 'instructor'], [], 85, 'piece 2', keys=('student', 'instructor'), rh=32)
C.put('normalization', d, '3NF allows the amber arrow because it points at a prime attribute. BCNF does not, so the relation is split. The cost is that no single piece can check {student, course} → instructor any more.',
      before='## 3. Properties of a good decomposition')

d = D(620, 350, 'db-flow', 'Flowchart for finding the highest normal form.')
for i, (q, no) in enumerate((('All values atomic?', 'not even 1NF'), ('Any partial dependency?', '1NF only'), ('Any transitive dependency?', '2NF'), ('Any determinant not a superkey?', '3NF'))):
    y = 12 + i * 68
    d.cell(120, y, 270, 42, q, 'a'); d.line(390, y + 21, 458, y + 21, '', True); d.cell(460, y, 130, 42, no, 'b', size=14)
    d.text(424, y + 10, 'no' if i == 0 else 'yes', 'muted'); d.line(255, y + 42, 255, y + 66, '', True); d.text(272, y + 54, 'yes' if i == 0 else 'no', 'muted', 'start')
d.cell(120, 284, 270, 42, 'BCNF', 'c')
C.put('normalization', d, 'Ask the questions in order and stop at the first exit. "Partial" and "transitive" refer to dependencies of non-prime attributes on a candidate key.',
      before='## 3. Properties of a good decomposition')

d = D(640, 225, 'db-lossy', 'Splitting on B and joining back gives two spurious rows.')
table(d, 10, 60, ['A', 'B', 'C'], [(1, 'x', 'p'), (2, 'x', 'q')], 38, 'original')
table(d, 195, 25, ['A', 'B'], [(1, 'x'), (2, 'x')], 38, None); table(d, 195, 125, ['B', 'C'], [('x', 'p'), ('x', 'q')], 38, None)
d.line(128, 90, 191, 68, '', True); d.line(128, 115, 191, 160, '', True); d.text(155, 62, 'split', 'muted')
d.line(275, 68, 368, 95, '', True); d.line(275, 160, 368, 125, '', True); d.text(325, 62, 'join on B', 'muted')
table(d, 372, 40, ['A', 'B', 'C'], [(1, 'x', 'p'), (1, 'x', 'q'), (2, 'x', 'p'), (2, 'x', 'q')], 38, 'joined back', hl={(1, None): 'b', (2, None): 'b'})
d.text(498, 110, 'spurious rows', 'b', 'start'); d.text(498, 130, 'never in the original', 'muted', 'start', size=12)
C.put('normalization', d, 'A lossy split. B is not a key of either piece, so the join cannot tell which A belongs with which C and invents two rows.',
      before='**Dependency preservation.** Every FD can be checked')

d = D(620, 205, 'db-4nf', 'Karim table with every subject and language combination, split into two small tables.')
table(d, 20, 40, ['name', 'subject', 'language'], [('Karim', 'DBMS', 'Bangla'), ('Karim', 'DBMS', 'English'), ('Karim', 'OS', 'Bangla'), ('Karim', 'OS', 'English')], [65, 75, 82], '2 × 2 = 4 rows')
d.line(248, 110, 318, 110, '', True)
table(d, 325, 70, ['name', 'subject'], [('Karim', 'DBMS'), ('Karim', 'OS')], [60, 72], 'subjects', hl={(None, 1): 'a'}); table(d, 472, 70, ['name', 'language'], [('Karim', 'Bangla'), ('Karim', 'English')], [58, 78], 'languages', hl={(None, 1): 'c'})
C.put('normalization', d, 'Adding a third language would add two rows to the big table, one per subject, but only one row to the languages table.',
      before='**5NF** (project-join normal form)')

# ---------------------------------------------------------------- cheat sheet
d = D(620, 285, 'db-notation', 'ER notation at a glance.')
for i in range(8):
    x, y = 82 + (i % 4) * 152, 48 + (i // 4) * 140
    if i == 0: ent(d, x, y, 'Entity')
    if i == 1: ent(d, x, y, 'Weak', True, 84)
    if i == 2: rel(d, x, y, 'relates')
    if i == 3: rel(d, x, y, 'owner', True, 124, 72)
    if i == 4: att(d, x, y, 'key', 'key', 36)
    if i == 5: att(d, x, y, 'multi', 'multi', 40)
    if i == 6: att(d, x, y, 'derived', 'derived')
    if i == 7: link(d, (x - 55, y), (x + 55, y), True)
    d.text(x, y + 55, ('entity set', 'weak entity set', 'relationship', 'identifying relation', 'key attribute', 'multivalued', 'derived', 'total participation')[i], 'muted')
C.put('cheat-sheet', d, 'ER notation at a glance. Doubled shapes mean "weak" for entities and relationships, "many values" for ovals and "must take part" for lines.',
      before='- Double oval = multivalued, dashed oval = derived')

print(C.count, 'figures placed')
