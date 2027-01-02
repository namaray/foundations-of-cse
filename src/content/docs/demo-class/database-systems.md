---
title: "Database Management Systems: demo class prep"
description: "Demo classes and follow-up questions for Database Management Systems."
sidebar:
  label: "Database Management Systems"
  order: 6
tableOfContents:
  maxHeadingLevel: 2
---

11 topics you could be asked to teach, with the basics first. Open a topic to see a short class, what to put on the whiteboard, and follow-up questions with answers.

To practise, read the steps once, close the page, and teach the topic aloud. [How to run the session](/demo-class/)

## 1. Why we need a DBMS

**In one sentence:** A DBMS is software that stores data in one shared place and controls how programs read and change it.

<details class="demo-topic">
<summary>Class, whiteboard and questions<span class="sr-only">: Why we need a DBMS</span></summary>

### Your class

| Step | Say | Write or draw |
|---|---|---|
| 1. Hook | Your phone number is kept by admissions, by the exam office and by the library. You change it in one. What happens? | Three offices. Pause for an answer. |
| 2. Problem | Now there are two different numbers, and nobody knows which one is right. This is the trouble with separate files. | 3 copies → they disagree |
| 3. Define | A DBMS keeps one shared copy, and every office asks the DBMS. | one copy, many users |
| 4. Benefits | It also checks rules, controls who can see what, lets many people work together, and recovers after a crash. | Rules, Security, Sharing, Recovery |
| 5. Example | MySQL, PostgreSQL and Oracle are DBMSs. The data inside is the database. | DBMS = software, database = data |
| 6. Check | Is Microsoft Excel a DBMS? | Take answers. No. It stores tables, but has no real transactions, and only weak control of rules and many users. |

### Your whiteboard

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,694px)" class="dg" viewBox="0 0 620 235" role="img" aria-labelledby="db-files-t"><title id="db-files-t">Separate files copy the same data; a DBMS gives all programs one shared database.</title><defs><marker id="ah-db-files" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-db-files-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-db-files-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line" x1="114" y1="64" x2="158" y2="64" marker-end="url(#ah-db-files)"/><line class="dg-line" x1="434" y1="64" x2="466" y2="106" marker-end="url(#ah-db-files)"/><line class="dg-line" x1="114" y1="122" x2="158" y2="122" marker-end="url(#ah-db-files)"/><line class="dg-line" x1="434" y1="122" x2="466" y2="122" marker-end="url(#ah-db-files)"/><line class="dg-line" x1="114" y1="180" x2="158" y2="180" marker-end="url(#ah-db-files)"/><line class="dg-line" x1="434" y1="180" x2="466" y2="138" marker-end="url(#ah-db-files)"/><line class="dg-line" x1="530" y1="122" x2="550" y2="122" marker-end="url(#ah-db-files)"/><rect class="dg-cell-a" x="10" y="45" width="104" height="38" rx="5"/><text class="dg-t-a" x="62" y="64" text-anchor="middle" style="font-size:14px">Admissions</text><rect class="dg-cell-b" x="160" y="45" width="104" height="38" rx="5"/><text class="dg-t-b" x="212" y="64" text-anchor="middle" style="font-size:13px">Rina, CSE</text><rect class="dg-cell-a" x="330" y="45" width="104" height="38" rx="5"/><text class="dg-t-a" x="382" y="64" text-anchor="middle" style="font-size:14px">Admissions</text><rect class="dg-cell-a" x="10" y="103" width="104" height="38" rx="5"/><text class="dg-t-a" x="62" y="122" text-anchor="middle" style="font-size:14px">Exams</text><rect class="dg-cell-b" x="160" y="103" width="104" height="38" rx="5"/><text class="dg-t-b" x="212" y="122" text-anchor="middle" style="font-size:13px">Rina, CSE</text><rect class="dg-cell-a" x="330" y="103" width="104" height="38" rx="5"/><text class="dg-t-a" x="382" y="122" text-anchor="middle" style="font-size:14px">Exams</text><rect class="dg-cell-a" x="10" y="161" width="104" height="38" rx="5"/><text class="dg-t-a" x="62" y="180" text-anchor="middle" style="font-size:14px">Library</text><rect class="dg-cell-b" x="160" y="161" width="104" height="38" rx="5"/><text class="dg-t-b" x="212" y="180" text-anchor="middle" style="font-size:13px">Rina, CSE</text><rect class="dg-cell-a" x="330" y="161" width="104" height="38" rx="5"/><text class="dg-t-a" x="382" y="180" text-anchor="middle" style="font-size:14px">Library</text><rect class="dg-cell-c" x="468" y="84" width="62" height="76" rx="5"/><text class="dg-t-c" x="499" y="122" text-anchor="middle" style="font-size:14px">DBMS</text><path class="dg-cell-b" d="M552,91 v62 a30.0,9 0 0 0 60,0 v-62 a30.0,9 0 0 0 -60,0 a30.0,9 0 0 0 60,0"/><text class="dg-t-b" x="582" y="124" text-anchor="middle" style="font-size:13px">one</text><text class="dg-t-b" x="582" y="141" text-anchor="middle" style="font-size:13px">copy</text><text class="dg-t-strong" x="137" y="20" text-anchor="middle">Files: one per program</text><text class="dg-t-strong" x="470" y="20" text-anchor="middle">Shared database</text><text class="dg-t-muted" x="137" y="224" text-anchor="middle">3 copies that can disagree</text><text class="dg-t-muted" x="470" y="224" text-anchor="middle">1 copy, rules checked centrally</text></svg><figcaption>Separate files keep three copies that can disagree. A DBMS keeps one.</figcaption></figure>

