# Demo: Database Normalization Step by Step

## Overview

This demo takes a denormalized dataset and normalizes it through 1NF, 2NF, and 3NF. Students will see how normalization reduces redundancy and improves data integrity. This is a **Conceptual** demo with implementation.

**Estimated Time:** 40 minutes

---

## Phase 1: The Concept (Whiteboard/Diagram)

**Time:** 15 minutes

### The Problem: Denormalized Data

Draw this "messy" table on the whiteboard:

```
┌──────────────────────────────────────────────────────────────────────────────────┐
│                              ORDERS_DENORMALIZED                                  │
├────────┬────────────┬───────────────┬─────────────┬──────────┬───────┬───────────┤
│order_id│customer    │customer_email │product      │product   │qty    │product    │
│        │name        │               │names        │prices    │       │categories │
├────────┼────────────┼───────────────┼─────────────┼──────────┼───────┼───────────┤
│ 1      │ Alice      │alice@mail.com │Laptop,Mouse │999,29    │1,2    │Elec,Elec  │
│ 2      │ Bob        │bob@mail.com   │Desk         │299       │1      │Furniture  │
│ 3      │ Alice      │alice@mail.com │Chair,Lamp   │199,49    │2,1    │Furn,Elec  │
└────────┴────────────┴───────────────┴─────────────┴──────────┴───────┴───────────┘
```

### The Problems

Ask the class to identify issues:

1. **Repeating data:** Alice appears twice with same email
2. **Multi-valued columns:** product_names has comma-separated values
3. **Update anomalies:** Change Alice's email? Must update multiple rows
4. **Delete anomalies:** Delete order 2? Lose all info about Bob

### Normalization Goals

```
Denormalized  →  1NF  →  2NF  →  3NF
(Messy)         (No     (No      (No
                 multi-  partial  transitive
                 valued) depend)  depend)
```

---

## Phase 2: The Code (Implementation)

**Time:** 25 minutes

### Setup: Create Denormalized Data

```sql
DROP DATABASE IF EXISTS normalization_demo;
CREATE DATABASE normalization_demo;
\c normalization_demo

-- Start with denormalized table
CREATE TABLE orders_denormalized (
    order_id INTEGER,
    customer_name VARCHAR(100),
    customer_email VARCHAR(100),
    customer_phone VARCHAR(20),
    product_names TEXT,       -- Comma-separated
    product_prices TEXT,      -- Comma-separated
    quantities TEXT,          -- Comma-separated
    product_categories TEXT   -- Comma-separated
);

INSERT INTO orders_denormalized VALUES
(1, 'Alice Smith', 'alice@mail.com', '555-1111', 'Laptop,Mouse', '999.99,29.99', '1,2', 'Electronics,Electronics'),
(2, 'Bob Johnson', 'bob@mail.com', '555-2222', 'Desk', '299.99', '1', 'Furniture'),
(3, 'Alice Smith', 'alice@mail.com', '555-1111', 'Chair,Lamp', '199.99,49.99', '2,1', 'Furniture,Electronics'),
(4, 'Carol Davis', 'carol@mail.com', '555-3333', 'Mouse,Keyboard', '29.99,79.99', '1,1', 'Electronics,Electronics');

SELECT * FROM orders_denormalized;
```

**Discussion:** Point out the problems (redundancy, multi-valued fields).

---

### Step 1: First Normal Form (1NF)

**Rule:** No repeating groups or multi-valued columns.

```sql
-- Break out into separate rows (no comma-separated values)
CREATE TABLE orders_1nf (
    order_id INTEGER,
    customer_name VARCHAR(100),
    customer_email VARCHAR(100),
    customer_phone VARCHAR(20),
    product_name VARCHAR(100),
    product_price DECIMAL(10,2),
    quantity INTEGER,
    product_category VARCHAR(50)
);

INSERT INTO orders_1nf VALUES
-- Order 1: Alice's two items
(1, 'Alice Smith', 'alice@mail.com', '555-1111', 'Laptop', 999.99, 1, 'Electronics'),
(1, 'Alice Smith', 'alice@mail.com', '555-1111', 'Mouse', 29.99, 2, 'Electronics'),
-- Order 2: Bob's one item
(2, 'Bob Johnson', 'bob@mail.com', '555-2222', 'Desk', 299.99, 1, 'Furniture'),
-- Order 3: Alice's two items
(3, 'Alice Smith', 'alice@mail.com', '555-1111', 'Chair', 199.99, 2, 'Furniture'),
(3, 'Alice Smith', 'alice@mail.com', '555-1111', 'Lamp', 49.99, 1, 'Electronics'),
-- Order 4: Carol's two items
(4, 'Carol Davis', 'carol@mail.com', '555-3333', 'Mouse', 29.99, 1, 'Electronics'),
(4, 'Carol Davis', 'carol@mail.com', '555-3333', 'Keyboard', 79.99, 1, 'Electronics');

SELECT * FROM orders_1nf;
```

**Problem remaining:** Customer info is duplicated for each order item.

---

### Step 2: Second Normal Form (2NF)

**Rule:** Remove partial dependencies. All non-key columns must depend on the WHOLE primary key.

