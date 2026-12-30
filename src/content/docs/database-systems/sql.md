---
title: SQL
description: Creating tables with constraints, inserting, updating and deleting, SELECT with joins, aggregation with GROUP BY and HAVING, subqueries, set operations, NULL handling, views, and the order SQL clauses are evaluated in.
sidebar:
  label: "4. SQL"
  order: 4
lesson:
  module: Query languages
  prerequisites:
    - label: Relational algebra
      link: /database-systems/relational-algebra/
  outcomes:
    - Create tables with primary keys, foreign keys and checks
    - Write queries with joins, GROUP BY, HAVING and subqueries
    - Explain how NULL behaves in comparisons and aggregates
    - Use views to simplify queries and restrict access
  keyIdea: >-
    SQL is **declarative**: you say what you want, and the optimizer decides how. A query is evaluated in the order **FROM → WHERE → GROUP BY → HAVING → SELECT → ORDER BY**, which explains most of the rules about what can go where.
---

## 1. Creating tables (DDL)

```sql
CREATE TABLE Student (
    sid   INT PRIMARY KEY,
    name  VARCHAR(50) NOT NULL,
    dept  VARCHAR(10),
    cgpa  DECIMAL(3, 2) CHECK (cgpa BETWEEN 0 AND 4)
);

CREATE TABLE Enrolled (
    sid    INT,
    cid    VARCHAR(10),
    grade  CHAR(2),
    PRIMARY KEY (sid, cid),
    FOREIGN KEY (sid) REFERENCES Student(sid) ON DELETE CASCADE,
    FOREIGN KEY (cid) REFERENCES Course(cid)
);
```

Other DDL: `ALTER TABLE Student ADD email VARCHAR(100);` and `DROP TABLE Student;`. Constraints include `NOT NULL`, `UNIQUE`, `PRIMARY KEY`, `FOREIGN KEY`, `CHECK` and `DEFAULT`.

## 2. Changing data (DML)

```sql
INSERT INTO Student VALUES (101, 'Rina', 'CSE', 3.75);
UPDATE Student SET cgpa = 3.80 WHERE sid = 101;
DELETE FROM Student WHERE dept = 'EEE';
```

A `DELETE` or `UPDATE` without a `WHERE` clause affects **every** row.

## 3. Basic queries

```sql
SELECT name, cgpa
FROM Student
WHERE dept = 'CSE' AND cgpa > 3.5
ORDER BY cgpa DESC;
```

- `SELECT DISTINCT dept FROM Student;` removes duplicates. Plain SQL keeps them, unlike relational algebra.
- Pattern matching: `WHERE name LIKE 'R%'` (`%` matches any string, `_` exactly one character).
- Ranges and lists: `cgpa BETWEEN 3 AND 4`, `dept IN ('CSE', 'EEE')`.

## 4. Joins

```sql
-- inner join: students with their enrolments
SELECT S.name, E.cid, E.grade
FROM Student S
JOIN Enrolled E ON S.sid = E.sid;

-- left join: every student, even those with no enrolments
SELECT S.name, E.cid
FROM Student S
LEFT JOIN Enrolled E ON S.sid = E.sid;
```

`NATURAL JOIN` joins on all same-named columns; it is convenient but fragile if columns are added later.

## 5. Aggregation

Aggregate functions: `COUNT`, `SUM`, `AVG`, `MIN`, `MAX`.

```sql
-- average CGPA per department, only departments with more than 50 students
SELECT dept, AVG(cgpa) AS avg_cgpa, COUNT(*) AS students
FROM Student
GROUP BY dept
HAVING COUNT(*) > 50
ORDER BY avg_cgpa DESC;
```

