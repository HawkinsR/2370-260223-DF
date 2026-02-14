# Exercise: Database Performance Optimization Lab

## Overview

In this exercise, you will analyze and optimize a slow database. You'll use EXPLAIN to identify problems, create appropriate indexes, and implement other optimization strategies.

**Estimated Time:** 3 hours

---

## The Scenario

You've inherited a database that's running slowly. Users are complaining about long wait times. Your job is to:

1. Identify the performance bottlenecks
2. Create indexes to improve query performance
3. Implement other optimizations (views, query rewrites)
4. Measure and document improvements

---

## Setup: Create the Slow Database

Run this setup script to create a deliberately un-optimized database:

```sql
-- Create database
DROP DATABASE IF EXISTS slow_db;
CREATE DATABASE slow_db;
\c slow_db

-- Create tables WITHOUT indexes (deliberately slow)
CREATE TABLE customers (
    customer_id SERIAL PRIMARY KEY,
    name VARCHAR(100),
    email VARCHAR(100),
    city VARCHAR(50),
    country VARCHAR(50),
    created_at TIMESTAMP,
    is_active BOOLEAN DEFAULT true
);

CREATE TABLE products (
    product_id SERIAL PRIMARY KEY,
    name VARCHAR(100),
    category VARCHAR(50),
    price DECIMAL(10, 2),
    stock INTEGER
);

CREATE TABLE orders (
    order_id SERIAL PRIMARY KEY,
    customer_id INTEGER,  -- No FK constraint yet
    order_date TIMESTAMP,
    status VARCHAR(20),
    total_amount DECIMAL(10, 2)
);

CREATE TABLE order_items (
    item_id SERIAL PRIMARY KEY,
    order_id INTEGER,     -- No FK constraint yet
    product_id INTEGER,   -- No FK constraint yet
    quantity INTEGER,
    unit_price DECIMAL(10, 2)
);

-- Generate 100,000 customers
INSERT INTO customers (name, email, city, country, created_at, is_active)
SELECT 
    'Customer_' || i,
    'customer' || i || '@email.com',
    (ARRAY['New York', 'Los Angeles', 'Chicago', 'Houston', 'Phoenix', 
           'London', 'Paris', 'Tokyo', 'Sydney', 'Toronto'])[1 + (i % 10)],
    (ARRAY['USA', 'USA', 'USA', 'USA', 'USA', 
           'UK', 'France', 'Japan', 'Australia', 'Canada'])[1 + (i % 10)],
    NOW() - (random() * 1000)::integer * interval '1 day',
    random() > 0.1
FROM generate_series(1, 100000) AS i;

-- Generate 1,000 products
INSERT INTO products (name, category, price, stock)
SELECT 
    'Product_' || i,
    (ARRAY['Electronics', 'Clothing', 'Food', 'Books', 'Home'])[1 + (i % 5)],
    10 + (random() * 990)::numeric(10,2),
    (random() * 500)::integer
FROM generate_series(1, 1000) AS i;

-- Generate 500,000 orders
INSERT INTO orders (customer_id, order_date, status, total_amount)
SELECT 
    1 + (random() * 99999)::integer,
    NOW() - (random() * 730)::integer * interval '1 day',
    (ARRAY['pending', 'shipped', 'delivered', 'cancelled'])[1 + (i % 4)],
    (random() * 1000)::numeric(10,2)
FROM generate_series(1, 500000) AS i;

-- Generate 1,500,000 order items
INSERT INTO order_items (order_id, product_id, quantity, unit_price)
SELECT 
    1 + (random() * 499999)::integer,
    1 + (random() * 999)::integer,
    1 + (random() * 10)::integer,
    10 + (random() * 200)::numeric(10,2)
FROM generate_series(1, 1500000) AS i;

-- Check table sizes
SELECT 
    relname AS table_name,
    pg_size_pretty(pg_total_relation_size(relid)) AS total_size,
    n_live_tup AS row_count
FROM pg_catalog.pg_statio_user_tables
JOIN pg_stat_user_tables USING (relid)
ORDER BY pg_total_relation_size(relid) DESC;
```

---

## Part 1: Baseline Analysis (30 minutes)

### Task 1.1: Run Slow Queries

Execute each query and record the time:

**Query A:** Find all orders for a specific customer

```sql
EXPLAIN ANALYZE
SELECT * FROM orders WHERE customer_id = 12345;
```

Execution time: ______ ms
Scan type: ______

**Query B:** Join orders with customers

```sql
EXPLAIN ANALYZE
SELECT c.name, o.order_id, o.order_date, o.total_amount
FROM customers c
JOIN orders o ON c.customer_id = o.customer_id
WHERE c.country = 'USA'
ORDER BY o.order_date DESC
LIMIT 100;
```

Execution time: ______ ms
Scan type: ______

**Query C:** Calculate total sales per category

```sql
EXPLAIN ANALYZE
SELECT p.category, SUM(oi.quantity * oi.unit_price) AS total_sales
FROM products p
JOIN order_items oi ON p.product_id = oi.product_id
GROUP BY p.category;
```

Execution time: ______ ms
Scan type: ______

**Query D:** Find orders with all their items

