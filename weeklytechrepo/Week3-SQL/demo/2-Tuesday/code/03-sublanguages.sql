-- Demo: SQL Sublanguages Complete Script
-- Run in PostgreSQL

-- Setup: Create demo database
DROP DATABASE IF EXISTS sublang_demo;
CREATE DATABASE sublang_demo;
\c sublang_demo

-- ============================================================
-- PART 1: DDL - Data Definition Language
-- Purpose: Define and modify database structure
-- ============================================================

-- CREATE: Build new structures
CREATE TABLE employees (
    emp_id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    department VARCHAR(50),
    salary DECIMAL(10,2) NOT NULL,
    email VARCHAR(100),
    hire_date DATE DEFAULT CURRENT_DATE
);

-- View the structure
\d employees

-- ALTER: Modify existing structures
ALTER TABLE employees ADD COLUMN phone VARCHAR(20);
ALTER TABLE employees ALTER COLUMN email SET NOT NULL;
ALTER TABLE employees DROP COLUMN phone;

-- ============================================================
-- PART 2: DML - Data Manipulation Language
-- Purpose: Add, modify, and remove data
-- ============================================================

-- INSERT: Add new data
INSERT INTO employees (name, department, salary, email)
VALUES ('Alice Smith', 'Engineering', 85000, 'alice@company.com');

INSERT INTO employees (name, department, salary, email)
VALUES 
    ('Bob Johnson', 'Sales', 65000, 'bob@company.com'),
    ('Carol Williams', 'Engineering', 92000, 'carol@company.com'),
    ('David Brown', 'Marketing', 70000, 'david@company.com'),
    ('Eve Davis', 'HR', 55000, 'eve@company.com');

-- UPDATE: Modify existing data
UPDATE employees 
SET salary = 95000 
WHERE name = 'Carol Williams';

UPDATE employees 
SET department = 'Senior Engineering' 
WHERE name = 'Alice Smith';

-- DELETE: Remove specific data
DELETE FROM employees WHERE name = 'David Brown';

-- ============================================================
-- PART 3: DQL - Data Query Language
-- Purpose: Retrieve and analyze data
-- ============================================================

-- Basic SELECT
SELECT * FROM employees;

-- Select specific columns
SELECT name, salary FROM employees;

-- Filter with WHERE
SELECT * FROM employees WHERE department LIKE '%Engineering%';

-- Sort with ORDER BY
SELECT * FROM employees ORDER BY salary DESC;

-- Aggregate functions
SELECT 
    department, 
    COUNT(*) AS employee_count,
    ROUND(AVG(salary), 2) AS avg_salary,
    MIN(salary) AS min_salary,
    MAX(salary) AS max_salary
FROM employees
GROUP BY department;

-- HAVING filters groups
SELECT department, AVG(salary) AS avg_salary
FROM employees
GROUP BY department
HAVING AVG(salary) > 60000;

-- ============================================================
-- PART 4: DCL - Data Control Language
-- Purpose: Manage permissions and access
-- ============================================================

-- Create a test user
CREATE USER report_user WITH PASSWORD 'demo_password';

-- GRANT: Give permissions
GRANT SELECT ON employees TO report_user;
GRANT INSERT, UPDATE ON employees TO report_user;

-- View grants
\dp employees

-- REVOKE: Remove permissions
REVOKE INSERT, UPDATE ON employees FROM report_user;
REVOKE ALL PRIVILEGES ON employees FROM report_user;

-- Clean up
DROP USER report_user;

-- ============================================================
-- PART 5: TCL - Transaction Control Language
-- Purpose: Control transaction boundaries
-- ============================================================

-- COMMIT example
BEGIN;
    INSERT INTO employees (name, department, salary, email)
    VALUES ('Frank Foster', 'IT', 60000, 'frank@company.com');
    
    UPDATE employees SET salary = salary * 1.05 WHERE department = 'Engineering';
COMMIT;

-- ROLLBACK example
BEGIN;
    DELETE FROM employees WHERE department = 'HR';
    -- Oops! Undo that
ROLLBACK;

-- Verify Eve is still there
SELECT * FROM employees WHERE department = 'HR';

-- SAVEPOINT example
BEGIN;
    INSERT INTO employees (name, department, salary, email) 
    VALUES ('Grace Green', 'IT', 62000, 'grace@company.com');
    SAVEPOINT after_grace;
    
    INSERT INTO employees (name, department, salary, email) 
    VALUES ('Henry Hall', 'IT', 61000, 'henry@company.com');
    
    -- Undo only Henry
    ROLLBACK TO SAVEPOINT after_grace;
    
    INSERT INTO employees (name, department, salary, email) 
    VALUES ('Ivan Ivanov', 'IT', 63000, 'ivan@company.com');
COMMIT;

-- Grace and Ivan exist, Henry doesn't
SELECT * FROM employees WHERE department = 'IT';

-- Final view of all data
SELECT * FROM employees ORDER BY department, name;
