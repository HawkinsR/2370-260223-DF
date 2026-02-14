-- Demo: Database Setup SQL Script
-- Run these commands in psql or pgAdmin

-- Step 1: Create the database
CREATE DATABASE training_db;

-- Step 2: Connect to the database (in psql: \c training_db)

-- Step 3: Create the employees table
CREATE TABLE employees (
    employee_id SERIAL PRIMARY KEY,
    first_name VARCHAR(50) NOT NULL,
    last_name VARCHAR(50) NOT NULL,
    email VARCHAR(100) UNIQUE,
    hire_date DATE DEFAULT CURRENT_DATE,
    salary DECIMAL(10, 2)
);

-- Step 4: Insert sample data
INSERT INTO employees (first_name, last_name, email, salary)
VALUES ('Alice', 'Smith', 'alice@company.com', 75000.00);

INSERT INTO employees (first_name, last_name, email, salary)
VALUES 
    ('Bob', 'Johnson', 'bob@company.com', 65000.00),
    ('Carol', 'Williams', 'carol@company.com', 80000.00),
    ('David', 'Brown', 'david@company.com', 70000.00);

-- Step 5: Query examples
SELECT * FROM employees;

SELECT first_name, last_name, salary FROM employees;

SELECT * FROM employees WHERE salary > 70000;

SELECT * FROM employees ORDER BY salary DESC;
