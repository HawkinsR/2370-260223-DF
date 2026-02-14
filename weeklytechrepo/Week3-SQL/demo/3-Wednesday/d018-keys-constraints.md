# Demo: Keys and Constraints in Practice

## Overview

This demo covers creating tables with various keys and constraints. Students will see how constraints enforce data integrity at the database level. This is a **Hybrid** demo combining conceptual understanding with hands-on implementation.

**Estimated Time:** 45 minutes

---

## Phase 1: The Concept (Whiteboard/Diagram)

**Time:** 15 minutes

### The Constraint Hierarchy

Draw on whiteboard:

```
                    ┌─────────────────────────────────────┐
                    │         DATA INTEGRITY              │
                    │   "The database protects itself"    │
                    └─────────────────────────────────────┘
                                      │
        ┌─────────────────────────────┼─────────────────────────────┐
        │                             │                             │
        ▼                             ▼                             ▼
   ┌─────────────┐            ┌─────────────┐            ┌─────────────┐
   │   Entity    │            │  Referential │            │   Domain    │
   │  Integrity  │            │  Integrity   │            │  Integrity  │
   └─────────────┘            └─────────────┘            └─────────────┘
        │                             │                             │
   PRIMARY KEY                   FOREIGN KEY                   CHECK
   UNIQUE                        CASCADE                        NOT NULL
                                                               DEFAULT
                                                               Data Types
```

### Key Types Explained

| Key Type | Purpose | Example |
|----------|---------|---------|
| Primary Key | Unique row identifier | employee_id |
| Foreign Key | Reference to another table | department_id |
| Unique Key | Non-null uniqueness | email |
| Composite Key | Multi-column key | (order_id, product_id) |

### Key Questions for the Class

- "Why can't we just use names as primary keys?"
- "What happens if you try to insert a duplicate primary key?"
- "Who enforces constraints - the application or the database?"

---

## Phase 2: The Code (Live Implementation)

**Time:** 30 minutes

### Setup

```sql
DROP DATABASE IF EXISTS constraints_demo;
CREATE DATABASE constraints_demo;
\c constraints_demo
```

---

### Part 1: Primary Key Constraints

```sql
-- Simple primary key
CREATE TABLE departments (
    department_id SERIAL PRIMARY KEY,
    name VARCHAR(50) NOT NULL
);

-- Test it
INSERT INTO departments (name) VALUES ('Engineering');
INSERT INTO departments (name) VALUES ('Sales');
SELECT * FROM departments;

-- Try to violate PK (this fails)
INSERT INTO departments (department_id, name) VALUES (1, 'Duplicate');
-- ERROR: duplicate key value violates unique constraint
```

---

### Part 2: Composite Primary Key

```sql
-- Junction table with composite PK
CREATE TABLE project_assignments (
    employee_id INTEGER,
    project_id INTEGER,
    assigned_date DATE DEFAULT CURRENT_DATE,
    role VARCHAR(50),
    PRIMARY KEY (employee_id, project_id)  -- Composite key
);

-- Insert assignments
INSERT INTO project_assignments (employee_id, project_id, role)
VALUES (1, 100, 'Lead');
INSERT INTO project_assignments (employee_id, project_id, role)
VALUES (1, 101, 'Member');  -- Same employee, different project: OK
INSERT INTO project_assignments (employee_id, project_id, role)
VALUES (2, 100, 'Member');  -- Same project, different employee: OK

-- This fails (duplicate combination)
INSERT INTO project_assignments (employee_id, project_id, role)
VALUES (1, 100, 'Reviewer');  -- ERROR: already assigned
```

---

### Part 3: Foreign Key Constraints

```sql
-- Create employees with FK to departments
CREATE TABLE employees (
    employee_id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    department_id INTEGER REFERENCES departments(department_id),
    salary DECIMAL(10, 2) CHECK (salary > 0)
);

-- Insert valid data
INSERT INTO employees (name, email, department_id, salary)
VALUES ('Alice', 'alice@company.com', 1, 85000);

-- Try invalid department (this fails)
INSERT INTO employees (name, email, department_id, salary)
VALUES ('Bob', 'bob@company.com', 999, 70000);
-- ERROR: insert or update violates foreign key constraint

-- Valid insert
INSERT INTO employees (name, email, department_id, salary)
VALUES ('Bob', 'bob@company.com', 2, 70000);
```

---

### Part 4: NOT NULL and DEFAULT Constraints

