# Demo: Database Setup and PostgreSQL Basics

## Overview

This demo covers installing PostgreSQL, creating a database, connecting with a SQL client, and running basic queries. This is a **Hybrid** demo combining conceptual understanding with hands-on implementation.

**Estimated Time:** 45 minutes

---

## Phase 1: The Concept (Whiteboard/Diagram)

**Time:** 15 minutes

### Open the Diagram

Open `diagrams/database-architecture.mermaid` to visualize the database architecture.

### Discussion Points

1. **Client-Server Model:** Explain how applications connect to the database server.
2. **Database vs Schema vs Table:** Draw the hierarchy of database objects.
3. **SQL Client Role:** Show how psql/pgAdmin sits between you and the database.

```
┌─────────────────────────────────────────────────────────────┐
│                    PostgreSQL Server                         │
│  ┌─────────────────────────────────────────────────────┐    │
│  │                   Database (company_db)              │    │
│  │  ┌─────────────────────────────────────────────┐    │    │
│  │  │              Schema (public)                 │    │    │
│  │  │  ┌─────────┐ ┌─────────┐ ┌─────────┐       │    │    │
│  │  │  │employees│ │products │ │ orders  │       │    │    │
│  │  │  └─────────┘ └─────────┘ └─────────┘       │    │    │
│  │  └─────────────────────────────────────────────┘    │    │
│  └─────────────────────────────────────────────────────┘    │
└─────────────────────────────────────────────────────────────┘
         ▲                    ▲                    ▲
         │                    │                    │
    ┌────┴────┐          ┌────┴────┐          ┌────┴────┐
    │  psql   │          │ pgAdmin │          │  App    │
    └─────────┘          └─────────┘          └─────────┘
```

### Key Questions for the Class

- "What's the difference between a database and a table?"
- "Why do we use schemas to organize tables?"
- "How is connecting to PostgreSQL similar to connecting to a website?"

---

## Phase 2: The Code (Live Implementation)

**Time:** 30 minutes

### Step 1: Verify PostgreSQL Installation

Open a terminal and check PostgreSQL is running:

```bash
# Check PostgreSQL version
psql --version

# Check service status (Windows)
pg_isready

# Alternative: Check if PostgreSQL process exists
```

**Instructor Note:** If not installed, walk through the installation process from postgresql.org.

### Step 2: Connect to PostgreSQL

```bash
# Connect as the default postgres user
psql -U postgres

# You'll be prompted for the password you set during installation
```

### Step 3: Explore the Server

```sql
-- List all databases
\l

-- Show current connection info
\conninfo

-- List users/roles
\du
```

**Discussion:** Explain these are "meta-commands" specific to psql, not standard SQL.

### Step 4: Create a New Database

```sql
-- Create our training database
CREATE DATABASE training_db;

-- List databases again to see our new one
\l

-- Connect to the new database
\c training_db
```

### Step 5: Create Your First Table

```sql
-- Create a simple employees table
CREATE TABLE employees (
    employee_id SERIAL PRIMARY KEY,
    first_name VARCHAR(50) NOT NULL,
    last_name VARCHAR(50) NOT NULL,
    email VARCHAR(100) UNIQUE,
    hire_date DATE DEFAULT CURRENT_DATE,
    salary DECIMAL(10, 2)
);

-- View the table structure
\d employees

-- List all tables
\dt
```

**Instructor Note:** Pause to explain each column definition and constraint.

### Step 6: Insert Sample Data

```sql
-- Insert your first employee
INSERT INTO employees (first_name, last_name, email, salary)
VALUES ('Alice', 'Smith', 'alice@company.com', 75000.00);

-- Insert more employees
INSERT INTO employees (first_name, last_name, email, salary)
VALUES 
    ('Bob', 'Johnson', 'bob@company.com', 65000.00),
    ('Carol', 'Williams', 'carol@company.com', 80000.00),
    ('David', 'Brown', 'david@company.com', 70000.00);
```

### Step 7: Query the Data

```sql
-- Select all employees
SELECT * FROM employees;

-- Select specific columns
SELECT first_name, last_name, salary FROM employees;

-- Filter with WHERE
SELECT * FROM employees WHERE salary > 70000;

-- Order results
SELECT * FROM employees ORDER BY salary DESC;
```

### Step 8: Using pgAdmin (Optional Visual Tool)

1. Open pgAdmin from the Start menu
2. Connect to your local PostgreSQL server
3. Navigate to: Servers → PostgreSQL → Databases → training_db → Schemas → public → Tables
4. Right-click employees → View/Edit Data → All Rows

**Instructor Note:** Show how the same operations work in a graphical interface.

### Step 9: Clean Up (Optional)

```sql
-- Exit psql
\q

-- Or drop the database if you want to start fresh
-- (Connect to a different database first)
-- DROP DATABASE training_db;
```

---

## Wrap-Up Discussion

- **PostgreSQL:** Powerful, open-source, ACID-compliant database
- **psql:** Command-line client for direct database interaction
- **pgAdmin:** Visual tool for database management
- **SQL:** The language we use to communicate with the database

## Common Issues to Address

1. Forgetting the semicolon at the end of SQL statements
2. Connection errors: Check PostgreSQL service is running
3. Permission denied: May need to run as postgres user
4. Database already exists: Use DROP DATABASE or choose a different name

## Code Files Reference

See `code/01-setup.sql` for the complete SQL script from this demo.