```sql
-- Separate customer data from order data
CREATE TABLE customers_2nf (
    customer_id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    phone VARCHAR(20)
);

CREATE TABLE orders_2nf (
    order_id SERIAL PRIMARY KEY,
    customer_id INTEGER REFERENCES customers_2nf(customer_id),
    order_date TIMESTAMP DEFAULT NOW()
);

CREATE TABLE order_items_2nf (
    order_item_id SERIAL PRIMARY KEY,
    order_id INTEGER REFERENCES orders_2nf(order_id),
    product_name VARCHAR(100),
    product_price DECIMAL(10,2),
    quantity INTEGER,
    product_category VARCHAR(50)
);

-- Insert customers
INSERT INTO customers_2nf (name, email, phone) VALUES
('Alice Smith', 'alice@mail.com', '555-1111'),
('Bob Johnson', 'bob@mail.com', '555-2222'),
('Carol Davis', 'carol@mail.com', '555-3333');

-- Insert orders
INSERT INTO orders_2nf (order_id, customer_id) VALUES
(1, 1), (2, 2), (3, 1), (4, 3);

-- Insert order items
INSERT INTO order_items_2nf (order_id, product_name, product_price, quantity, product_category) VALUES
(1, 'Laptop', 999.99, 1, 'Electronics'),
(1, 'Mouse', 29.99, 2, 'Electronics'),
(2, 'Desk', 299.99, 1, 'Furniture'),
(3, 'Chair', 199.99, 2, 'Furniture'),
(3, 'Lamp', 49.99, 1, 'Electronics'),
(4, 'Mouse', 29.99, 1, 'Electronics'),
(4, 'Keyboard', 79.99, 1, 'Electronics');

-- Check the data
SELECT c.name, c.email, o.order_id, oi.product_name, oi.quantity
FROM customers_2nf c
JOIN orders_2nf o ON c.customer_id = o.customer_id
JOIN order_items_2nf oi ON o.order_id = oi.order_id;
```

**Problem remaining:** Product details (name, price, category) are repeated.

---

### Step 3: Third Normal Form (3NF)

**Rule:** Remove transitive dependencies. No non-key column should depend on another non-key column.

```sql
-- Final normalized structure
CREATE TABLE customers (
    customer_id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    phone VARCHAR(20)
);

CREATE TABLE categories (
    category_id SERIAL PRIMARY KEY,
    name VARCHAR(50) UNIQUE NOT NULL
);

CREATE TABLE products (
    product_id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    price DECIMAL(10,2) NOT NULL,
    category_id INTEGER REFERENCES categories(category_id)
);

CREATE TABLE orders (
    order_id SERIAL PRIMARY KEY,
    customer_id INTEGER REFERENCES customers(customer_id),
    order_date TIMESTAMP DEFAULT NOW()
);

CREATE TABLE order_items (
    order_item_id SERIAL PRIMARY KEY,
    order_id INTEGER REFERENCES orders(order_id),
    product_id INTEGER REFERENCES products(product_id),
    quantity INTEGER NOT NULL,
    unit_price DECIMAL(10,2) NOT NULL  -- Snapshot at time of order
);

-- Insert normalized data
INSERT INTO customers (name, email, phone) VALUES
('Alice Smith', 'alice@mail.com', '555-1111'),
('Bob Johnson', 'bob@mail.com', '555-2222'),
('Carol Davis', 'carol@mail.com', '555-3333');

INSERT INTO categories (name) VALUES
('Electronics'), ('Furniture');

INSERT INTO products (name, price, category_id) VALUES
('Laptop', 999.99, 1),
('Mouse', 29.99, 1),
('Keyboard', 79.99, 1),
('Lamp', 49.99, 1),
('Desk', 299.99, 2),
('Chair', 199.99, 2);

INSERT INTO orders (order_id, customer_id) VALUES
(1, 1), (2, 2), (3, 1), (4, 3);

INSERT INTO order_items (order_id, product_id, quantity, unit_price) VALUES
(1, 1, 1, 999.99), (1, 2, 2, 29.99),
(2, 5, 1, 299.99),
(3, 6, 2, 199.99), (3, 4, 1, 49.99),
(4, 2, 1, 29.99), (4, 3, 1, 79.99);
```

---

### Verify Normalized Structure

```sql
-- Full order details with JOINs
SELECT 
    c.name AS customer,
    o.order_id,
    p.name AS product,
    cat.name AS category,
    oi.quantity,
    oi.unit_price,
    (oi.quantity * oi.unit_price) AS line_total
FROM customers c
JOIN orders o ON c.customer_id = o.customer_id
JOIN order_items oi ON o.order_id = oi.order_id
JOIN products p ON oi.product_id = p.product_id
JOIN categories cat ON p.category_id = cat.category_id
ORDER BY o.order_id, oi.order_item_id;
```

---

## Normalization Summary

| Form | Rule | Action |
|------|------|--------|
| 1NF | No repeating groups | Split multi-valued columns into rows |
| 2NF | No partial dependencies | Move data to its own table if it doesn't need the whole key |
| 3NF | No transitive dependencies | If A→B→C, separate B and C |

---

## Wrap-Up Discussion

- Normalization reduces redundancy and update anomalies
- Each normal form builds on the previous one
- Trade-off: More tables = more JOINs (but better integrity)
- Consider denormalization for read-heavy applications

## Code Files Reference

See `code/05-normalization.sql` for the complete script.
