# Demo: All JOIN Types Explained

## Overview

This demo covers all SQL JOIN types using a multi-table database. Students will see how different JOINs produce different results and when to use each type. This is a **Hybrid** demo combining visual concepts with practical implementation.

**Estimated Time:** 50 minutes

---

## Phase 1: The Concept (Whiteboard/Diagram)

**Time:** 15 minutes

### The JOIN Visual

Open `diagrams/join-types.mermaid` and draw on whiteboard:

```
Table A          Table B        
┌─────┐          ┌─────┐        
│  1  │          │  1  │        
│  2  │          │  2  │        
│  3  │          │  4  │        
└─────┘          └─────┘        

INNER JOIN: Only matching (1, 2)
LEFT JOIN:  All of A + matching B (1, 2, 3)
RIGHT JOIN: Matching A + all of B (1, 2, 4)
FULL OUTER: All from both (1, 2, 3, 4)
CROSS JOIN: Every combination (9 rows)
```

### Venn Diagram Representation

```
         ┌───────────────┐     ┌───────────────┐
         │               │     │               │
         │   Table A     │     │    Table B    │
         │               │     │               │
         │     ┌─────────┼─────┼─────────┐     │
         │     │         │     │         │     │
         │     │  INNER  │     │         │     │
         │     │   JOIN  │     │         │     │
         │     │         │     │         │     │
         │     └─────────┼─────┼─────────┘     │
         │               │     │               │
         └───────────────┘     └───────────────┘
         
         LEFT JOIN = A + overlap
         RIGHT JOIN = B + overlap
         FULL OUTER = A + B + overlap
```

---

## Phase 2: The Code (Implementation)

**Time:** 35 minutes

### Setup: Create Sample Database

```sql
DROP DATABASE IF EXISTS joins_demo;
CREATE DATABASE joins_demo;
\c joins_demo

-- Create employees table
CREATE TABLE employees (
    emp_id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    dept_id INTEGER,
    manager_id INTEGER
);

-- Create departments table
CREATE TABLE departments (
    dept_id SERIAL PRIMARY KEY,
    dept_name VARCHAR(50) NOT NULL,
    location VARCHAR(100)
);

-- Create projects table
CREATE TABLE projects (
    project_id SERIAL PRIMARY KEY,
    project_name VARCHAR(100),
    dept_id INTEGER
);

-- Insert departments (some have no employees)
INSERT INTO departments (dept_id, dept_name, location) VALUES
(1, 'Engineering', 'Building A'),
(2, 'Sales', 'Building B'),
(3, 'Marketing', 'Building C'),
(4, 'HR', 'Building D'),
(5, 'Research', 'Building E');  -- No employees

-- Insert employees (some have no department)
INSERT INTO employees (emp_id, name, dept_id, manager_id) VALUES
(1, 'Alice', 1, NULL),      -- Engineering, no manager
(2, 'Bob', 1, 1),           -- Engineering, managed by Alice
(3, 'Carol', 2, 1),         -- Sales, managed by Alice
(4, 'David', 2, 3),         -- Sales, managed by Carol
(5, 'Eve', 3, 1),           -- Marketing
(6, 'Frank', NULL, 1),      -- No department
(7, 'Grace', NULL, NULL);   -- No department, no manager

-- Insert projects
INSERT INTO projects (project_id, project_name, dept_id) VALUES
(1, 'Website Redesign', 3),
(2, 'Database Migration', 1),
(3, 'Sales Portal', 2),
(4, 'AI Research', NULL);  -- No department assigned
```

---

### JOIN Type 1: INNER JOIN

Returns only matching rows from both tables.

```sql
-- Employees WITH departments
SELECT e.name, d.dept_name, d.location
FROM employees e
INNER JOIN departments d ON e.dept_id = d.dept_id;

-- Notice: Frank and Grace (no dept) are excluded
-- Notice: Research (no employees) is excluded
```

**Output:** 5 rows (only employees with departments)

---

### JOIN Type 2: LEFT JOIN (LEFT OUTER JOIN)

Returns all rows from left table, plus matching rows from right.