```text
                    FILES              DBMS
copies of data      many               one, shared
wrong values        each program       rules checked
                    must check         in one place
many users          can overwrite      controlled
after a crash       may lose data      recovers
finding data        write a program    write a query
```

### Follow-up questions

**The basics**

1. **What is the difference between data and information?** Data is raw facts, such as 75. Information has meaning, such as "Rina got 75 in the final exam".
2. **What is the difference between a database and a DBMS?** The database is the stored data. The DBMS is the software that manages it.
3. **What is data redundancy?** The same data stored in several places. It wastes space and leads to copies that disagree.
4. **What does a database administrator do?** Designs the storage, gives permissions, makes backups, and keeps the system running fast.

**Going deeper**

5. **What are the three levels of a database?** Physical: how it is stored. Logical: which tables and relations exist. View: what each user sees.
6. **What is data independence?** Changing one level without changing the level above. For example, adding an index does not change any program.
7. **When would you not use a DBMS?** For a small program with one user and simple data, where the extra cost and set-up are not worth it.

**About teaching**

8. **How would you start this topic?** Use the university itself. Ask students where their name is stored, and count the copies.

**Common mistake:** calling MySQL "a database". MySQL is the DBMS, and your tables are the database.

Full lesson: [The ER Model](/database-systems/er-model/)

</details>

## 2. ER diagram

**In one sentence:** An ER diagram is a plan of a database that shows the things we store, their details, and how they are connected.

<details class="demo-topic">
<summary>Class, whiteboard and questions<span class="sr-only">: ER diagram</span></summary>

### Your class

| Step | Say | Write or draw |
|---|---|---|
| 1. Hook | Before building a house you draw a plan. What do you draw before building a database? | Title. Pause for an answer. |
| 2. Define | An ER diagram. E is for entity, a thing. R is for relationship, a connection. | rectangle, oval, diamond |
| 3. Entities | Student and Course are things, so they go in rectangles. | Two rectangles |
| 4. Attributes | A student has an ID and a name. These are attributes, in ovals. Underline the one that is unique. | Ovals, with sid underlined |
| 5. Relationship | A student enrols in a course. The verb goes in a diamond. Many students take many courses, so M to N. | The diamond with M and N |
| 6. Check | Where do we put the grade: on Student or on Course? | Take answers. On "enrols", because a grade belongs to one student in one course. |

### Your whiteboard

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,672px)" class="dg" viewBox="0 0 600 215" role="img" aria-labelledby="demo-er-t"><title id="demo-er-t">Student enrols in Course, many to many, with a grade on the relationship.</title><defs><marker id="ah-demo-er" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-demo-er-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-demo-er-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line" x1="120" y1="95" x2="65" y2="44"/><line class="dg-line" x1="120" y1="95" x2="175" y2="44"/><line class="dg-line" x1="480" y1="95" x2="425" y2="44"/><line class="dg-line" x1="480" y1="95" x2="535" y2="44"/><line class="dg-line" x1="180" y1="117" x2="236" y2="117"/><line class="dg-line" x1="364" y1="117" x2="420" y2="117"/><line class="dg-line" x1="300" y1="152" x2="300" y2="176"/><rect class="dg-cell-a" x="60" y="95" width="120" height="44" rx="5"/><text class="dg-t-a" x="120" y="117" text-anchor="middle">Student</text><ellipse class="dg-cell" cx="65" cy="28" rx="46" ry="19"/><text x="65" y="28" text-anchor="middle" style="font-size:14px"><tspan text-decoration="underline">sid</tspan></text><ellipse class="dg-cell" cx="175" cy="28" rx="46" ry="19"/><text x="175" y="28" text-anchor="middle" style="font-size:14px">name</text><rect class="dg-cell-a" x="420" y="95" width="120" height="44" rx="5"/><text class="dg-t-a" x="480" y="117" text-anchor="middle">Course</text><ellipse class="dg-cell" cx="425" cy="28" rx="46" ry="19"/><text x="425" y="28" text-anchor="middle" style="font-size:14px"><tspan text-decoration="underline">cid</tspan></text><ellipse class="dg-cell" cx="535" cy="28" rx="46" ry="19"/><text x="535" y="28" text-anchor="middle" style="font-size:14px">title</text><text class="dg-t-strong" x="206" y="103" text-anchor="middle">M</text><text class="dg-t-strong" x="394" y="103" text-anchor="middle">N</text><path class="dg-cell-b" d="M234,117 L300,82 L366,117 L300,152 Z"/><text class="dg-t-b" x="300" y="117" text-anchor="middle" style="font-size:14px">enrols</text><ellipse class="dg-cell" cx="300" cy="194" rx="46" ry="19"/><text x="300" y="194" text-anchor="middle" style="font-size:14px">grade</text></svg><figcaption>The grade sits on the relationship, because it belongs to one student in one course.</figcaption></figure>

```text
rectangle     entity           Student, Course
oval          attribute        name, title
underlined    key attribute    sid, cid
diamond       relationship     enrols

1 : 1    one department has one head
1 : N    one department has many teachers
M : N    many students take many courses
```