- **`WHERE`** filters **rows** before grouping. **`HAVING`** filters **groups** after aggregation.
- Every column in `SELECT` must either be in `GROUP BY` or inside an aggregate.

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,717px)" class="dg" viewBox="0 0 640 240" role="img" aria-labelledby="db-group-t"><title id="db-group-t">Six rows form three groups by department; HAVING removes the group with one row.</title><defs><marker id="ah-db-group" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-db-group-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-db-group-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><path class="dg-line" d="M138,68 h6 V142 h-6"/><line class="dg-line" x1="146" y1="105" x2="213" y2="105" marker-end="url(#ah-db-group)"/><path class="dg-line" d="M138,152 h6 V170 h-6"/><line class="dg-line" x1="146" y1="161" x2="213" y2="133" marker-end="url(#ah-db-group)"/><path class="dg-line" d="M138,180 h6 V226 h-6"/><line class="dg-line" x1="146" y1="203" x2="213" y2="161" marker-end="url(#ah-db-group)"/><line class="dg-line" x1="384" y1="119" x2="468" y2="119" marker-end="url(#ah-db-group)"/><text class="dg-t-strong" x="10" y="22" style="font-size:14px">Student</text><rect class="dg-cell-head" x="10" y="35" width="62" height="28" rx="0"/><text class="dg-t-strong" x="41" y="49" text-anchor="middle" style="font-size:13px">dept</text><rect class="dg-cell-head" x="72" y="35" width="62" height="28" rx="0"/><text class="dg-t-strong" x="103" y="49" text-anchor="middle" style="font-size:13px">cgpa</text><rect class="dg-cell" x="10" y="147" width="62" height="28" rx="0"/><text x="41" y="161" text-anchor="middle" style="font-size:13px">EEE</text><rect class="dg-cell" x="72" y="147" width="62" height="28" rx="0"/><text x="103" y="161" text-anchor="middle" style="font-size:13px">3.0</text><rect class="dg-cell-a" x="10" y="63" width="62" height="28" rx="0"/><text class="dg-t-a" x="41" y="77" text-anchor="middle" style="font-size:13px">CSE</text><rect class="dg-cell-a" x="72" y="63" width="62" height="28" rx="0"/><text class="dg-t-a" x="103" y="77" text-anchor="middle" style="font-size:13px">3.8</text><rect class="dg-cell-a" x="10" y="91" width="62" height="28" rx="0"/><text class="dg-t-a" x="41" y="105" text-anchor="middle" style="font-size:13px">CSE</text><rect class="dg-cell-a" x="72" y="91" width="62" height="28" rx="0"/><text class="dg-t-a" x="103" y="105" text-anchor="middle" style="font-size:13px">3.6</text><rect class="dg-cell-a" x="10" y="119" width="62" height="28" rx="0"/><text class="dg-t-a" x="41" y="133" text-anchor="middle" style="font-size:13px">CSE</text><rect class="dg-cell-a" x="72" y="119" width="62" height="28" rx="0"/><text class="dg-t-a" x="103" y="133" text-anchor="middle" style="font-size:13px">3.4</text><rect class="dg-cell-c" x="10" y="175" width="62" height="28" rx="0"/><text class="dg-t-c" x="41" y="189" text-anchor="middle" style="font-size:13px">BBA</text><rect class="dg-cell-c" x="72" y="175" width="62" height="28" rx="0"/><text class="dg-t-c" x="103" y="189" text-anchor="middle" style="font-size:13px">3.2</text><rect class="dg-cell-c" x="10" y="203" width="62" height="28" rx="0"/><text class="dg-t-c" x="41" y="217" text-anchor="middle" style="font-size:13px">BBA</text><rect class="dg-cell-c" x="72" y="203" width="62" height="28" rx="0"/><text class="dg-t-c" x="103" y="217" text-anchor="middle" style="font-size:13px">3.6</text><text class="dg-t-strong" x="215" y="50" style="font-size:14px">after GROUP BY</text><rect class="dg-cell-head" x="215" y="63" width="55" height="28" rx="0"/><text class="dg-t-strong" x="242.5" y="77" text-anchor="middle" style="font-size:13px">dept</text><rect class="dg-cell-head" x="270" y="63" width="50" height="28" rx="0"/><text class="dg-t-strong" x="295" y="77" text-anchor="middle" style="font-size:13px">AVG</text><rect class="dg-cell-head" x="320" y="63" width="62" height="28" rx="0"/><text class="dg-t-strong" x="351" y="77" text-anchor="middle" style="font-size:13px">COUNT</text><rect class="dg-cell-a" x="215" y="91" width="55" height="28" rx="0"/><text class="dg-t-a" x="242.5" y="105" text-anchor="middle" style="font-size:13px">CSE</text><rect class="dg-cell-a" x="270" y="91" width="50" height="28" rx="0"/><text class="dg-t-a" x="295" y="105" text-anchor="middle" style="font-size:13px">3.6</text><rect class="dg-cell-a" x="320" y="91" width="62" height="28" rx="0"/><text class="dg-t-a" x="351" y="105" text-anchor="middle" style="font-size:13px">3</text><rect class="dg-cell-dim" x="215" y="119" width="55" height="28" rx="0"/><text x="242.5" y="133" text-anchor="middle" style="font-size:13px">EEE</text><rect class="dg-cell-dim" x="270" y="119" width="50" height="28" rx="0"/><text x="295" y="133" text-anchor="middle" style="font-size:13px">3.0</text><rect class="dg-cell-dim" x="320" y="119" width="62" height="28" rx="0"/><text x="351" y="133" text-anchor="middle" style="font-size:13px">1</text><rect class="dg-cell-c" x="215" y="147" width="55" height="28" rx="0"/><text class="dg-t-c" x="242.5" y="161" text-anchor="middle" style="font-size:13px">BBA</text><rect class="dg-cell-c" x="270" y="147" width="50" height="28" rx="0"/><text class="dg-t-c" x="295" y="161" text-anchor="middle" style="font-size:13px">3.4</text><rect class="dg-cell-c" x="320" y="147" width="62" height="28" rx="0"/><text class="dg-t-c" x="351" y="161" text-anchor="middle" style="font-size:13px">2</text><text class="dg-t-strong" x="470" y="64" style="font-size:14px">after HAVING</text><rect class="dg-cell-head" x="470" y="77" width="55" height="28" rx="0"/><text class="dg-t-strong" x="497.5" y="91" text-anchor="middle" style="font-size:13px">dept</text><rect class="dg-cell-head" x="525" y="77" width="50" height="28" rx="0"/><text class="dg-t-strong" x="550" y="91" text-anchor="middle" style="font-size:13px">AVG</text><rect class="dg-cell-head" x="575" y="77" width="62" height="28" rx="0"/><text class="dg-t-strong" x="606" y="91" text-anchor="middle" style="font-size:13px">COUNT</text><rect class="dg-cell-a" x="470" y="105" width="55" height="28" rx="0"/><text class="dg-t-a" x="497.5" y="119" text-anchor="middle" style="font-size:13px">CSE</text><rect class="dg-cell-a" x="525" y="105" width="50" height="28" rx="0"/><text class="dg-t-a" x="550" y="119" text-anchor="middle" style="font-size:13px">3.6</text><rect class="dg-cell-a" x="575" y="105" width="62" height="28" rx="0"/><text class="dg-t-a" x="606" y="119" text-anchor="middle" style="font-size:13px">3</text><rect class="dg-cell-c" x="470" y="133" width="55" height="28" rx="0"/><text class="dg-t-c" x="497.5" y="147" text-anchor="middle" style="font-size:13px">BBA</text><rect class="dg-cell-c" x="525" y="133" width="50" height="28" rx="0"/><text class="dg-t-c" x="550" y="147" text-anchor="middle" style="font-size:13px">3.4</text><rect class="dg-cell-c" x="575" y="133" width="62" height="28" rx="0"/><text class="dg-t-c" x="606" y="147" text-anchor="middle" style="font-size:13px">2</text><text class="dg-t-muted" x="425" y="200" text-anchor="middle">HAVING COUNT(*) &gt; 1</text><text class="dg-t-muted" x="425" y="219" text-anchor="middle">drops EEE</text></svg><figcaption>GROUP BY dept squeezes each group into one row. That is why every selected column must be the grouping column or an aggregate: one output row cannot show three different names.</figcaption></figure>

### Evaluation order

| Order | Clause | Does |
|---|---|---|
| 1 | `FROM` / `JOIN` | Build the combined rows |
| 2 | `WHERE` | Filter rows |
| 3 | `GROUP BY` | Form groups |
| 4 | `HAVING` | Filter groups |
| 5 | `SELECT` | Compute output columns |
| 6 | `DISTINCT` | Remove duplicates |
| 7 | `ORDER BY` | Sort |
| 8 | `LIMIT` / `FETCH` | Take the first rows |

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,694px)" class="dg" viewBox="0 0 620 195" role="img" aria-labelledby="db-order-t"><title id="db-order-t">SQL evaluation order from FROM to LIMIT.</title><defs><marker id="ah-db-order" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-db-order-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-db-order-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line" x1="133" y1="35" x2="165" y2="35" marker-end="url(#ah-db-order)"/><line class="dg-line" x1="285" y1="35" x2="317" y2="35" marker-end="url(#ah-db-order)"/><line class="dg-line" x1="437" y1="35" x2="469" y2="35" marker-end="url(#ah-db-order)"/><line class="dg-line" x1="133" y1="133" x2="165" y2="133" marker-end="url(#ah-db-order)"/><line class="dg-line" x1="285" y1="133" x2="317" y2="133" marker-end="url(#ah-db-order)"/><line class="dg-line" x1="437" y1="133" x2="469" y2="133" marker-end="url(#ah-db-order)"/><path class="dg-line" d="M590,35 h16 v55 h-601 v43 h8" marker-end="url(#ah-db-order)"/><rect class="dg-cell-a" x="15" y="15" width="118" height="40" rx="5"/><text class="dg-t-a" x="74" y="35" text-anchor="middle" style="font-size:14px">1. FROM</text><text class="dg-t-muted" x="74" y="71" text-anchor="middle" style="font-size:12.5px">build rows</text><rect class="dg-cell-a" x="167" y="15" width="118" height="40" rx="5"/><text class="dg-t-a" x="226" y="35" text-anchor="middle" style="font-size:14px">2. WHERE</text><text class="dg-t-muted" x="226" y="71" text-anchor="middle" style="font-size:12.5px">filter rows</text><rect class="dg-cell-b" x="319" y="15" width="118" height="40" rx="5"/><text class="dg-t-b" x="378" y="35" text-anchor="middle" style="font-size:14px">3. GROUP BY</text><text class="dg-t-muted" x="378" y="71" text-anchor="middle" style="font-size:12.5px">form groups</text><rect class="dg-cell-b" x="471" y="15" width="118" height="40" rx="5"/><text class="dg-t-b" x="530" y="35" text-anchor="middle" style="font-size:14px">4. HAVING</text><text class="dg-t-muted" x="530" y="71" text-anchor="middle" style="font-size:12.5px">filter groups</text><rect class="dg-cell-c" x="15" y="113" width="118" height="40" rx="5"/><text class="dg-t-c" x="74" y="133" text-anchor="middle" style="font-size:14px">5. SELECT</text><text class="dg-t-muted" x="74" y="169" text-anchor="middle" style="font-size:12.5px">compute columns</text><rect class="dg-cell-c" x="167" y="113" width="118" height="40" rx="5"/><text class="dg-t-c" x="226" y="133" text-anchor="middle" style="font-size:14px">6. DISTINCT</text><text class="dg-t-muted" x="226" y="169" text-anchor="middle" style="font-size:12.5px">drop duplicates</text><rect class="dg-cell-c" x="319" y="113" width="118" height="40" rx="5"/><text class="dg-t-c" x="378" y="133" text-anchor="middle" style="font-size:14px">7. ORDER BY</text><text class="dg-t-muted" x="378" y="169" text-anchor="middle" style="font-size:12.5px">sort</text><rect class="dg-cell-c" x="471" y="113" width="118" height="40" rx="5"/><text class="dg-t-c" x="530" y="133" text-anchor="middle" style="font-size:14px">8. LIMIT</text><text class="dg-t-muted" x="530" y="169" text-anchor="middle" style="font-size:12.5px">take the first few</text></svg><ul class="dg-legend"><li><span class="dg-swatch a"></span>works on rows</li><li><span class="dg-swatch b"></span>works on groups</li><li><span class="dg-swatch c"></span>builds the output</li></ul><figcaption>You write SELECT first, but it runs fifth. Anything created in a later step, such as an aggregate or an alias, does not exist yet in an earlier one.</figcaption></figure>

