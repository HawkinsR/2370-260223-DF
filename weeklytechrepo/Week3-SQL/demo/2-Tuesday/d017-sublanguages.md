# Demo: SQL Sublanguages in Practice

## Overview

This demo covers all five SQL sublanguages (DDL, DML, DQL, DCL, TCL) with practical examples. Students will see how each sublanguage serves a specific purpose in database management. This is a **Hybrid** demo combining conceptual understanding with hands-on implementation.

**Estimated Time:** 45 minutes

---

## Phase 1: The Concept (Whiteboard/Diagram)

**Time:** 10 minutes

### Open the Diagram

Open `diagrams/sql-sublanguages.mermaid` to visualize the SQL sublanguage hierarchy.

### The Five Sublanguages

Draw on whiteboard:

```
                    ┌───────────────────────────────────────┐
                    │              SQL                       │
                    │  Structured Query Language             │
                    └───────────────────────────────────────┘
                                      │
        ┌─────────────┬───────────────┼───────────────┬─────────────┐
        │             │               │               │             │
        ▼             ▼               ▼               ▼             ▼
   ┌─────────┐  ┌─────────┐    ┌─────────┐    ┌─────────┐    ┌─────────┐
   │   DDL   │  │   DML   │    │   DQL   │    │   DCL   │    │   TCL   │
   │         │  │         │    │         │    │         │    │         │
   │ CREATE  │  │ INSERT  │    │ SELECT  │    │ GRANT   │    │ COMMIT  │
   │ ALTER   │  │ UPDATE  │    │  (with  │    │ REVOKE  │    │ROLLBACK │
   │ DROP    │  │ DELETE  │    │ clauses)│    │         │    │SAVEPOINT│
   │TRUNCATE │  │         │    │         │    │         │    │         │
   └─────────┘  └─────────┘    └─────────┘    └─────────┘    └─────────┘
   Structure     Data           Queries       Permissions   Transactions
```

### Key Questions for the Class

- "Which sublanguage would you use to add a column to a table?"
- "What's the difference between DML and DQL?"
- "Why do we separate these into categories?"

---

## Phase 2: The Code (Live Implementation)

**Time:** 35 minutes

### Setup Database

```sql
-- Create fresh database for demo
DROP DATABASE IF EXISTS sublang_demo;
CREATE DATABASE sublang_demo;
\c sublang_demo
```

---

### Part 1: DDL - Data Definition Language

**Purpose:** Define and modify database structure

```sql
-- CREATE: Build new structures
CREATE TABLE employees (
    emp_id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    department VARCHAR(50),
    salary DECIMAL(10,2),
    hire_date DATE DEFAULT CURRENT_DATE
);

-- View the structure
\d employees

-- ALTER: Modify existing structures
ALTER TABLE employees ADD COLUMN email VARCHAR(100);
ALTER TABLE employees ALTER COLUMN salary SET NOT NULL;
ALTER TABLE employees DROP COLUMN hire_date;

-- View changes
\d employees

-- TRUNCATE: Remove all data (keep structure)
-- (We'll demo this after adding data)

-- DROP: Remove structure entirely
-- DROP TABLE employees;  -- Don't run yet!
```

**Instructor Note:** Emphasize that DDL changes cannot be rolled back in most databases.

---

### Part 2: DML - Data Manipulation Language

**Purpose:** Add, modify, and remove data

```sql
-- First, recreate with all columns
DROP TABLE employees;
CREATE TABLE employees (
    emp_id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    department VARCHAR(50),
    salary DECIMAL(10,2) NOT NULL,
    email VARCHAR(100)
);

-- INSERT: Add new data
INSERT INTO employees (name, department, salary, email)
VALUES ('Alice Smith', 'Engineering', 85000, 'alice@company.com');

INSERT INTO employees (name, department, salary, email)
VALUES 
    ('Bob Johnson', 'Sales', 65000, 'bob@company.com'),
    ('Carol Williams', 'Engineering', 92000, 'carol@company.com'),
    ('David Brown', 'Marketing', 70000, 'david@company.com');

-- View the data
SELECT * FROM employees;

-- UPDATE: Modify existing data
UPDATE employees 
SET salary = 95000 
WHERE name = 'Carol Williams';

UPDATE employees 
SET department = 'Senior Engineering' 
WHERE emp_id = 1;

-- DELETE: Remove specific data
DELETE FROM employees WHERE name = 'David Brown';

-- View changes
SELECT * FROM employees;
```