```sql
-- ALL employees, with department if they have one
SELECT e.name, d.dept_name, d.location
FROM employees e
LEFT JOIN departments d ON e.dept_id = d.dept_id;

-- Frank and Grace now appear with NULL department
```

**Output:** 7 rows (all employees)

---

### JOIN Type 3: RIGHT JOIN (RIGHT OUTER JOIN)

Returns all rows from right table, plus matching rows from left.

```sql
-- ALL departments, with employees if they have any
SELECT e.name, d.dept_name, d.location
FROM employees e
RIGHT JOIN departments d ON e.dept_id = d.dept_id;

-- Research appears with NULL employee
```

**Output:** 6 rows (includes Research with no employees)

---

### JOIN Type 4: FULL OUTER JOIN

Returns all rows from both tables.

```sql
-- ALL employees AND ALL departments
SELECT e.name, d.dept_name
FROM employees e
FULL OUTER JOIN departments d ON e.dept_id = d.dept_id
ORDER BY d.dept_name NULLS LAST, e.name;

-- Shows: employees without depts AND depts without employees
```

**Output:** 8 rows (everyone from both tables)

---

### JOIN Type 5: CROSS JOIN

Returns Cartesian product (every combination).

```sql
-- Every employee paired with every department
SELECT e.name, d.dept_name
FROM employees e
CROSS JOIN departments d
ORDER BY e.name, d.dept_name;

-- 7 employees × 5 departments = 35 rows!
```

**Use Case:** Generating all possible pairs (e.g., scheduling, testing)

---

### JOIN Type 6: SELF JOIN

A table joined to itself.

```sql
-- Find each employee with their manager
SELECT 
    e.name AS employee,
    m.name AS manager
FROM employees e
LEFT JOIN employees m ON e.manager_id = m.emp_id;

-- Alice has no manager (NULL)
-- Bob's manager is Alice
```

---

### JOIN Type 7: NATURAL JOIN

Automatically joins on columns with matching names.

```sql
-- Natural join on dept_id (works but not recommended)
SELECT *
FROM employees
NATURAL JOIN departments;

-- Warning: Can be unpredictable if column names change
```

**Discussion:** Why explicit JOINs are safer.

---

### Multiple Table JOINs

```sql
-- Employees with their departments and projects
SELECT 
    e.name AS employee,
    d.dept_name AS department,
    p.project_name AS project
FROM employees e
LEFT JOIN departments d ON e.dept_id = d.dept_id
LEFT JOIN projects p ON d.dept_id = p.dept_id
ORDER BY e.name;

-- Shows complete picture with multiple relationships
```

---

### Practical Example: Report Query

```sql
-- Department summary with employee count and projects
SELECT 
    d.dept_name,
    d.location,
    COUNT(DISTINCT e.emp_id) AS employee_count,
    COUNT(DISTINCT p.project_id) AS project_count
FROM departments d
LEFT JOIN employees e ON d.dept_id = e.dept_id
LEFT JOIN projects p ON d.dept_id = p.dept_id
GROUP BY d.dept_id, d.dept_name, d.location
ORDER BY employee_count DESC;
```

---

## JOIN Type Comparison

| JOIN Type | Left Table | Right Table | NULLs |
|-----------|------------|-------------|-------|
| INNER | Only matching | Only matching | No |
| LEFT | All | Only matching | Right side |
| RIGHT | Only matching | All | Left side |
| FULL OUTER | All | All | Both sides |
| CROSS | All × All | All × All | No |
| SELF | Same table | Same table | Depends |

---

## Wrap-Up Discussion

- INNER JOIN for only matching records
- LEFT JOIN when you need all from "main" table
- FULL OUTER when you need everything
- CROSS JOIN for combinations (rarely used)
- SELF JOIN for hierarchical data

## Common Issues to Address

1. Confusing LEFT vs RIGHT (order matters!)
2. Forgetting ON clause (becomes CROSS JOIN)
3. Using NATURAL JOIN in production (unpredictable)
4. Performance with multiple JOINs

## Code Files Reference

See `code/06-joins.sql` for the complete script.
