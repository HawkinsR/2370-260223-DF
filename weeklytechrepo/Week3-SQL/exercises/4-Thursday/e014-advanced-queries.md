# Collaborative Project: Advanced Queries Challenge

## Overview

This is a **Collaborative Project** where you will work in teams to solve complex query challenges involving joins, subqueries, and aggregates. Teams alternate between Driver (typing) and Navigator (guiding) roles.

**Format:** Pair Programming (teams of 2)
**Estimated Time:** 3-4 hours

---

## The Thursday Protocol

### Roles

**Driver:**

- Types the SQL queries
- Implements the Navigator's suggestions
- Asks clarifying questions

**Navigator:**

- Guides the approach and strategy
- Catches syntax errors
- Suggests optimizations

**Switch roles after each challenge!**

---

## Setup: The Company Database

Both team members should set up this database:

```sql
-- Create database
CREATE DATABASE company_challenge;
\c company_challenge

-- Departments
CREATE TABLE departments (
    dept_id SERIAL PRIMARY KEY,
    dept_name VARCHAR(50) NOT NULL,
    manager_id INTEGER,
    budget DECIMAL(12, 2),
    location VARCHAR(100)
);

-- Employees
CREATE TABLE employees (
    emp_id SERIAL PRIMARY KEY,
    first_name VARCHAR(50) NOT NULL,
    last_name VARCHAR(50) NOT NULL,
    email VARCHAR(100) UNIQUE,
    phone VARCHAR(20),
    hire_date DATE,
    job_title VARCHAR(100),
    salary DECIMAL(10, 2),
    commission_pct DECIMAL(3, 2),
    manager_id INTEGER REFERENCES employees(emp_id),
    dept_id INTEGER REFERENCES departments(dept_id)
);

-- Update departments with manager references
ALTER TABLE departments 
ADD CONSTRAINT fk_dept_manager FOREIGN KEY (manager_id) REFERENCES employees(emp_id);

-- Products
CREATE TABLE products (
    product_id SERIAL PRIMARY KEY,
    product_name VARCHAR(100) NOT NULL,
    category VARCHAR(50),
    unit_price DECIMAL(10, 2),
    stock_quantity INTEGER,
    reorder_level INTEGER
);

-- Customers
CREATE TABLE customers (
    customer_id SERIAL PRIMARY KEY,
    company_name VARCHAR(100),
    contact_name VARCHAR(100),
    contact_email VARCHAR(100),
    city VARCHAR(50),
    country VARCHAR(50),
    credit_limit DECIMAL(12, 2)
);

-- Orders
CREATE TABLE orders (
    order_id SERIAL PRIMARY KEY,
    customer_id INTEGER REFERENCES customers(customer_id),
    employee_id INTEGER REFERENCES employees(emp_id),
    order_date DATE,
    shipped_date DATE,
    ship_city VARCHAR(50),
    ship_country VARCHAR(50),
    freight DECIMAL(10, 2)
);

-- Order Details
CREATE TABLE order_details (
    detail_id SERIAL PRIMARY KEY,
    order_id INTEGER REFERENCES orders(order_id),
    product_id INTEGER REFERENCES products(product_id),
    unit_price DECIMAL(10, 2),
    quantity INTEGER,
    discount DECIMAL(3, 2) DEFAULT 0
);

-- Insert sample data (simplified)
INSERT INTO departments (dept_name, budget, location) VALUES
('Sales', 500000, 'New York'),
('Engineering', 800000, 'San Francisco'),
('Marketing', 300000, 'Chicago'),
('HR', 200000, 'New York'),
('Finance', 400000, 'New York');

INSERT INTO employees (first_name, last_name, email, hire_date, job_title, salary, commission_pct, dept_id) VALUES
('John', 'King', 'jking@co.com', '2015-01-15', 'CEO', 150000, NULL, NULL),
('Sarah', 'Chen', 'schen@co.com', '2016-03-20', 'Sales Director', 120000, 0.15, 1),
('Mike', 'Johnson', 'mjohnson@co.com', '2017-06-01', 'Engineering Manager', 130000, NULL, 2),
('Emily', 'Davis', 'edavis@co.com', '2018-02-15', 'Marketing Manager', 95000, NULL, 3),
('Chris', 'Wilson', 'cwilson@co.com', '2019-08-01', 'Sales Rep', 65000, 0.10, 1),
('Anna', 'Brown', 'abrown@co.com', '2019-09-15', 'Sales Rep', 62000, 0.10, 1),
('Tom', 'Lee', 'tlee@co.com', '2020-01-10', 'Developer', 85000, NULL, 2),
('Lisa', 'Garcia', 'lgarcia@co.com', '2020-03-01', 'Developer', 82000, NULL, 2),
('David', 'Martinez', 'dmartinez@co.com', '2020-06-01', 'Developer', 80000, NULL, 2),
('Amy', 'Taylor', 'ataylor@co.com', '2021-01-15', 'HR Specialist', 55000, NULL, 4);

-- Set managers
UPDATE employees SET manager_id = 1 WHERE job_title LIKE '%Director%' OR job_title LIKE '%Manager%';
UPDATE employees SET manager_id = 2 WHERE job_title = 'Sales Rep';
UPDATE employees SET manager_id = 3 WHERE job_title = 'Developer';

UPDATE departments SET manager_id = 2 WHERE dept_name = 'Sales';
UPDATE departments SET manager_id = 3 WHERE dept_name = 'Engineering';
UPDATE departments SET manager_id = 4 WHERE dept_name = 'Marketing';

INSERT INTO products (product_name, category, unit_price, stock_quantity, reorder_level) VALUES
('Laptop Pro', 'Electronics', 1299.99, 50, 10),
('Wireless Mouse', 'Electronics', 29.99, 200, 50),
('Office Chair', 'Furniture', 299.99, 30, 5),
('Standing Desk', 'Furniture', 599.99, 15, 3),
('Monitor 27"', 'Electronics', 449.99, 40, 8),
('Keyboard', 'Electronics', 79.99, 150, 30),
('Webcam HD', 'Electronics', 89.99, 80, 20),
('Notebook Pack', 'Supplies', 12.99, 500, 100);

INSERT INTO customers (company_name, contact_name, contact_email, city, country, credit_limit) VALUES
('Tech Corp', 'Bob Smith', 'bob@techcorp.com', 'New York', 'USA', 50000),
('Global Inc', 'Alice Wong', 'alice@global.com', 'Toronto', 'Canada', 75000),
('Euro Systems', 'Hans Mueller', 'hans@euro.com', 'Berlin', 'Germany', 60000),
('Pacific Ltd', 'Yuki Tanaka', 'yuki@pacific.com', 'Tokyo', 'Japan', 80000),
('Local Shop', 'Maria Garcia', 'maria@local.com', 'Miami', 'USA', 20000);

INSERT INTO orders (customer_id, employee_id, order_date, shipped_date, ship_city, ship_country, freight) VALUES
(1, 5, '2024-01-15', '2024-01-18', 'New York', 'USA', 25.50),
(2, 6, '2024-01-20', '2024-01-25', 'Toronto', 'Canada', 45.00),
(3, 5, '2024-02-01', '2024-02-05', 'Berlin', 'Germany', 65.00),
(1, 6, '2024-02-10', '2024-02-12', 'New York', 'USA', 20.00),
(4, 5, '2024-02-15', '2024-02-20', 'Tokyo', 'Japan', 85.00),
(2, 5, '2024-03-01', NULL, 'Toronto', 'Canada', 50.00),
(5, 6, '2024-03-10', '2024-03-12', 'Miami', 'USA', 15.00);

INSERT INTO order_details (order_id, product_id, unit_price, quantity, discount) VALUES
(1, 1, 1299.99, 2, 0.05),
(1, 2, 29.99, 5, 0),
(2, 3, 299.99, 3, 0.10),
(2, 4, 599.99, 1, 0),
(3, 1, 1299.99, 1, 0),
(3, 5, 449.99, 2, 0.05),
(4, 6, 79.99, 10, 0.15),
(5, 1, 1299.99, 5, 0.10),
(5, 7, 89.99, 10, 0),
(6, 2, 29.99, 20, 0.05),
(6, 8, 12.99, 50, 0.10),
(7, 8, 12.99, 100, 0);
```

