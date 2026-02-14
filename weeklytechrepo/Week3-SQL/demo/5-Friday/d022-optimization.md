# Demo: Query Optimization with Indexes and EXPLAIN

## Overview

This demo covers database performance optimization through indexes, views, and query plan analysis using EXPLAIN. Students will see how to identify and fix slow queries. This is a **Hybrid** demo combining conceptual understanding with hands-on implementation.

**Estimated Time:** 45 minutes

---

## Phase 1: The Concept (Whiteboard/Diagram)

**Time:** 10 minutes

### How Indexes Work

Draw on whiteboard:

```
WITHOUT INDEX (Sequential Scan):
┌────────────────────────────────────┐
│ Table: employees (1,000,000 rows)  │
│ [Scan ALL rows to find "Alice"]   │
│ ➜ ➜ ➜ ➜ ➜ ➜ ➜ ➜ ➜ ➜ ➜ ➜ ➜ ➜ ➜   │
│ Time: O(n) - SLOW                  │
└────────────────────────────────────┘

WITH INDEX (Index Scan):
┌────────────────────────────────────┐
│ B-Tree Index on 'name'             │
│                                    │
│            [M-Z]                   │
│           /     \                  │
│       [A-L]     [N-Z]              │
│        /                            │
│   [Alice] ──➜ Row #4532            │
│                                    │
│ Time: O(log n) - FAST              │
└────────────────────────────────────┘
```

### Index Trade-offs

```
Indexes speed up:              Indexes slow down:
✓ SELECT queries               ✗ INSERT operations
✓ WHERE clauses                ✗ UPDATE operations  
✓ JOIN operations              ✗ DELETE operations
✓ ORDER BY                     ✗ Storage space
```

---

## Phase 2: The Code (Implementation)

**Time:** 35 minutes

### Setup: Create Test Database with Sample Data

```sql
DROP DATABASE IF EXISTS optimization_demo;
CREATE DATABASE optimization_demo;
\c optimization_demo

-- Create a large table for testing
CREATE TABLE employees (
    emp_id SERIAL PRIMARY KEY,
    name VARCHAR(100),
    department VARCHAR(50),
    salary DECIMAL(10,2),
    hire_date DATE,
    email VARCHAR(100)
);

-- Insert 100,000 rows for realistic testing
INSERT INTO employees (name, department, salary, hire_date, email)
SELECT 
    'Employee_' || i,
    (ARRAY['Engineering', 'Sales', 'Marketing', 'HR', 'Finance'])[1 + (i % 5)],
    30000 + (i % 70000),
    '2015-01-01'::date + (i % 3650)::integer,
    'emp' || i || '@company.com'
FROM generate_series(1, 100000) AS i;

-- Create orders table
CREATE TABLE orders (
    order_id SERIAL PRIMARY KEY,
    emp_id INTEGER REFERENCES employees(emp_id),
    order_date DATE,
    amount DECIMAL(10,2)
);

-- Insert 500,000 orders
INSERT INTO orders (emp_id, order_date, amount)
SELECT 
    1 + (i % 100000),
    '2020-01-01'::date + (i % 1460)::integer,
    10.00 + (i % 990)
FROM generate_series(1, 500000) AS i;

-- Check table sizes
SELECT 
    relname AS table_name,
    pg_size_pretty(pg_total_relation_size(relid)) AS total_size
FROM pg_catalog.pg_statio_user_tables
ORDER BY pg_total_relation_size(relid) DESC;
```

---

### Part 1: EXPLAIN Basics

```sql
-- Simple EXPLAIN
EXPLAIN SELECT * FROM employees WHERE name = 'Employee_5000';

-- EXPLAIN ANALYZE (actually runs the query)
EXPLAIN ANALYZE SELECT * FROM employees WHERE name = 'Employee_5000';
```

**Explain the output:**

- **Seq Scan:** Reading every row (slow)
- **Cost:** Estimated cost (startup..total)
- **Rows:** Estimated number of rows
- **Actual time:** Real execution time (with ANALYZE)

---

### Part 2: Creating Indexes

```sql
-- Check current performance
EXPLAIN ANALYZE 
SELECT * FROM employees 
WHERE department = 'Engineering' AND salary > 80000;
-- Note the Seq Scan and time

-- Create an index on department
CREATE INDEX idx_emp_department ON employees(department);

-- Run same query
EXPLAIN ANALYZE 
SELECT * FROM employees 
WHERE department = 'Engineering' AND salary > 80000;
-- Should see Index Scan or Bitmap Index Scan

-- Create composite index for common query pattern
CREATE INDEX idx_emp_dept_salary ON employees(department, salary);

-- Even faster now
EXPLAIN ANALYZE 
SELECT * FROM employees 
WHERE department = 'Engineering' AND salary > 80000;
```

---

### Part 3: Index Types