### Follow-up questions

**The basics**

1. **What are the types of attributes?** Simple, composite (a name made of first and last), multivalued (several phone numbers), and derived (age from date of birth).
2. **What is cardinality?** How many items on one side can be connected to one item on the other: 1:1, 1:N or M:N.
3. **What is a weak entity?** One that has no full key of its own and depends on another entity, such as a dependent of an employee. It is drawn with a double rectangle.
4. **What is total participation?** Every item must take part in the relationship. It is drawn with a double line.

**Going deeper**

5. **How do you turn an M:N relationship into tables?** Make a third table. Its key is both primary keys together, such as Enrolled(sid, cid, grade).
6. **How do you turn a 1:N relationship into tables?** Put the key of the "one" side into the table of the "many" side as a foreign key.
7. **What is specialization?** Dividing an entity into sub-types, such as Person into Student and Teacher. It is drawn with an ISA triangle.

**About teaching**

8. **How would you help students find the parts?** Give them a short paragraph. Nouns become entities or attributes, and verbs become relationships.

**Common mistake:** making an entity out of something that is only a detail. If it has only one value and no details of its own, it is an attribute.

Full lesson: [The ER Model](/database-systems/er-model/)

</details>

## 3. Keys

**In one sentence:** A key is a column, or a group of columns, that identifies each row of a table.

<details class="demo-topic">
<summary>Class, whiteboard and questions<span class="sr-only">: Keys</span></summary>

### Your class

| Step | Say | Write or draw |
|---|---|---|
| 1. Hook | There are three students named Rahim in this university. How does the office know which one is you? | Rahim, Rahim, Rahim. Pause for an answer. |
| 2. Define | By your student ID. A key identifies exactly one row. | key = unique for every row |
| 3. Super | Any set that is unique is a superkey. Even ID and name together. | {sid, name} ✓ unique |
| 4. Candidate | If nothing can be removed, it is a candidate key. ID alone is enough, and so is email. | {sid}, {email} |
| 5. Primary | We choose one candidate to be the primary key. It can never be empty. | Underline sid |
| 6. Foreign | In the Enrolled table, sid points back to Student. That is a foreign key. | An arrow from Enrolled.sid to Student.sid |
| 7. Check | Can I add an enrolment for student 999 if no such student exists? | Take answers. No. The foreign key rule stops it. |

### Your whiteboard

```text
Student                            Enrolled
sid    name    email               sid    cid    grade
101    Rina    rina@uni            101    C1     A
102    Rahim   rahim1@uni          101    C2     B+
103    Rahim   rahim2@uni          102    C1     A-
 ↑                                  ↑
 primary key  ←──────────────────  foreign key

superkey        unique                   {sid, name}
candidate key   unique, nothing extra    {sid}, {email}
primary key     the one we choose        {sid}
```

```sql
CREATE TABLE Student (
    sid   INT PRIMARY KEY,             -- unique, never NULL
    name  VARCHAR(50) NOT NULL,
    email VARCHAR(50) UNIQUE           -- another candidate key
);

CREATE TABLE Enrolled (
    sid   INT,
    cid   VARCHAR(10),
    grade VARCHAR(2),
    PRIMARY KEY (sid, cid),            -- two columns together
    FOREIGN KEY (sid) REFERENCES Student(sid)
);
```

### Follow-up questions

**The basics**

1. **What is the difference between a primary key and a unique key?** Both stop duplicates. A table has one primary key, which cannot be NULL. It can have many unique keys, and most systems allow NULL in them.
2. **What is a composite key?** A key made of two or more columns, such as (sid, cid) in Enrolled.
3. **Can a foreign key be NULL?** Yes, unless you forbid it. It means "not connected yet".
4. **Is every candidate key a superkey?** Yes. But a superkey with extra columns is not a candidate key.

**Going deeper**

5. **What happens to enrolments if a student is deleted?** It depends on the rule. By default the delete is refused. `ON DELETE CASCADE` deletes them too, and `ON DELETE SET NULL` empties the field.
6. **What is a surrogate key?** An invented number, such as an auto-increment ID, used when no natural column is a good key.
7. **Why not use the phone number as the primary key?** It can change, it can be shared, and some people have none. A good key is unique, stable and always present.

**About teaching**

8. **How would you check understanding?** Show a small table and ask which columns could be the key. Then add a row that breaks their answer.

**Common mistake:** deciding a key from the data you see today. Names may be different now, but tomorrow two people can share one.

Full lesson: [The Relational Model](/database-systems/relational-model/)

</details>

## 4. Normalization

**In one sentence:** Normalization splits a table into smaller ones so that each fact is stored only once.

<details class="demo-topic">
<summary>Class, whiteboard and questions<span class="sr-only">: Normalization</span></summary>

### Your class

| Step | Say | Write or draw |
|---|---|---|
| 1. Hook | In this table, the head of CSE is written three times. The head changes. How many rows must I update? | The big table. Pause for an answer. |
| 2. Problem | Three. If I miss one, the table says two different things. This is called an update anomaly. | Circle the repeated heads |
| 3. 1NF | First normal form: one value in each cell. No lists. | 1NF: one value per cell |
| 4. 2NF | Second: no column may depend on only part of a composite key. | 2NF: depends on the whole key |
| 5. 3NF | Third: no column may depend on another non-key column. Here the head depends on the department, not on the employee. | 3NF: depends on nothing but the key |
| 6. Fix | So split the table. Now the head of CSE is written once. | The two small tables |
| 7. Check | How do I get the head of Rina's department now? | Take answers. Join the two tables on dept. |