That is why `WHERE AVG(cgpa) > 3` is an error (aggregates don't exist yet at step 2), and why a column alias from `SELECT` cannot be used in `WHERE`.

## 6. Subqueries

```sql
-- students with above-average CGPA (scalar subquery)
SELECT name FROM Student
WHERE cgpa > (SELECT AVG(cgpa) FROM Student);

-- students enrolled in CSE-2213 (IN)
SELECT name FROM Student
WHERE sid IN (SELECT sid FROM Enrolled WHERE cid = 'CSE-2213');

-- students enrolled in nothing (NOT EXISTS, correlated)
SELECT name FROM Student S
WHERE NOT EXISTS (SELECT * FROM Enrolled E WHERE E.sid = S.sid);

-- highest CGPA in each department (correlated)
SELECT name, dept, cgpa FROM Student S
WHERE cgpa = (SELECT MAX(cgpa) FROM Student T WHERE T.dept = S.dept);
```

A **correlated** subquery refers to the outer query (here `S.sid`, `S.dept`), so conceptually it runs once per outer row.

**Comparisons with sets:** `> ALL (subquery)` means greater than every value; `> ANY (subquery)` (or `SOME`) means greater than at least one.

**"For all" in SQL** (relational division) uses a double `NOT EXISTS`: students for whom there is no CSE course they have not taken.

```sql
SELECT S.name FROM Student S
WHERE NOT EXISTS (
    SELECT * FROM Course C
    WHERE C.dept = 'CSE'
      AND NOT EXISTS (SELECT * FROM Enrolled E
                      WHERE E.sid = S.sid AND E.cid = C.cid));
```

## 7. Set operations

`UNION`, `INTERSECT` and `EXCEPT` (`MINUS` in Oracle) remove duplicates; `UNION ALL` keeps them.

```sql
SELECT sid FROM Enrolled WHERE cid = 'C1'
INTERSECT
SELECT sid FROM Enrolled WHERE cid = 'C2';
```

## 8. NULL

`NULL` means unknown or missing. SQL uses **three-valued logic**: TRUE, FALSE and UNKNOWN.

- Any comparison with NULL is UNKNOWN: `NULL = NULL` is not TRUE. Use `IS NULL` and `IS NOT NULL`.
- `WHERE` keeps only rows where the condition is TRUE, so UNKNOWN rows are dropped.
<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,672px)" class="dg" viewBox="0 0 600 180" role="img" aria-labelledby="db-null-t"><title id="db-null-t">WHERE cgpa &gt; 3.5 is true, false and unknown for three rows; only the true row is kept.</title><defs><marker id="ah-db-null" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-db-null-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-db-null-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line" x1="170" y1="88" x2="288" y2="88" marker-end="url(#ah-db-null)"/><line class="dg-line" x1="390" y1="88" x2="448" y2="88" marker-end="url(#ah-db-null)"/><line class="dg-line" x1="170" y1="120" x2="288" y2="120" marker-end="url(#ah-db-null)"/><line class="dg-line" x1="390" y1="120" x2="448" y2="120" marker-end="url(#ah-db-null)"/><line class="dg-line" x1="170" y1="152" x2="288" y2="152" marker-end="url(#ah-db-null)"/><line class="dg-line" x1="390" y1="152" x2="448" y2="152" marker-end="url(#ah-db-null)"/><text class="dg-t-strong" x="20" y="27" style="font-size:14px">Student</text><rect class="dg-cell-head" x="20" y="40" width="80" height="32" rx="0"/><text class="dg-t-strong" x="60" y="56" text-anchor="middle" style="font-size:13px">name</text><rect class="dg-cell-head" x="100" y="40" width="70" height="32" rx="0"/><text class="dg-t-strong" x="135" y="56" text-anchor="middle" style="font-size:13px">cgpa</text><rect class="dg-cell" x="20" y="72" width="80" height="32" rx="0"/><text x="60" y="88" text-anchor="middle" style="font-size:13px">Rina</text><rect class="dg-cell" x="100" y="72" width="70" height="32" rx="0"/><text x="135" y="88" text-anchor="middle" style="font-size:13px">3.8</text><rect class="dg-cell" x="20" y="104" width="80" height="32" rx="0"/><text x="60" y="120" text-anchor="middle" style="font-size:13px">Tanvir</text><rect class="dg-cell" x="100" y="104" width="70" height="32" rx="0"/><text x="135" y="120" text-anchor="middle" style="font-size:13px">3.1</text><rect class="dg-cell" x="20" y="136" width="80" height="32" rx="0"/><text x="60" y="152" text-anchor="middle" style="font-size:13px">Mitu</text><rect class="dg-cell-b" x="100" y="136" width="70" height="32" rx="0"/><text class="dg-t-b" x="135" y="152" text-anchor="middle" style="font-size:13px">NULL</text><rect class="dg-cell-c" x="290" y="75" width="100" height="26" rx="5"/><text class="dg-t-c" x="340" y="88" text-anchor="middle" style="font-size:13px">TRUE</text><text class="dg-t-c" x="456" y="88">kept</text><rect class="dg-cell-dim" x="290" y="107" width="100" height="26" rx="5"/><text x="340" y="120" text-anchor="middle" style="font-size:13px">FALSE</text><text class="dg-t-muted" x="456" y="120">dropped</text><rect class="dg-cell-b" x="290" y="139" width="100" height="26" rx="5"/><text class="dg-t-b" x="340" y="152" text-anchor="middle" style="font-size:13px">UNKNOWN</text><text class="dg-t-muted" x="456" y="152">dropped</text><text class="dg-t-strong" x="228" y="28" text-anchor="middle">cgpa &gt; 3.5</text></svg><figcaption>Mitu&#x27;s row is not false, but it is not true either, so WHERE drops it. The condition NOT (cgpa &gt; 3.5) would drop it as well.</figcaption></figure>