---

## Challenge 1: Employee Hierarchy (Driver: Person A)

### Query 1.1

Show each employee with their direct manager's name:

```sql
-- Expected output: employee_name, job_title, manager_name
```

### Query 1.2

Find employees who earn more than their manager:

```sql
-- Expected output: employee_name, emp_salary, manager_name, mgr_salary
```

### Query 1.3

Show the complete management chain for any employee (use recursive CTE if you know it, or multiple self-joins):

```sql
-- Show at least 2 levels of management
```

---

## Challenge 2: Sales Analysis (Driver: Person B)

### Query 2.1

Calculate total sales per employee (quantity * unit_price - discount):

```sql
-- Expected output: employee_name, total_sales, order_count
```

### Query 2.2

Find the top 3 products by revenue:

```sql
-- Expected output: product_name, total_revenue, units_sold
```

### Query 2.3

Show monthly sales totals for 2024:

```sql
-- Expected output: month, total_sales, order_count
```

---

## Challenge 3: Subquery Challenges (Driver: Person A)

### Query 3.1

Find employees who have never made a sale:

```sql
-- Use a subquery, not a LEFT JOIN
```

### Query 3.2

Show products that have a unit price above the average:

```sql
-- Include how much above average each is
```

### Query 3.3

Find customers who have placed orders totaling more than the average customer:

```sql
-- Multi-level subquery challenge
```

---

## Challenge 4: Complex Joins (Driver: Person B)

### Query 4.1

Create a comprehensive order report:

```sql
-- Show: order_id, order_date, customer_name, employee_name, 
--       product_name, quantity, line_total
-- Order by date, then order_id
```

### Query 4.2

Find departments that have employees who have made sales, with totals:

```sql
-- Show: dept_name, employee_count, total_dept_sales
```

### Query 4.3

Show products that need reordering (stock below reorder level) along with their last order date:

```sql
-- Include products that have never been ordered
```

---

## Challenge 5: Transactions (Work Together!)

### Scenario

Process a new order: Customer "Tech Corp" ordering 3 Laptops and 10 Keyboards from employee Chris Wilson.

Write a complete transaction that:

```sql
BEGIN;

-- 1. Create the order

-- 2. Add the order details

-- 3. Update product stock levels

-- 4. Verify the changes

-- COMMIT or ROLLBACK?

COMMIT;
```

**Discussion Questions:**

- What could go wrong during this transaction?
- When would you ROLLBACK instead of COMMIT?
- How would you handle insufficient stock?

---

## Bonus Challenges

If you finish early, try:

1. **Pivot Table:** Show sales by category per month
2. **Running Total:** Calculate cumulative sales by date
3. **Rank:** Rank employees by their total sales within each department

---

## Submission

Create a single SQL file containing:

- All your queries with comments explaining your approach
- Any alternative solutions you discovered
- Notes on what you learned from your partner

---

## Evaluation Criteria

| Criterion | Points |
|-----------|--------|
| Query Correctness | 40 |
| Collaboration Evidence | 20 |
| Query Efficiency | 15 |
| Code Comments | 10 |
| Bonus Challenges | 15 |
| **Total** | **100** |