### Your whiteboard

```text
BEFORE   Employee
eid   name     dept   dept_head
1     Rina     CSE    Karim
2     Tanvir   CSE    Karim        ← repeated
3     Mitu     CSE    Karim        ← repeated
4     Arif     EEE    Sultana

eid → dept → dept_head      (through a non-key column)

AFTER (3NF)
Employee                    Department
eid   name     dept         dept   dept_head
1     Rina     CSE          CSE    Karim
2     Tanvir   CSE          EEE    Sultana
3     Mitu     CSE
4     Arif     EEE

"The key, the whole key, and nothing but the key."
```

### Follow-up questions

**The basics**

1. **Why do we normalize?** To avoid repeated data and the insert, update and delete anomalies it causes.
2. **What are the three anomalies?** Insert: you can't add a department without an employee. Update: you must change many rows. Delete: removing the last employee also loses the department.
3. **What is a partial dependency?** A non-key column that depends on only part of a composite key. 2NF removes it.
4. **What is a transitive dependency?** A non-key column that depends on another non-key column, such as eid → dept → dept_head. 3NF removes it.

**Going deeper**

5. **What is BCNF?** A stricter 3NF. For every non-trivial dependency X → Y, X must be a superkey.
6. **What is a lossless decomposition?** One where joining the small tables gives back exactly the original rows. The common column must be a key of at least one of the tables.
7. **Is more normalization always better?** No. More tables need more joins. Reporting systems often repeat some data on purpose to read faster. This is denormalization.

**About teaching**

8. **How would you teach it?** Never start with the definitions. Start with a bad table, let students find the problem, and then name the rule that fixes it.

**Common mistake:** saying a table is not in 2NF when its key is a single column. If it is in 1NF and no key has more than one column, it is already in 2NF.

Full lesson: [Normalization](/database-systems/normalization/)

</details>

## 5. SQL joins

**In one sentence:** A join combines rows from two tables using a column they share.

<details class="demo-topic">
<summary>Class, whiteboard and questions<span class="sr-only">: SQL joins</span></summary>

### Your class

| Step | Say | Write or draw |
|---|---|---|
| 1. Hook | One table has student names. Another has their courses. How do I print each name beside its course? | Two tables. Pause for an answer. |
| 2. Define | Both have sid. A join puts together the rows with the same sid. | match on sid |
| 3. Inner | Rina is 101, and 101 appears twice, so Rina gets two rows. Mitu has no course, so Mitu is missing. | The inner join result |
| 4. Left | But I want every student, even without a course. So I use a left join. Mitu appears with NULL. | Add the row Mitu, NULL |
| 5. Explain | Inner keeps only matches. Left keeps everything from the first table. | inner = matches, left = all of the left |
| 6. Check | How do I find students who take no course? | Take answers. Left join, then keep the rows where cid is NULL. |

### Your whiteboard

```text
Student            Enrolled
sid   name         sid   cid
101   Rina         101   C1
102   Tanvir       101   C2
103   Mitu         102   C1

INNER JOIN               LEFT JOIN
name     cid             name     cid
Rina     C1              Rina     C1
Rina     C2              Rina     C2
Tanvir   C1              Tanvir   C1
                         Mitu     NULL   ← kept
```

```sql
-- Only students who have a course
SELECT s.name, e.cid
FROM Student s
JOIN Enrolled e ON s.sid = e.sid;

-- Every student, with or without a course
SELECT s.name, e.cid
FROM Student s
LEFT JOIN Enrolled e ON s.sid = e.sid;
```

### Follow-up questions

**The basics**

1. **What are the types of join?** Inner, left outer, right outer, full outer, and cross join. A self join is a table joined with itself.
2. **What is a cross join?** Every row of one table with every row of the other. 3 rows and 4 rows give 12.
3. **What is the difference between an inner and an outer join?** An inner join drops rows without a match. An outer join keeps them and fills the missing columns with NULL.
4. **What is a self join used for?** To compare rows in the same table, such as each employee with their manager.

**Going deeper**

5. **How do you find students with no course?** `LEFT JOIN Enrolled e ON s.sid = e.sid WHERE e.sid IS NULL`.
6. **What is the difference between `ON` and `WHERE` in a left join?** `ON` decides what matches. `WHERE` filters afterwards, so a condition on the right table there can remove the unmatched rows again.
7. **How does the DBMS carry out a join?** With a nested loop, a sort-merge join or a hash join. The optimizer chooses, based on table sizes and indexes.

**About teaching**

8. **How would you draw it?** Draw lines between matching rows of the two tables. Each line becomes one row of the result.

**Common mistake:** forgetting the `ON` condition. Some systems then give every possible pair of rows.

Full lesson: [SQL](/database-systems/sql/)

</details>

## 6. GROUP BY and HAVING

**In one sentence:** GROUP BY collects rows into groups so you can calculate one result for each group, and HAVING filters those groups.

<details class="demo-topic">
<summary>Class, whiteboard and questions<span class="sr-only">: GROUP BY and HAVING</span></summary>

### Your class