- Aggregates **ignore** NULLs, except `COUNT(*)`, which counts rows. So `COUNT(grade)` can be smaller than `COUNT(*)`.
- `NOT IN` with a subquery that returns a NULL returns no rows. Prefer `NOT EXISTS`.

## 9. Views

A **view** is a saved query that behaves like a table:

```sql
CREATE VIEW CSE_Toppers AS
SELECT sid, name, cgpa FROM Student
WHERE dept = 'CSE' AND cgpa >= 3.75;

SELECT * FROM CSE_Toppers;
```

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,694px)" class="dg" viewBox="0 0 620 200" role="img" aria-labelledby="db-view-t"><title id="db-view-t">The view CSE_Toppers shows some rows and columns of Student.</title><defs><marker id="ah-db-view" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-db-view-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-db-view-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line-a" x1="273" y1="110" x2="413" y2="110" marker-end="url(#ah-db-view-a)"/><text class="dg-t-strong" x="15" y="27" style="font-size:14px">Student (stored)</text><rect class="dg-cell-head" x="15" y="40" width="64" height="28" rx="0"/><text class="dg-t-strong" x="47" y="54" text-anchor="middle" style="font-size:13px">sid</text><rect class="dg-cell-head" x="79" y="40" width="64" height="28" rx="0"/><text class="dg-t-strong" x="111" y="54" text-anchor="middle" style="font-size:13px">name</text><rect class="dg-cell-head" x="143" y="40" width="64" height="28" rx="0"/><text class="dg-t-strong" x="175" y="54" text-anchor="middle" style="font-size:13px">dept</text><rect class="dg-cell-head" x="207" y="40" width="64" height="28" rx="0"/><text class="dg-t-strong" x="239" y="54" text-anchor="middle" style="font-size:13px">cgpa</text><rect class="dg-cell" x="143" y="68" width="64" height="28" rx="0"/><text x="175" y="82" text-anchor="middle" style="font-size:13px">CSE</text><rect class="dg-cell" x="15" y="96" width="64" height="28" rx="0"/><text x="47" y="110" text-anchor="middle" style="font-size:13px">102</text><rect class="dg-cell" x="79" y="96" width="64" height="28" rx="0"/><text x="111" y="110" text-anchor="middle" style="font-size:13px">Tanvir</text><rect class="dg-cell" x="143" y="96" width="64" height="28" rx="0"/><text x="175" y="110" text-anchor="middle" style="font-size:13px">EEE</text><rect class="dg-cell" x="207" y="96" width="64" height="28" rx="0"/><text x="239" y="110" text-anchor="middle" style="font-size:13px">3.40</text><rect class="dg-cell" x="143" y="124" width="64" height="28" rx="0"/><text x="175" y="138" text-anchor="middle" style="font-size:13px">CSE</text><rect class="dg-cell" x="15" y="152" width="64" height="28" rx="0"/><text x="47" y="166" text-anchor="middle" style="font-size:13px">104</text><rect class="dg-cell" x="79" y="152" width="64" height="28" rx="0"/><text x="111" y="166" text-anchor="middle" style="font-size:13px">Arif</text><rect class="dg-cell" x="143" y="152" width="64" height="28" rx="0"/><text x="175" y="166" text-anchor="middle" style="font-size:13px">CSE</text><rect class="dg-cell" x="207" y="152" width="64" height="28" rx="0"/><text x="239" y="166" text-anchor="middle" style="font-size:13px">3.10</text><rect class="dg-cell-a" x="15" y="68" width="64" height="28" rx="0"/><text class="dg-t-a" x="47" y="82" text-anchor="middle" style="font-size:13px">101</text><rect class="dg-cell-a" x="79" y="68" width="64" height="28" rx="0"/><text class="dg-t-a" x="111" y="82" text-anchor="middle" style="font-size:13px">Rina</text><rect class="dg-cell-a" x="207" y="68" width="64" height="28" rx="0"/><text class="dg-t-a" x="239" y="82" text-anchor="middle" style="font-size:13px">3.75</text><rect class="dg-cell-a" x="15" y="124" width="64" height="28" rx="0"/><text class="dg-t-a" x="47" y="138" text-anchor="middle" style="font-size:13px">103</text><rect class="dg-cell-a" x="79" y="124" width="64" height="28" rx="0"/><text class="dg-t-a" x="111" y="138" text-anchor="middle" style="font-size:13px">Mitu</text><rect class="dg-cell-a" x="207" y="124" width="64" height="28" rx="0"/><text class="dg-t-a" x="239" y="138" text-anchor="middle" style="font-size:13px">3.90</text><text class="dg-t-a" x="415" y="55" style="font-size:14px">CSE_Toppers (view)</text><rect class="dg-cell-head" x="415" y="68" width="62" height="28" rx="0"/><text class="dg-t-strong" x="446" y="82" text-anchor="middle" style="font-size:13px">sid</text><rect class="dg-cell-head" x="477" y="68" width="62" height="28" rx="0"/><text class="dg-t-strong" x="508" y="82" text-anchor="middle" style="font-size:13px">name</text><rect class="dg-cell-head" x="539" y="68" width="62" height="28" rx="0"/><text class="dg-t-strong" x="570" y="82" text-anchor="middle" style="font-size:13px">cgpa</text><rect class="dg-cell-a" x="415" y="96" width="62" height="28" rx="0"/><text class="dg-t-a" x="446" y="110" text-anchor="middle" style="font-size:13px">101</text><rect class="dg-cell-a" x="477" y="96" width="62" height="28" rx="0"/><text class="dg-t-a" x="508" y="110" text-anchor="middle" style="font-size:13px">Rina</text><rect class="dg-cell-a" x="539" y="96" width="62" height="28" rx="0"/><text class="dg-t-a" x="570" y="110" text-anchor="middle" style="font-size:13px">3.75</text><rect class="dg-cell-a" x="415" y="124" width="62" height="28" rx="0"/><text class="dg-t-a" x="446" y="138" text-anchor="middle" style="font-size:13px">103</text><rect class="dg-cell-a" x="477" y="124" width="62" height="28" rx="0"/><text class="dg-t-a" x="508" y="138" text-anchor="middle" style="font-size:13px">Mitu</text><rect class="dg-cell-a" x="539" y="124" width="62" height="28" rx="0"/><text class="dg-t-a" x="570" y="138" text-anchor="middle" style="font-size:13px">3.90</text><text class="dg-t-a" x="343" y="95" text-anchor="middle" style="font-size:13px">saved query</text><text class="dg-t-muted" x="508" y="175" text-anchor="middle">no data of its own</text></svg><figcaption>The view stores only the query, so it always reflects the current Student table. A user who can see only the view never sees the other students or the dept column.</figcaption></figure>