```sql
EXPLAIN ANALYZE
SELECT o.order_id, COUNT(oi.item_id), SUM(oi.quantity * oi.unit_price)
FROM orders o
JOIN order_items oi ON o.order_id = oi.order_id
WHERE o.status = 'delivered'
GROUP BY o.order_id
HAVING SUM(oi.quantity * oi.unit_price) > 500;
```

Execution time: ______ ms
Scan type: ______

### Task 1.2: Identify Problems

Based on the EXPLAIN output, list the problems:

| Query | Problem Identified | Suggested Fix |
|-------|-------------------|---------------|
| A | | |
| B | | |
| C | | |
| D | | |

---

## Part 2: Create Indexes (45 minutes)

### Task 2.1: Foreign Key Indexes

Create indexes on foreign key columns:

```sql
-- Your indexes here
CREATE INDEX ...
CREATE INDEX ...
CREATE INDEX ...
```

### Task 2.2: Filter Column Indexes

Create indexes for frequently filtered columns:

```sql
-- Index for customer country
CREATE INDEX ...

-- Index for order status
CREATE INDEX ...

-- Index for product category
CREATE INDEX ...
```

### Task 2.3: Composite Indexes

Create composite indexes for common query patterns:

```sql
-- For queries filtering by status and date
CREATE INDEX ...

-- For queries joining and filtering
CREATE INDEX ...
```

### Task 2.4: Measure Improvement

Re-run each query and record the new times:

| Query | Before (ms) | After (ms) | Improvement |
|-------|-------------|------------|-------------|
| A | | | |
| B | | | |
| C | | | |
| D | | | |

---

## Part 3: Views for Complex Queries (30 minutes)

### Task 3.1: Create Views

Create views to simplify and potentially speed up common queries:

**View A:** Order summary with customer info

```sql
CREATE VIEW order_summary AS
SELECT 
    -- Your query here
;
```

**View B:** Product sales report

```sql
CREATE VIEW product_sales AS
SELECT 
    -- Your query here
;
```

### Task 3.2: Create Materialized View

Create a materialized view for the expensive category sales query:

```sql
CREATE MATERIALIZED VIEW category_sales AS
SELECT 
    -- Your query here
;

-- Create index on materialized view
CREATE INDEX ...
```

### Task 3.3: Compare Performance

```sql
-- Regular query
EXPLAIN ANALYZE
SELECT ... -- category sales

-- Materialized view
EXPLAIN ANALYZE
SELECT * FROM category_sales;
```

Time comparison: ______ ms vs ______ ms

---

## Part 4: Query Optimization (30 minutes)

### Task 4.1: Rewrite Slow Queries

**Original Query:** (slow)

```sql
SELECT * FROM customers 
WHERE email LIKE '%@email.com';
```

**Optimized Query:**

```sql
-- Your improved version
```

**Original Query:** (slow)

```sql
SELECT * FROM orders 
WHERE EXTRACT(YEAR FROM order_date) = 2024;
```

**Optimized Query:**

```sql
-- Your improved version using date range
```

### Task 4.2: Add Foreign Key Constraints

Now add proper foreign key constraints:

```sql
ALTER TABLE orders 
ADD CONSTRAINT fk_orders_customer 
FOREIGN KEY (customer_id) REFERENCES customers(customer_id);

-- Add more...
```

---

## Part 5: Analyze Index Usage (15 minutes)

### Task 5.1: Check Which Indexes Are Used

```sql
SELECT 
    indexrelname AS index_name,
    idx_scan AS times_scanned,
    idx_tup_read AS tuples_read,
    idx_tup_fetch AS tuples_fetched
FROM pg_stat_user_indexes
WHERE schemaname = 'public'
ORDER BY idx_scan DESC;
```

### Task 5.2: Find Unused Indexes

```sql
SELECT 
    indexrelname AS index_name,
    pg_size_pretty(pg_relation_size(indexrelid)) AS index_size
FROM pg_stat_user_indexes
WHERE idx_scan = 0
  AND schemaname = 'public';
```

### Task 5.3: Recommendations

Based on your analysis, what indexes would you:

**Keep:**

1. ________________
2. ________________

**Consider Removing:**

1. ________________

---

## Summary Report

Complete this optimization summary:

### Performance Improvements

| Metric | Before | After |
|--------|--------|-------|
| Query A time | | |
| Query B time | | |
| Query C time | | |
| Query D time | | |
| Total index size | | |

### Optimizations Applied

1. Indexes created: _____
2. Views created: _____
3. Queries rewritten: _____
4. Other changes: _____

### Lessons Learned

Write 2-3 sentences about what you learned:

---

## Submission Checklist

- [ ] All baseline queries recorded with times
- [ ] At least 5 indexes created
- [ ] At least 2 views created (including 1 materialized)
- [ ] 2 queries rewritten for better performance
- [ ] Index usage analyzed
- [ ] Summary report completed

---

## Evaluation Criteria

| Criterion | Points |
|-----------|--------|
| Baseline Analysis | 15 |
| Index Strategy | 30 |
| View Implementation | 20 |
| Query Optimization | 20 |
| Documentation | 15 |
| **Total** | **100** |