| Step | Say | Write or draw |
|---|---|---|
| 1. Hook | I have the CGPA of every student. How do I find the average of each department? | The table. Pause for an answer. |
| 2. Define | Put the students in groups by department, then calculate one average per group. | GROUP BY dept |
| 3. Show | Three from CSE, two from BBA and one from EEE. Six rows become three rows. | Draw a circle around each group |
| 4. Filter | Now keep only departments with more than one student. That is a condition on a group, so we use HAVING. | `HAVING COUNT(*) > 1` |
| 5. Compare | WHERE removes rows before grouping. HAVING removes groups after it. | WHERE → GROUP BY → HAVING |
| 6. Check | I want only students above 3.0 in the average. WHERE or HAVING? | Take answers. WHERE, because it is about single rows. |

### Your whiteboard

```text
Student
name     dept   cgpa           after GROUP BY dept
Rina     CSE    3.8            dept   count   avg
Tanvir   CSE    3.6     →      CSE      3     3.6
Arif     CSE    3.4            BBA      2     3.4
Mitu     BBA    3.2            EEE      1     3.0   ← HAVING
Nila     BBA    3.6                                   removes it
Omar     EEE    3.0
```

```sql
SELECT   dept, COUNT(*) AS students, AVG(cgpa) AS average
FROM     Student
GROUP BY dept                 -- one row for each dept
HAVING   COUNT(*) > 1         -- keep only large groups
ORDER BY average DESC;
```

### Follow-up questions

**The basics**

1. **What is the difference between `WHERE` and `HAVING`?** `WHERE` filters rows before grouping. `HAVING` filters groups after grouping, and it can use `COUNT` or `AVG`.
2. **What are aggregate functions?** Functions that turn many values into one: `COUNT`, `SUM`, `AVG`, `MIN` and `MAX`.
3. **What is the difference between `COUNT(*)` and `COUNT(phone)`?** `COUNT(*)` counts all rows. `COUNT(phone)` counts only rows where phone is not NULL.
4. **In which order is a query carried out?** FROM, WHERE, GROUP BY, HAVING, SELECT, ORDER BY.

**Going deeper**

5. **Why can't I select `name` when grouping by `dept`?** A group has many names but gives only one row. Every selected column must be in `GROUP BY` or inside an aggregate.
6. **How does `AVG` treat NULL?** It ignores it. The average of 4, NULL and 2 is 3, not 2.
7. **How do you find the department with the highest average?** Sort by the average in descending order and take the first row, for example with `LIMIT 1`. Ties need a subquery.

**About teaching**

8. **How would you show it without a computer?** Ask students to stand in groups by home district. Each group then reports only one number.

**Common mistake:** writing `WHERE COUNT(*) > 1`. The groups do not exist yet at that point.

Full lesson: [SQL](/database-systems/sql/)

</details>

## 7. Transactions and ACID

**In one sentence:** A transaction is a group of steps that must all happen, or none of them.

<details class="demo-topic">
<summary>Class, whiteboard and questions<span class="sr-only">: Transactions and ACID</span></summary>

### Your class

| Step | Say | Write or draw |
|---|---|---|
| 1. Hook | I send you 500 taka. The money leaves my account, and then the power goes out. Where is the money? | A − 500, power cut, B + 500. Pause. |
| 2. Define | Lost, unless we treat both steps as one. That is a transaction: all or nothing. | all or nothing |
| 3. A and C | Atomicity: both steps or none. Consistency: the rules stay true, so here the total does not change. | A, C |
| 4. I and D | Isolation: two transfers at the same time don't disturb each other. Durability: once saved, it stays saved, even after a crash. | I, D |
| 5. Show | COMMIT saves everything. ROLLBACK cancels everything. | The SQL |
| 6. Check | Power fails just after COMMIT. Is the transfer lost? | Take answers. No. That is durability. |

### Your whiteboard

```text
A = 1000     B = 200          total 1200

1.  A = A − 500                A = 500
         ⚡ crash here?         → undo: A = 1000 again
2.  B = B + 500                B = 700
3.  COMMIT                     total 1200  ✓

A   Atomicity      all steps or none
C   Consistency    the rules stay true
I   Isolation      users don't disturb each other
D   Durability     saved means saved
```

```sql
BEGIN;
UPDATE Account SET balance = balance - 500 WHERE id = 'A';
UPDATE Account SET balance = balance + 500 WHERE id = 'B';
COMMIT;            -- or ROLLBACK to cancel both
```

### Follow-up questions

**The basics**

1. **What does ACID stand for?** Atomicity, Consistency, Isolation and Durability.
2. **What is the difference between `COMMIT` and `ROLLBACK`?** `COMMIT` makes the changes permanent. `ROLLBACK` cancels everything since the transaction began.
3. **What are the states of a transaction?** Active, partially committed, committed, failed and aborted.
4. **How does the system undo half a transaction?** It keeps a log of old and new values. After a crash, it uses the log to undo unfinished work.

**Going deeper**

5. **What is a dirty read?** Reading a value written by a transaction that has not committed yet. If that one is cancelled, you used a value that never really existed.
6. **What is a lost update?** Two transactions read the same value and both write. The second write destroys the first.
7. **What are the isolation levels?** Read uncommitted, read committed, repeatable read and serializable. Each one is stricter, and usually slower.
8. **What is a serializable schedule?** One where running transactions together gives the same result as running them one after another.

**About teaching**

