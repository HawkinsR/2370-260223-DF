# CMA Week 3 Log: SQL

## Weekly Epic

**Mastering Relational Data:** This week transforms trainees into database practitioners. Starting with foundational concepts of relational databases, schemas, and data modeling, they learn to design proper database structures. The progression moves through SQL sublanguages (DDL, DML, DQL, DCL, TCL), then into keys, constraints, and normalization. By Thursday, trainees tackle advanced concepts: aggregate functions, joins, subqueries, and transactions with ACID properties. Friday caps the week with performance optimization through indexes, triggers, views, and stored procedures. By week's end, trainees will confidently design, query, and optimize relational databases.

## Naming Convention

| Type | Prefix | Example |
|------|--------|---------|
| Written Content | `c` | `c075-topic-name.md` |
| Instructor Demo | `d` | `d015-name.md` |
| Trainee Exercise | `e` | `e011-name.md` |

## Content Numbering Reference

| Week | Day | Content Range | Count |
|------|-----|---------------|-------|
| Week 1 | Mon-Fri | c001-c044 | 44 |
| Week 2 | Mon-Fri | c045-c074 | 30 |
| Week 3 | Mon | c075-c083 | 9 |
| Week 3 | Tue | c084-c097 | 14 |
| Week 3 | Wed | c098-c122 | 25 |
| Week 3 | Thu | c123-c143 | 21 |
| Week 3 | Fri | c144-c153 | 10 |
| **Week 3 Total** | | c075-c153 | **79** |

---

## 1-Monday

### Written Content

- [x] Create `c075-sql-introduction.md`: Introduce SQL, its history, and its role in data management.
- [x] Create `c076-what-is-sql.md`: Explain SQL as a language for managing relational databases.
- [x] Create `c077-introduction-to-rdbms.md`: Cover relational database management systems and their architecture.
- [x] Create `c078-schema.md`: Explain database schemas and their components.
- [x] Create `c079-table-structure.md`: Describe table anatomy: rows, columns, and data organization.
- [x] Create `c080-sql-data-types.md`: Cover SQL data types (numeric, character, date/time, boolean).
- [x] Create `c081-what-is-a-database.md`: Define databases and database management systems.
- [x] Create `c082-defining-schema.md`: Explain how to define and modify database schemas.
- [x] Create `c083-data-modeling-and-erd.md`: Introduce data modeling, ERDs, entities, and relationships.

### Instructor Demo

- [x] Create `d015-database-setup.md`: Demonstrate installing PostgreSQL, creating a database, using SQL client.
- [x] Create `d016-erd-design.md`: Live demo of designing an ERD for a sample application.

### Trainee Exercise

- [x] Create `e011-database-design.md`: Design an ERD for a given business scenario.

---

## 2-Tuesday

### Written Content

- [x] Create `c084-overview-of-sublanguages.md`: Introduce the five SQL sublanguages and their purposes.
- [x] Create `c085-ddl.md`: Cover Data Definition Language (CREATE, ALTER, DROP).
- [x] Create `c086-dml.md`: Cover Data Manipulation Language (INSERT, UPDATE, DELETE).
- [x] Create `c087-dql.md`: Cover Data Query Language (SELECT statements).
- [x] Create `c088-dcl.md`: Cover Data Control Language (GRANT, REVOKE).
- [x] Create `c089-tcl.md`: Cover Transaction Control Language (COMMIT, ROLLBACK, SAVEPOINT).
- [x] Create `c090-queries.md`: Explain query structure and SELECT statement fundamentals.
- [x] Create `c091-clauses.md`: Cover SQL clauses (WHERE, ORDER BY, LIMIT, OFFSET).
- [x] Create `c092-aliases.md`: Explain column and table aliases for readability.
- [x] Create `c093-operators.md`: Cover SQL operators (IN, BETWEEN, LIKE, IS NULL).
- [x] Create `c094-set-operations.md`: Explain UNION, INTERSECT, and EXCEPT operations.
- [x] Create `c095-crud-operations.md`: Map CRUD operations to SQL commands.
- [x] Create `c096-sql-command-categories-summary.md`: Summarize SQL command categories.
- [x] Create `c097-query-writing-best-practices.md`: Cover query formatting and optimization practices.

### Instructor Demo

- [x] Create `d017-sublanguages.md`: Demonstrate each SQL sublanguage with practical examples.

### Trainee Exercise

- [x] Create `e012-sql-queries.md`: Practice DDL, DML, and DQL operations.

---

## 3-Wednesday

### Written Content

- [x] Create `c098-primary-key.md`: Explain primary keys, uniqueness, and identification.
- [x] Create `c099-composite-key.md`: Cover composite keys and when to use them.
- [x] Create `c100-foreign-key.md`: Explain foreign keys and relationships between tables.
- [x] Create `c101-referential-integrity.md`: Cover referential integrity and constraint enforcement.
- [x] Create `c102-unique-key.md`: Explain unique constraints and their differences from primary keys.
- [x] Create `c103-secondary-alternate-key.md`: Cover candidate keys and alternate keys.
- [x] Create `c104-normalization.md`: Explain normalization forms (1NF, 2NF, 3NF) and denormalization.
- [x] Create `c105-multiplicity.md`: Cover cardinality and relationship types (1:1, 1:M, M:N).
- [x] Create `c106-consistency.md`: Explain data consistency and integrity constraints.
- [x] Create `c107-create-drop-truncate.md`: Cover CREATE, DROP, and TRUNCATE DDL commands.
- [x] Create `c108-constraints-overview.md`: Introduce database constraints and their types.
- [x] Create `c109-auto-incrementing.md`: Explain SERIAL and auto-increment columns.
- [x] Create `c110-check.md`: Cover CHECK constraints for data validation.
- [x] Create `c111-default.md`: Explain DEFAULT constraints for column values.
- [x] Create `c112-cascade.md`: Cover CASCADE actions for foreign keys.
- [x] Create `c113-insert.md`: Detail INSERT statement syntax and variations.
- [x] Create `c114-update.md`: Cover UPDATE statement syntax and best practices.
- [x] Create `c115-delete.md`: Explain DELETE statement and soft delete patterns.
- [x] Create `c116-atomicity.md`: Cover atomicity as a core transaction property.
- [x] Create `c117-not-null.md`: Explain NOT NULL constraints.
- [x] Create `c118-constraint-naming-management.md`: Cover constraint naming conventions and management.
- [x] Create `c119-index-theory.md`: Introduce index concepts and theory.
- [x] Create `c120-views-intro.md`: Explain views as virtual tables.
- [x] Create `c121-database-design-best-practices.md`: Cover schema design best practices.
- [x] Create `c122-acid-properties.md`: Explain ACID properties (Atomicity, Consistency, Isolation, Durability).