```sql
CREATE TABLE orders (
    order_id SERIAL PRIMARY KEY,
    customer_name VARCHAR(100) NOT NULL,  -- Required
    order_date TIMESTAMP DEFAULT NOW(),   -- Has default
    status VARCHAR(20) DEFAULT 'pending',
    total_amount DECIMAL(10, 2)           -- Optional (can be NULL)
);

-- Minimal insert (uses defaults)
INSERT INTO orders (customer_name) VALUES ('Alice');
SELECT * FROM orders;  -- Note default values

-- Full insert
INSERT INTO orders (customer_name, status, total_amount)
VALUES ('Bob', 'shipped', 149.99);

-- Try to violate NOT NULL
INSERT INTO orders (order_date) VALUES (NOW());
-- ERROR: null value in column "customer_name" violates not-null constraint
```

---

### Part 5: CHECK Constraints

```sql
CREATE TABLE products (
    product_id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    price DECIMAL(10, 2) CHECK (price >= 0),
    stock INTEGER CHECK (stock >= 0),
    category VARCHAR(50),
    CONSTRAINT valid_category CHECK (
        category IN ('Electronics', 'Clothing', 'Food', 'Other')
    )
);

-- Valid inserts
INSERT INTO products (name, price, stock, category)
VALUES ('Laptop', 999.99, 50, 'Electronics');

-- Violate price check
INSERT INTO products (name, price, stock, category)
VALUES ('Free Item', -10, 100, 'Other');
-- ERROR: new row violates check constraint

-- Violate category check
INSERT INTO products (name, price, stock, category)
VALUES ('Book', 19.99, 100, 'Books');
-- ERROR: new row violates check constraint "valid_category"
```

---

### Part 6: CASCADE Actions

```sql
-- Create parent table
CREATE TABLE categories (
    category_id SERIAL PRIMARY KEY,
    name VARCHAR(50) NOT NULL
);

-- Create child with CASCADE
CREATE TABLE items (
    item_id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    category_id INTEGER REFERENCES categories(category_id)
        ON DELETE CASCADE
        ON UPDATE CASCADE
);

-- Insert data
INSERT INTO categories (name) VALUES ('Electronics'), ('Books');
INSERT INTO items (name, category_id) VALUES 
    ('Laptop', 1), ('Phone', 1), ('Novel', 2);

SELECT * FROM items;

-- Update parent - children update automatically
UPDATE categories SET category_id = 100 WHERE category_id = 1;
SELECT * FROM items;  -- Notice category_id changed

-- Delete parent - children deleted automatically
DELETE FROM categories WHERE category_id = 100;
SELECT * FROM items;  -- Electronics items are gone!
```

**Warning:** CASCADE can be dangerous. Discuss when to use vs. RESTRICT/SET NULL.

---

### Part 7: Named Constraints

```sql
CREATE TABLE accounts (
    account_id SERIAL PRIMARY KEY,
    username VARCHAR(50) 
        CONSTRAINT uq_username UNIQUE 
        CONSTRAINT nn_username NOT NULL,
    email VARCHAR(100) 
        CONSTRAINT uq_email UNIQUE,
    balance DECIMAL(10, 2) 
        CONSTRAINT chk_balance CHECK (balance >= 0)
        CONSTRAINT df_balance DEFAULT 0
);

-- View constraints
\d accounts

-- Named constraints give better error messages
INSERT INTO accounts (username, balance) VALUES ('alice', -100);
-- ERROR: new row violates check constraint "chk_balance"
```

---

## Constraint Quick Reference

| Constraint | Purpose | Syntax |
|------------|---------|--------|
| PRIMARY KEY | Unique identifier | `column_name datatype PRIMARY KEY` |
| FOREIGN KEY | Reference another table | `REFERENCES table(column)` |
| UNIQUE | No duplicate values | `column_name datatype UNIQUE` |
| NOT NULL | Value required | `column_name datatype NOT NULL` |
| CHECK | Custom validation | `CHECK (condition)` |
| DEFAULT | Fallback value | `DEFAULT value` |

---

## Wrap-Up Discussion

- Constraints protect data integrity at the database level
- Primary keys uniquely identify rows
- Foreign keys maintain referential integrity
- CHECK constraints enforce business rules
- Named constraints improve error messages

## Common Issues to Address

1. Forgetting to create parent table before child table
2. Misunderstanding CASCADE (can cause unexpected deletes)
3. Not naming constraints (harder to debug)
4. Over-constraining tables (makes inserts difficult)

## Code Files Reference

See `code/04-keys-constraints.sql` for the complete script.