9. **How would you make it memorable?** Act out the transfer with real notes, and stop halfway. Ask the class what the bank should do.

**Common mistake:** mixing up atomicity and isolation. Atomicity is about one transaction failing. Isolation is about several running together.

Full lesson: [Transactions](/database-systems/transactions/)

</details>

## 8. Locks and two-phase locking

**In one sentence:** A lock makes others wait while one transaction uses a piece of data, so that they don't spoil each other's work.

<details class="demo-topic">
<summary>Class, whiteboard and questions<span class="sr-only">: Locks and two-phase locking</span></summary>

### Your class

| Step | Say | Write or draw |
|---|---|---|
| 1. Hook | One seat is left on a bus. Two people press "Book" at the same second. Who gets it? | 1 seat, 2 people. Pause for an answer. |
| 2. Problem | Without control, both read "1 seat" and both get it. | Both read 1, both write 0 |
| 3. Define | So we lock it. The first one holds the lock, and the second waits. | lock → use → unlock |
| 4. Types | Many people can read together: shared lock. Only one can write: exclusive lock. | S = read, X = write |
| 5. Rule | Two-phase locking: first only collect locks, then only release. After the first release, no new locks. | growing, shrinking |
| 6. Check | T1 holds A and wants B. T2 holds B and wants A. What happens? | Take answers. Both wait for ever: a deadlock. |

### Your whiteboard

```text
                 another wants S     another wants X
held S (read)         yes                  no
held X (write)        no                   no

TWO-PHASE LOCKING

locks
held      ┌────┐
        ┌─┘    └─┐
      ┌─┘        └─┐
      growing   shrinking      → time
      (only lock) (only unlock)
```

### Follow-up questions

**The basics**

1. **What is the difference between a shared and an exclusive lock?** A shared lock is for reading, and many can hold it. An exclusive lock is for writing, and only one can hold it.
2. **Why do we need concurrency control?** To stop problems such as lost updates and dirty reads when transactions run together.
3. **What does two-phase locking guarantee?** That the result is the same as running the transactions one after another (conflict serializability).
4. **Does two-phase locking prevent deadlock?** No. Two transactions can still wait for each other.

**Going deeper**

5. **What is strict two-phase locking?** Exclusive locks are kept until commit or abort. So nobody can read uncommitted data.
6. **How does a DBMS handle a deadlock?** It looks for a cycle in the wait-for graph and cancels one transaction, which then starts again. Some systems use a timeout.
7. **What is the difference between optimistic and pessimistic control?** Pessimistic locks first, because it expects conflict. Optimistic works without locks and checks for conflict before committing.
8. **What is MVCC?** The DBMS keeps several versions of a row, so readers see an older version and don't have to wait for writers.

**About teaching**

9. **What everyday example would you use?** A changing room in a shop. You lock the door, use it, and unlock it. The next person waits.

**Common mistake:** thinking that locks alone are enough. If you unlock too early and then lock again, the result can still be wrong.

Full lesson: [Concurrency Control](/database-systems/concurrency-control/)

</details>

## 9. Indexing

**In one sentence:** An index is a sorted helper structure that lets the DBMS find rows without reading the whole table.

<details class="demo-topic">
<summary>Class, whiteboard and questions<span class="sr-only">: Indexing</span></summary>

### Your class

| Step | Say | Write or draw |
|---|---|---|
| 1. Hook | You want the page about "recursion" in a 900-page book. Do you turn every page? | Title. Pause for an answer. |
| 2. Define | No, you use the index at the back. A database index is the same idea. | index: key → where the row is |
| 3. Without | Without one, the DBMS reads every row. A million rows means a million checks. | full scan: O(n) |
| 4. With | With a B+ tree, it starts at the root and goes down. Three or four steps are usually enough. | root → middle → leaf |
| 5. Cost | But it is not free. It takes space, and every insert must update the index too. | faster reading, slower writing |
| 6. Check | Should we index a column that has only "yes" or "no"? | Take answers. Usually not. It would still return about half the table. |