### Instructor Demo

- [x] Create `d018-keys-constraints.md`: Creating tables with various keys and constraints.
- [x] Create `d019-normalization.md`: Normalizing a denormalized dataset step by step.

### Trainee Exercise

- [x] Create `e013-schema-design.md`: Normalize a dataset and implement with proper keys and constraints.

---

## 4-Thursday

### Written Content

- [x] Create `c123-aggregate-functions.md`: Cover COUNT, SUM, AVG, MIN, MAX functions.
- [x] Create `c124-scalar-functions.md`: Explain scalar functions (string, date, numeric).
- [x] Create `c125-group-by.md`: Cover GROUP BY for aggregating data.
- [x] Create `c126-having.md`: Explain HAVING clause for filtering groups.
- [x] Create `c127-what-is-a-subquery.md`: Introduce subqueries and nested queries.
- [x] Create `c128-what-is-a-join.md`: Explain JOINs for combining tables.
- [x] Create `c129-inner-join.md`: Cover INNER JOIN syntax and behavior.
- [x] Create `c130-left-join.md`: Explain LEFT OUTER JOIN.
- [x] Create `c131-right-join.md`: Cover RIGHT OUTER JOIN.
- [x] Create `c132-full-outer-join.md`: Explain FULL OUTER JOIN.
- [x] Create `c133-cross-join.md`: Cover CROSS JOIN and Cartesian products.
- [x] Create `c134-self-join.md`: Explain joining a table to itself.
- [x] Create `c135-natural-join.md`: Cover NATURAL JOIN and implicit join conditions.
- [x] Create `c136-equi-and-theta-joins.md`: Differentiate equi-joins from theta joins.
- [x] Create `c137-multiple-row-joins.md`: Cover joining multiple tables.
- [x] Create `c138-what-is-a-transaction.md`: Introduce transactions and their purpose.
- [x] Create `c139-transaction-properties.md`: Cover transaction lifecycle and states.
- [x] Create `c140-transaction-commit-rollback.md`: Explain COMMIT and ROLLBACK commands.
- [x] Create `c141-transaction-isolation-levels.md`: Cover isolation levels and concurrency.
- [x] Create `c142-savepoint.md`: Explain savepoints for partial rollbacks.
- [x] Create `c143-sequence.md`: Cover sequences for auto-generating IDs.

### Instructor Demo

- [x] Create `d020-joins.md`: Demonstrate all join types with a multi-table database.
- [x] Create `d021-transactions.md`: Live demo of transactions, isolation levels.

### Trainee Exercise

- [x] Create `e014-advanced-queries.md`: Complex queries with joins, subqueries, aggregates (Collaborative Project).

---

## 5-Friday

### Written Content

- [x] Create `c144-indexes-advanced.md`: Cover index types, creation, and optimization.
- [x] Create `c145-trigger.md`: Explain triggers for automatic database actions.
- [x] Create `c146-views-advanced.md`: Cover materialized views and updatable views.
- [x] Create `c147-what-is-a-stored-procedure.md`: Introduce stored procedures and their benefits.
- [x] Create `c148-stored-procedure-examples.md`: Provide practical stored procedure patterns.
- [x] Create `c149-what-is-a-user-defined-function.md`: Explain user-defined functions.
- [x] Create `c150-udf-examples.md`: Provide practical UDF examples.
- [x] Create `c151-explain-query-plans.md`: Cover EXPLAIN and query plan analysis.
- [x] Create `c152-performance-tuning.md`: Comprehensive guide to database optimization.

### Instructor Demo

- [x] Create `d022-optimization.md`: Indexes, views, and EXPLAIN analysis.
- [x] Create `d023-stored-procedures.md`: Writing stored procedures and functions.

### Trainee Exercise

- [x] Create `e015-database-optimization.md`: Optimize a slow database.

---

## Progress Summary

| Type | Total | Completed | Remaining |
|------|-------|-----------|-----------|
| Written Content | 78 | 78 | 0 |
| Instructor Demo | 9 | 9 | 0 |
| Trainee Exercise | 5 | 5 | 0 |
| **Total** | **92** | **92** | **0** |

## Notes

- **Original curriculum order maintained**: Tuesday = Sublanguages/Query Basics, Wednesday = Keys/Constraints/Design
- **All written content complete**: 79 files covering all curriculum topics plus valuable additions
- **Logical progression**: Foundations (Mon) → Tools (Tue) → Design (Wed) → Advanced (Thu) → Optimization (Fri)
- **Dependencies respected**: Each topic builds on previous concepts
- **Pending**: Instructor Demos (d015-d023) and Trainee Exercises (e011-e015)