```sql
-- B-Tree (default): Good for equality and range
CREATE INDEX idx_salary ON employees(salary);

-- Unique Index: Enforces uniqueness
CREATE UNIQUE INDEX idx_unique_email ON employees(email);

-- Partial Index: Only index matching rows
CREATE INDEX idx_high_salary ON employees(salary) 
WHERE salary > 70000;

-- Expression Index: Index on computed value
CREATE INDEX idx_lower_name ON employees(LOWER(name));

-- Test partial index
EXPLAIN ANALYZE
SELECT * FROM employees WHERE salary > 70000;
```

---

### Part 4: JOIN Optimization

```sql
-- Query without proper indexes
EXPLAIN ANALYZE
SELECT e.name, COUNT(o.order_id), SUM(o.amount)
FROM employees e
JOIN orders o ON e.emp_id = o.emp_id
WHERE e.department = 'Sales'
GROUP BY e.emp_id, e.name;

-- Create index on foreign key
CREATE INDEX idx_orders_emp_id ON orders(emp_id);

-- Check again
EXPLAIN ANALYZE
SELECT e.name, COUNT(o.order_id), SUM(o.amount)
FROM employees e
JOIN orders o ON e.emp_id = o.emp_id
WHERE e.department = 'Sales'
GROUP BY e.emp_id, e.name;
```

---

### Part 5: Views for Complex Queries

```sql
-- Create a view for common report
CREATE VIEW department_summary AS
SELECT 
    e.department,
    COUNT(e.emp_id) AS employee_count,
    AVG(e.salary) AS avg_salary,
    COUNT(o.order_id) AS total_orders,
    SUM(o.amount) AS total_revenue
FROM employees e
LEFT JOIN orders o ON e.emp_id = o.emp_id
GROUP BY e.department;

-- Use the view
SELECT * FROM department_summary;

-- Materialized view (cached results)
CREATE MATERIALIZED VIEW mv_department_summary AS
SELECT 
    e.department,
    COUNT(e.emp_id) AS employee_count,
    AVG(e.salary) AS avg_salary,
    COUNT(o.order_id) AS total_orders,
    SUM(o.amount) AS total_revenue
FROM employees e
LEFT JOIN orders o ON e.emp_id = o.emp_id
GROUP BY e.department;

-- Compare performance
EXPLAIN ANALYZE SELECT * FROM department_summary;
EXPLAIN ANALYZE SELECT * FROM mv_department_summary;

-- Refresh materialized view when data changes
REFRESH MATERIALIZED VIEW mv_department_summary;
```

---

### Part 6: Query Optimization Tips

```sql
-- Bad: SELECT *
EXPLAIN ANALYZE SELECT * FROM employees WHERE department = 'Sales';

-- Good: Select only needed columns
EXPLAIN ANALYZE SELECT name, salary FROM employees WHERE department = 'Sales';

-- Bad: Function on indexed column
EXPLAIN ANALYZE SELECT * FROM employees WHERE UPPER(department) = 'SALES';

-- Good: Match case in data
EXPLAIN ANALYZE SELECT * FROM employees WHERE department = 'Sales';

-- Bad: OR can prevent index use
EXPLAIN ANALYZE 
SELECT * FROM employees 
WHERE department = 'Sales' OR department = 'Marketing';

-- Good: Use IN
EXPLAIN ANALYZE 
SELECT * FROM employees 
WHERE department IN ('Sales', 'Marketing');
```

---

### Part 7: Viewing Index Usage

```sql
-- Check index usage statistics
SELECT 
    indexrelname AS index_name,
    relname AS table_name,
    idx_scan AS times_used,
    pg_size_pretty(pg_relation_size(indexrelid)) AS size
FROM pg_stat_user_indexes
ORDER BY idx_scan DESC;

-- Find unused indexes (candidates for removal)
SELECT 
    indexrelname AS index_name,
    relname AS table_name,
    idx_scan AS times_used
FROM pg_stat_user_indexes
WHERE idx_scan = 0
  AND indexrelname NOT LIKE 'pg_%';
```

---

## EXPLAIN Output Reference

| Term | Meaning |
|------|---------|
| Seq Scan | Sequential (full table) scan |
| Index Scan | Using index to find rows |
| Bitmap Index Scan | Index to bitmap then table |
| Hash Join | Join using hash table |
| Nested Loop | Join by looping through rows |
| Sort | Sorting data |
| Aggregate | GROUP BY / aggregation |

---

## Wrap-Up Discussion

- EXPLAIN shows query execution plans
- Indexes speed up reads but slow writes
- Foreign keys should usually have indexes
- Materialized views cache complex queries
- Profile before and after optimization

## Common Issues to Address

1. Over-indexing (every column indexed)
2. Not indexing foreign keys
3. Indexes on low-cardinality columns
4. Not refreshing materialized views

## Code Files Reference

See `code/08-optimization.sql` for the complete script.