### Your whiteboard

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,717px)" class="dg" viewBox="0 0 640 265" role="img" aria-labelledby="db-bptree-t"><title id="db-bptree-t">A B+ tree with linked leaves; a range search from 20 to 40 descends once and then walks along the leaves.</title><defs><marker id="ah-db-bptree" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-db-bptree-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-db-bptree-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line-a" x1="276" y1="45" x2="140" y2="88" marker-end="url(#ah-db-bptree-a)"/><line class="dg-line" x1="304" y1="45" x2="440" y2="88" marker-end="url(#ah-db-bptree)"/><line class="dg-line" x1="116" y1="120" x2="66" y2="168" marker-end="url(#ah-db-bptree)"/><line class="dg-line-a" x1="144" y1="120" x2="186" y2="168" marker-end="url(#ah-db-bptree-a)"/><line class="dg-line" x1="420" y1="120" x2="330" y2="168" marker-end="url(#ah-db-bptree)"/><line class="dg-line" x1="450" y1="120" x2="450" y2="168" marker-end="url(#ah-db-bptree)"/><line class="dg-line" x1="480" y1="120" x2="580" y2="168" marker-end="url(#ah-db-bptree)"/><line class="dg-line" x1="94" y1="185" x2="154" y2="185" marker-end="url(#ah-db-bptree)"/><line class="dg-line-b" x1="224" y1="185" x2="284" y2="185" marker-end="url(#ah-db-bptree-b)"/><line class="dg-line-b" x1="354" y1="185" x2="397" y2="185" marker-end="url(#ah-db-bptree-b)"/><line class="dg-line" x1="501" y1="185" x2="549" y2="185" marker-end="url(#ah-db-bptree)"/><rect class="dg-cell-a" x="273" y="15" width="34" height="30" rx="0"/><text class="dg-t-a" x="290" y="30" text-anchor="middle" style="font-size:14px">25</text><rect class="dg-cell-a" x="113" y="90" width="34" height="30" rx="0"/><text class="dg-t-a" x="130" y="105" text-anchor="middle" style="font-size:14px">15</text><rect class="dg-cell" x="416" y="90" width="34" height="30" rx="0"/><text x="433" y="105" text-anchor="middle" style="font-size:14px">35</text><rect class="dg-cell" x="450" y="90" width="34" height="30" rx="0"/><text x="467" y="105" text-anchor="middle" style="font-size:14px">50</text><rect class="dg-cell" x="26" y="170" width="34" height="30" rx="0"/><text x="43" y="185" text-anchor="middle" style="font-size:14px">5</text><rect class="dg-cell" x="60" y="170" width="34" height="30" rx="0"/><text x="77" y="185" text-anchor="middle" style="font-size:14px">10</text><rect class="dg-cell" x="156" y="170" width="34" height="30" rx="0"/><text x="173" y="185" text-anchor="middle" style="font-size:14px">15</text><rect class="dg-cell-c" x="190" y="170" width="34" height="30" rx="0"/><text class="dg-t-c" x="207" y="185" text-anchor="middle" style="font-size:14px">20</text><rect class="dg-cell-c" x="286" y="170" width="34" height="30" rx="0"/><text class="dg-t-c" x="303" y="185" text-anchor="middle" style="font-size:14px">25</text><rect class="dg-cell-c" x="320" y="170" width="34" height="30" rx="0"/><text class="dg-t-c" x="337" y="185" text-anchor="middle" style="font-size:14px">30</text><rect class="dg-cell-c" x="399" y="170" width="34" height="30" rx="0"/><text class="dg-t-c" x="416" y="185" text-anchor="middle" style="font-size:14px">35</text><rect class="dg-cell-c" x="433" y="170" width="34" height="30" rx="0"/><text class="dg-t-c" x="450" y="185" text-anchor="middle" style="font-size:14px">40</text><rect class="dg-cell" x="467" y="170" width="34" height="30" rx="0"/><text x="484" y="185" text-anchor="middle" style="font-size:14px">45</text><rect class="dg-cell" x="551" y="170" width="34" height="30" rx="0"/><text x="568" y="185" text-anchor="middle" style="font-size:14px">50</text><rect class="dg-cell" x="585" y="170" width="34" height="30" rx="0"/><text x="602" y="185" text-anchor="middle" style="font-size:14px">55</text><text class="dg-t-muted" x="25" y="30">root</text><text class="dg-t-muted" x="25" y="105">routing</text><text class="dg-t-muted" x="320" y="222" text-anchor="middle">leaves: all the records, linked in key order</text><text class="dg-t-strong" x="320" y="246" text-anchor="middle" style="font-size:14px">WHERE k BETWEEN 20 AND 40</text></svg><ul class="dg-legend"><li><span class="dg-swatch c"></span>keys in the range</li><li><span class="dg-swatch a"></span>search path</li></ul><figcaption>A search for 20 to 40 goes down once, then walks along the leaves.</figcaption></figure>

```sql
-- Without an index, this reads every row
SELECT * FROM Student WHERE email = 'rina@uni';

CREATE INDEX idx_email ON Student(email);

-- Now the same query goes down the tree instead
```

### Follow-up questions

**The basics**

1. **Why do databases use B+ trees and not binary search trees?** One node holds many keys and fits a disk block, so the tree is very short. Fewer levels mean fewer slow disk reads.
2. **What is the difference between a B-tree and a B+ tree?** In a B+ tree, all the records are in the leaves, and the leaves are linked. This makes range searches easy.
3. **What is the disadvantage of an index?** It takes extra space and slows down insert, update and delete.
4. **Which columns should you index?** Those often used in `WHERE`, `JOIN` and `ORDER BY`, and which have many different values.

**Going deeper**

5. **What is the difference between a clustered and a non-clustered index?** In a clustered index the rows themselves are stored in key order, so there can be only one. A non-clustered index is separate and points to the rows.
6. **What are dense and sparse indexes?** A dense index has an entry for every record. A sparse one has an entry for each block, and needs a sorted file.
7. **When is a hash index better?** For exact matches such as `id = 5`. It cannot help with ranges such as `id > 5`.
8. **Why might the DBMS ignore an index?** If the table is small, or the query returns many rows, reading everything is faster.

**About teaching**

9. **What would you bring to class?** A textbook. Ask one student to find a topic using the index, and another by turning pages.

**Common mistake:** adding an index to every column. Each one makes writing slower.

Full lesson: [Indexing](/database-systems/indexing/)

</details>

## 10. Relational algebra

**In one sentence:** Relational algebra is a small set of operations on tables, and every operation gives a new table.

<details class="demo-topic">
<summary>Class, whiteboard and questions<span class="sr-only">: Relational algebra</span></summary>

### Your class

