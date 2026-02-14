# Demo: ERD Design for a Sample Application

## Overview

This demo covers designing an Entity-Relationship Diagram (ERD) for a simple e-commerce application. Students will learn to identify entities, define relationships, and translate business requirements into a visual data model. This is a **Conceptual** demo with optional implementation.

**Estimated Time:** 40 minutes

---

## Phase 1: The Concept (Whiteboard/Diagram)

**Time:** 30 minutes

### Business Scenario

"We're building an e-commerce platform. Customers can browse products, add them to a cart, and place orders. Each order can contain multiple products."

### Step 1: Identify Entities

**Instructor:** "What are the main 'things' in this system?"

Write on whiteboard as class suggests:

- Customers
- Products
- Orders
- (Later reveal: Order_Items as a junction table)

### Step 2: Identify Attributes

For each entity, ask: "What information do we need to store?"

```
CUSTOMERS                  PRODUCTS                 ORDERS
-----------               ----------               --------
customer_id (PK)          product_id (PK)          order_id (PK)
first_name                name                      customer_id (FK)
last_name                 description               order_date
email (UNIQUE)            price                     total_amount
phone                     stock_quantity            status
created_at                category
```

**Discussion Point:** "Why do we need a separate customer_id? Why not just use email?"

- Answer: Primary keys should be stable and never change.

### Step 3: Define Relationships

Draw connections between entities:

```
┌──────────────┐          ┌──────────────┐
│  CUSTOMERS   │          │   PRODUCTS   │
│              │          │              │
│ customer_id  │          │ product_id   │
│ name, email  │          │ name, price  │
└──────┬───────┘          └──────┬───────┘
       │                         │
       │ 1                       │ M
       │                         │
       ▼ M                       ▼ 1
┌──────────────┐          ┌──────────────┐
│    ORDERS    │──────────│ ORDER_ITEMS  │
│              │    1   M │              │
│ order_id     │          │ order_id(FK) │
│ customer_id  │          │ product_id(FK│
│ order_date   │          │ quantity     │
└──────────────┘          │ unit_price   │
                          └──────────────┘
```

### Step 4: Explain Multiplicity

- **Customer → Orders:** One customer can have MANY orders (1:M)
- **Orders → Order_Items:** One order can have MANY items (1:M)
- **Products → Order_Items:** One product can appear in MANY order items (1:M)
- **Result:** Customers and Products have a Many-to-Many relationship through Order_Items

### Key Questions for the Class

- "Why do we need the Order_Items table?" (Junction table for M:N)
- "Why store unit_price in Order_Items instead of just referencing Products?" (Prices change over time)
- "What happens if a customer is deleted?" (Referential integrity discussion)

### Open the Mermaid Diagram

Open `diagrams/ecommerce-erd.mermaid` to show the formal ERD notation.

---

## Phase 2: The Code (Implementation)

**Time:** 10 minutes

### Step 1: Create Tables from ERD

Open `code/02-ecommerce-schema.sql`:

```sql
-- Create customers table
CREATE TABLE customers (
    customer_id SERIAL PRIMARY KEY,
    first_name VARCHAR(50) NOT NULL,
    last_name VARCHAR(50) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    phone VARCHAR(20),
    created_at TIMESTAMP DEFAULT NOW()
);

-- Create products table
CREATE TABLE products (
    product_id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    description TEXT,
    price DECIMAL(10, 2) NOT NULL,
    stock_quantity INTEGER DEFAULT 0,
    category VARCHAR(50)
);

-- Create orders table (references customers)
CREATE TABLE orders (
    order_id SERIAL PRIMARY KEY,
    customer_id INTEGER REFERENCES customers(customer_id),
    order_date TIMESTAMP DEFAULT NOW(),
    total_amount DECIMAL(10, 2),
    status VARCHAR(20) DEFAULT 'pending'
);

-- Create order_items (junction table)
CREATE TABLE order_items (
    item_id SERIAL PRIMARY KEY,
    order_id INTEGER REFERENCES orders(order_id),
    product_id INTEGER REFERENCES products(product_id),
    quantity INTEGER NOT NULL,
    unit_price DECIMAL(10, 2) NOT NULL
);
```

### Step 2: Insert Sample Data

```sql
-- Add a customer
INSERT INTO customers (first_name, last_name, email)
VALUES ('Alice', 'Johnson', 'alice@email.com');

-- Add some products
INSERT INTO products (name, price, stock_quantity, category)
VALUES 
    ('Laptop', 999.99, 50, 'Electronics'),
    ('Mouse', 29.99, 200, 'Electronics'),
    ('Desk', 299.99, 30, 'Furniture');

-- Create an order
INSERT INTO orders (customer_id, total_amount)
VALUES (1, 1029.98);

-- Add items to the order
INSERT INTO order_items (order_id, product_id, quantity, unit_price)
VALUES 
    (1, 1, 1, 999.99),  -- 1 Laptop
    (1, 2, 1, 29.99);   -- 1 Mouse
```

### Step 3: Query Across Relationships

```sql
-- Show order with customer and items
SELECT 
    c.first_name || ' ' || c.last_name AS customer,
    o.order_id,
    p.name AS product,
    oi.quantity,
    oi.unit_price
FROM customers c
JOIN orders o ON c.customer_id = o.customer_id
JOIN order_items oi ON o.order_id = oi.order_id
JOIN products p ON oi.product_id = p.product_id;
```

---

## Wrap-Up Discussion

- **ERD First:** Always design before coding
- **Normalization:** Separate entities reduce redundancy
- **Foreign Keys:** Enforce referential integrity
- **Junction Tables:** Solve many-to-many relationships

## Common Issues to Address

1. Forgetting the junction table for M:N relationships
2. Not storing snapshot data (like unit_price) for historical accuracy
3. Circular references or overly complex relationships
4. Missing NOT NULL constraints on required fields

## Code Files Reference

- `code/02-ecommerce-schema.sql` - Complete schema creation script
- `diagrams/ecommerce-erd.mermaid` - Visual ERD diagram