Views simplify complex queries, hide columns users should not see (security), and provide logical data independence. Simple views can be updated; views with joins or aggregates usually cannot. A **materialized view** stores its result physically and must be refreshed.

<details class="go-deeper">
<summary>Go deeper: privileges, triggers and stored procedures</summary>

- **Privileges:** `GRANT SELECT ON Student TO ta_user;` and `REVOKE ...`.
- **Triggers** run automatically on `INSERT`, `UPDATE` or `DELETE`, for example to keep an audit log.
- **Stored procedures and functions** keep logic inside the database.
- **Window functions** compute values over related rows without collapsing them: `RANK() OVER (PARTITION BY dept ORDER BY cgpa DESC)`.
</details>

## Summary

- DDL defines tables and constraints; DML inserts, updates and deletes.
- Evaluation order: FROM, WHERE, GROUP BY, HAVING, SELECT, ORDER BY.
- WHERE filters rows; HAVING filters groups; non-aggregated SELECT columns must be grouped.
- Subqueries can be scalar, used with IN or EXISTS, or correlated with the outer query; double NOT EXISTS expresses "for all".
- NULL comparisons are UNKNOWN; aggregates skip NULLs except COUNT(*).
- Views are named queries used for simplicity, security and independence.

## Check yourself

<details>
<summary>Write a query for the number of students enrolled in each course, showing only courses with at least 30 students.</summary>

```sql
SELECT cid, COUNT(*) AS n
FROM Enrolled
GROUP BY cid
HAVING COUNT(*) >= 30;
```
</details>

<details>
<summary>Why does "SELECT dept, name, AVG(cgpa) FROM Student GROUP BY dept" fail?</summary>

`name` is neither grouped nor aggregated. A department has many names, so the database cannot choose one value per group.
</details>

<details>
<summary>A table has 10 rows, and 3 of them have grade NULL. What do COUNT(*) and COUNT(grade) return?</summary>

`COUNT(*)` returns 10; `COUNT(grade)` returns 7.
</details>