**Discussion:** "What happens if you forget the WHERE clause on UPDATE or DELETE?"

---

### Part 3: DQL - Data Query Language

**Purpose:** Retrieve and analyze data

```sql
-- Basic SELECT
SELECT * FROM employees;

-- Select specific columns
SELECT name, salary FROM employees;

-- Filter with WHERE
SELECT * FROM employees WHERE department = 'Engineering';

-- Sort with ORDER BY
SELECT * FROM employees ORDER BY salary DESC;

-- Aggregate functions
SELECT 
    department, 
    COUNT(*) AS employee_count,
    AVG(salary) AS avg_salary
FROM employees
GROUP BY department;

-- HAVING filters groups
SELECT department, AVG(salary) AS avg_salary
FROM employees
GROUP BY department
HAVING AVG(salary) > 70000;

-- Combine clauses
SELECT name, department, salary
FROM employees
WHERE salary > 60000
ORDER BY salary DESC
LIMIT 5;
```

**Instructor Note:** DQL is technically part of DML in some classifications, but SELECT is so important it often gets its own category.

---

### Part 4: DCL - Data Control Language

**Purpose:** Manage permissions and access

```sql
-- Create a user for demo (requires superuser)
CREATE USER report_user WITH PASSWORD 'password123';

-- GRANT: Give permissions
GRANT SELECT ON employees TO report_user;
GRANT SELECT, INSERT ON employees TO report_user;
GRANT ALL PRIVILEGES ON employees TO report_user;

-- View grants
\dp employees

-- REVOKE: Remove permissions
REVOKE INSERT ON employees FROM report_user;
REVOKE ALL PRIVILEGES ON employees FROM report_user;

-- Clean up
DROP USER report_user;
```

**Discussion:** "In a real application, who decides what permissions each role should have?"

---

### Part 5: TCL - Transaction Control Language

**Purpose:** Control transaction boundaries

```sql
-- Start a transaction
BEGIN;

-- Make some changes
INSERT INTO employees (name, department, salary)
VALUES ('Eve Davis', 'HR', 55000);

UPDATE employees SET salary = salary * 1.10 WHERE department = 'Engineering';

-- View changes (visible in this session)
SELECT * FROM employees;

-- COMMIT: Save changes permanently
COMMIT;

-- Verify changes persist
SELECT * FROM employees;

-- Now demonstrate ROLLBACK
BEGIN;

DELETE FROM employees WHERE department = 'HR';

-- Oops! Let's undo that
ROLLBACK;

-- Eve is still there
SELECT * FROM employees;

-- SAVEPOINT: Partial rollback
BEGIN;
    INSERT INTO employees (name, department, salary) VALUES ('Frank', 'IT', 60000);
    SAVEPOINT after_frank;
    
    INSERT INTO employees (name, department, salary) VALUES ('Grace', 'IT', 62000);
    
    -- Undo only Grace
    ROLLBACK TO SAVEPOINT after_frank;
    
    INSERT INTO employees (name, department, salary) VALUES ('Henry', 'IT', 61000);
COMMIT;

-- Frank and Henry exist, Grace doesn't
SELECT * FROM employees WHERE department = 'IT';
```

---

## Summary: Sublanguage Quick Reference

| Sublanguage | Purpose | Commands |
|-------------|---------|----------|
| DDL | Define structure | CREATE, ALTER, DROP, TRUNCATE |
| DML | Manipulate data | INSERT, UPDATE, DELETE |
| DQL | Query data | SELECT |
| DCL | Control access | GRANT, REVOKE |
| TCL | Manage transactions | BEGIN, COMMIT, ROLLBACK, SAVEPOINT |

---

## Wrap-Up Discussion

- **DDL** changes the schema (metadata)
- **DML** changes the data inside tables
- **DQL** reads data without modifying anything
- **DCL** controls who can do what
- **TCL** groups operations into atomic units

## Common Issues to Address

1. Confusing DROP (removes table) with DELETE (removes rows)
2. Forgetting COMMIT after a transaction
3. Running UPDATE/DELETE without WHERE clause
4. Not understanding when auto-commit is on/off

## Code Files Reference

See `code/03-sublanguages.sql` for the complete script.