| Step | Say | Write or draw |
|---|---|---|
| 1. Hook | From a table of all students, I want only the names of CSE students. What two things must I do? | The table. Pause for an answer. |
| 2. Define | First keep the right rows. Then keep the right column. These are the two basic operations. | σ = rows, π = columns |
| 3. Select | Sigma chooses rows by a condition. | `σ dept = 'CSE' (Student)` |
| 4. Project | Pi chooses columns. | π name (…) |
| 5. Combine | Each result is a table, so I can put one inside the other. Read it from the inside out. | The full expression |
| 6. Check | In which order do we work here? | Take answers. Select first. If we kept only names first, dept would be gone. |

### Your whiteboard

```text
Student                  σ dept='CSE'            π name
sid   name     dept      sid  name    dept       name
101   Rina     CSE       101  Rina    CSE        Rina
102   Tanvir   EEE   →   103  Mitu    CSE    →   Mitu
103   Mitu     CSE

π name ( σ dept = 'CSE' (Student) )

σ   select     rows            ∪   union
π   project    columns         −   difference
⋈   join       match rows      ×   every pair
```

```sql
-- The same thing in SQL
SELECT DISTINCT name
FROM   Student
WHERE  dept = 'CSE';
```

### Follow-up questions

**The basics**

1. **What is the difference between selection and projection?** Selection (σ) keeps some rows. Projection (π) keeps some columns.
2. **What are the basic operations?** Select, project, union, set difference, Cartesian product and rename.
3. **Is `SELECT` in SQL the same as σ?** No. SQL's `SELECT` chooses columns, like π. The `WHERE` part is like σ.
4. **How is a join built from basic operations?** A Cartesian product followed by a selection on the matching columns.

**Going deeper**

5. **Why does the SQL need `DISTINCT`?** Relational algebra works on sets, so duplicates disappear. SQL keeps duplicates unless you remove them.
6. **Why do databases need relational algebra at all?** The DBMS turns SQL into these operations, then changes their order to run faster, for example by selecting before joining.
7. **What is division used for?** Questions with "all", such as "students who took **all** the required courses".
8. **What is the difference between algebra and calculus here?** Algebra says how to get the result, step by step. Relational calculus says only what result you want.

**About teaching**

9. **How would you help students remember the symbols?** **S**igma is for **s**electing rows, and **P**i is for **p**rojecting columns.

**Common mistake:** projecting too early. If you remove a column, you can no longer use it in a condition.

Full lesson: [Relational Algebra](/database-systems/relational-algebra/)

</details>

## 11. SQL and NoSQL

**In one sentence:** SQL databases store data in fixed tables with strict rules; NoSQL databases use flexible forms that spread easily over many servers.

<details class="demo-topic">
<summary>Class, whiteboard and questions<span class="sr-only">: SQL and NoSQL</span></summary>

### Your class

| Step | Say | Write or draw |
|---|---|---|
| 1. Hook | A bank and a social media app both store data. Do they need the same kind of database? | Bank, Social media. Pause for an answer. |
| 2. Define | A bank needs every number to be exactly right. Social media needs to handle millions of different posts quickly. | correct, flexible |
| 3. SQL | SQL: tables with fixed columns, joins, and strong transactions. | The Student table |
| 4. NoSQL | NoSQL: for example a document. Rina can have two courses inside it, and another student can have different fields. | The document |
| 5. Compare | SQL usually grows by buying a bigger server. NoSQL is designed to add more servers. | bigger server, more servers |
| 6. Check | For an online shop: which one for payments, and which for product pages? | Take answers. Payments in SQL. Product pages could be in NoSQL. Many companies use both. |

### Your whiteboard

```text
SQL: fixed table                 NoSQL: document

sid   name   dept                {
101   Rina   CSE                   "name": "Rina",
                                   "dept": "CSE",
                                   "courses": ["C1", "C2"]
                                 }

              SQL                    NoSQL
structure     fixed columns          flexible
relations     joins                  data kept together
growth        bigger server          more servers
strong at     correctness            scale, changing data
examples      MySQL, PostgreSQL      MongoDB, Redis, Cassandra
```

### Follow-up questions

**The basics**

1. **What does NoSQL mean?** Usually "not only SQL". It is a family of databases that do not use the traditional table model.
2. **What are the four types of NoSQL?** Key-value (Redis), document (MongoDB), column-family (Cassandra), and graph (Neo4j).
3. **When would you choose SQL?** When data is well structured and correctness matters, such as banking, accounts and student results.
4. **When would you choose NoSQL?** When data is very large, changes shape often, or must be spread over many servers.

**Going deeper**

5. **What is the CAP theorem?** When the network between servers breaks, a distributed system must choose between always giving the latest data and always answering.
6. **What is the difference between ACID and BASE?** ACID keeps data strictly correct at all times. BASE accepts that copies may differ for a short time and become equal later.
7. **What is sharding?** Splitting the rows across several servers, for example by user ID. Each server holds only a part.
8. **Can NoSQL databases have transactions?** Some can. MongoDB, for example, supports transactions over several documents. So the difference is smaller than it once was.

**About teaching**

9. **How would you keep this balanced?** Give four real cases and let students argue for a side. There is often more than one good answer.

**Common mistake:** saying NoSQL is always faster, or that it replaces SQL. They solve different problems.

Full lesson: [NoSQL](/database-systems/nosql/)

</details>
