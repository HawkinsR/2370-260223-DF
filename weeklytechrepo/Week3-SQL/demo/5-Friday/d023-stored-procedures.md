# Demo: Stored Procedures and Functions

## Overview

This demo covers creating and using stored procedures and user-defined functions in PostgreSQL. Students will learn the difference between procedures and functions, and when to use each. This is a **Hybrid** demo combining conceptual understanding with hands-on implementation.

**Estimated Time:** 45 minutes

---

## Phase 1: The Concept (Whiteboard/Diagram)

**Time:** 10 minutes

### Procedures vs Functions

```
┌────────────────────────────┐     ┌────────────────────────────┐
│     STORED PROCEDURE       │     │         FUNCTION           │
├────────────────────────────┤     ├────────────────────────────┤
│ - Can modify data          │     │ - Returns a value          │
│ - No return value          │     │ - Can be used in SELECT    │
│ - CALL to execute          │     │ - Called inline            │
│ - Transaction control      │     │ - No transaction control   │
│ - Multiple OUT params      │     │ - Single return (or table) │
├────────────────────────────┤     ├────────────────────────────┤
│ CALL transfer_funds(...)   │     │ SELECT get_balance(1)      │
└────────────────────────────┘     └────────────────────────────┘
```

### When to Use Each

| Use Case | Procedure | Function |
|----------|-----------|----------|
| Complex business logic | ✓ | |
| Return single value | | ✓ |
| Use in SELECT/WHERE | | ✓ |
| Transaction management | ✓ | |
| Side effects (INSERT/UPDATE) | ✓ | (possible but not ideal) |

---

## Phase 2: The Code (Implementation)

**Time:** 35 minutes

### Setup

```sql
DROP DATABASE IF EXISTS procedures_demo;
CREATE DATABASE procedures_demo;
\c procedures_demo

-- Create sample tables
CREATE TABLE accounts (
    account_id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    balance DECIMAL(10, 2) NOT NULL DEFAULT 0 CHECK (balance >= 0)
);

CREATE TABLE transactions (
    txn_id SERIAL PRIMARY KEY,
    from_account INTEGER,
    to_account INTEGER,
    amount DECIMAL(10, 2),
    txn_date TIMESTAMP DEFAULT NOW(),
    description VARCHAR(200)
);

-- Insert sample data
INSERT INTO accounts (name, balance) VALUES
('Alice', 1000.00),
('Bob', 500.00),
('Carol', 1500.00);

SELECT * FROM accounts;
```

---

### Part 1: Simple Functions

```sql
-- Function to get account balance
CREATE OR REPLACE FUNCTION get_balance(p_account_id INTEGER)
RETURNS DECIMAL AS $$
BEGIN
    RETURN (
        SELECT balance 
        FROM accounts 
        WHERE account_id = p_account_id
    );
END;
$$ LANGUAGE plpgsql;

-- Use the function
SELECT get_balance(1);  -- Returns 1000.00

-- Use in queries
SELECT name, get_balance(account_id) AS balance
FROM accounts;

-- Function with calculation
CREATE OR REPLACE FUNCTION calculate_interest(
    p_account_id INTEGER,
    p_rate DECIMAL
)
RETURNS DECIMAL AS $$
DECLARE
    current_balance DECIMAL;
BEGIN
    SELECT balance INTO current_balance
    FROM accounts
    WHERE account_id = p_account_id;
    
    RETURN current_balance * p_rate / 100;
END;
$$ LANGUAGE plpgsql;

-- Calculate 5% interest on each account
SELECT name, balance, calculate_interest(account_id, 5) AS interest
FROM accounts;
```

---

### Part 2: Table-Returning Functions

```sql
-- Function that returns multiple rows
CREATE OR REPLACE FUNCTION get_accounts_above(p_min_balance DECIMAL)
RETURNS TABLE (
    account_id INTEGER,
    name VARCHAR,
    balance DECIMAL
) AS $$
BEGIN
    RETURN QUERY
    SELECT a.account_id, a.name, a.balance
    FROM accounts a
    WHERE a.balance >= p_min_balance
    ORDER BY a.balance DESC;
END;
$$ LANGUAGE plpgsql;

-- Use it like a table
SELECT * FROM get_accounts_above(700);

-- With other queries
SELECT * FROM get_accounts_above(500)
WHERE name LIKE 'A%';
```

---

### Part 3: Stored Procedures

```sql
-- Procedure to transfer funds
CREATE OR REPLACE PROCEDURE transfer_funds(
    p_from_account INTEGER,
    p_to_account INTEGER,
    p_amount DECIMAL,
    p_description VARCHAR DEFAULT 'Transfer'
)
LANGUAGE plpgsql AS $$
DECLARE
    source_balance DECIMAL;
BEGIN
    -- Check source balance
    SELECT balance INTO source_balance
    FROM accounts
    WHERE account_id = p_from_account;
    
    IF source_balance < p_amount THEN
        RAISE EXCEPTION 'Insufficient funds. Balance: %, Requested: %', 
            source_balance, p_amount;
    END IF;
    
    -- Debit source account
    UPDATE accounts
    SET balance = balance - p_amount
    WHERE account_id = p_from_account;
    
    -- Credit destination account
    UPDATE accounts
    SET balance = balance + p_amount
    WHERE account_id = p_to_account;
    
    -- Log the transaction
    INSERT INTO transactions (from_account, to_account, amount, description)
    VALUES (p_from_account, p_to_account, p_amount, p_description);
    
    -- Commit is implicit at end
END;
$$;

-- Test successful transfer
SELECT * FROM accounts;
CALL transfer_funds(1, 2, 200.00, 'Payment for lunch');
SELECT * FROM accounts;
SELECT * FROM transactions;

-- Test failed transfer (insufficient funds)
CALL transfer_funds(2, 1, 10000.00);
-- ERROR: Insufficient funds
```

---

### Part 4: Procedures with OUT Parameters

```sql
-- Procedure with output parameters
CREATE OR REPLACE PROCEDURE get_account_summary(
    p_account_id INTEGER,
    OUT p_name VARCHAR,
    OUT p_balance DECIMAL,
    OUT p_txn_count INTEGER
)
LANGUAGE plpgsql AS $$
BEGIN
    -- Get account details
    SELECT name, balance INTO p_name, p_balance
    FROM accounts
    WHERE account_id = p_account_id;
    
    -- Count transactions
    SELECT COUNT(*) INTO p_txn_count
    FROM transactions
    WHERE from_account = p_account_id 
       OR to_account = p_account_id;
END;
$$;

-- Call it
CALL get_account_summary(1, NULL, NULL, NULL);

-- Or capture results
DO $$
DECLARE
    v_name VARCHAR;
    v_balance DECIMAL;
    v_txn_count INTEGER;
BEGIN
    CALL get_account_summary(1, v_name, v_balance, v_txn_count);
    RAISE NOTICE 'Name: %, Balance: %, Transactions: %', 
        v_name, v_balance, v_txn_count;
END;
$$;
```

---

### Part 5: Triggers with Functions

```sql
-- Create audit table
CREATE TABLE audit_log (
    log_id SERIAL PRIMARY KEY,
    table_name VARCHAR(50),
    action VARCHAR(10),
    old_data JSONB,
    new_data JSONB,
    changed_at TIMESTAMP DEFAULT NOW(),
    changed_by VARCHAR(100) DEFAULT current_user
);

-- Trigger function
CREATE OR REPLACE FUNCTION audit_account_changes()
RETURNS TRIGGER AS $$
BEGIN
    IF TG_OP = 'INSERT' THEN
        INSERT INTO audit_log (table_name, action, new_data)
        VALUES ('accounts', 'INSERT', to_jsonb(NEW));
        RETURN NEW;
    ELSIF TG_OP = 'UPDATE' THEN
        INSERT INTO audit_log (table_name, action, old_data, new_data)
        VALUES ('accounts', 'UPDATE', to_jsonb(OLD), to_jsonb(NEW));
        RETURN NEW;
    ELSIF TG_OP = 'DELETE' THEN
        INSERT INTO audit_log (table_name, action, old_data)
        VALUES ('accounts', 'DELETE', to_jsonb(OLD));
        RETURN OLD;
    END IF;
END;
$$ LANGUAGE plpgsql;

-- Create trigger
CREATE TRIGGER trg_audit_accounts
    AFTER INSERT OR UPDATE OR DELETE ON accounts
    FOR EACH ROW
    EXECUTE FUNCTION audit_account_changes();

-- Test the trigger
INSERT INTO accounts (name, balance) VALUES ('David', 2000);
UPDATE accounts SET balance = 2500 WHERE name = 'David';
DELETE FROM accounts WHERE name = 'David';

-- View audit log
SELECT * FROM audit_log;
```

---

### Part 6: Error Handling

```sql
-- Function with error handling
CREATE OR REPLACE FUNCTION safe_divide(
    p_numerator DECIMAL,
    p_denominator DECIMAL
)
RETURNS DECIMAL AS $$
BEGIN
    IF p_denominator = 0 THEN
        RAISE EXCEPTION 'Division by zero is not allowed';
    END IF;
    
    RETURN p_numerator / p_denominator;
    
EXCEPTION
    WHEN OTHERS THEN
        RAISE NOTICE 'Error occurred: %', SQLERRM;
        RETURN NULL;
END;
$$ LANGUAGE plpgsql;

-- Procedure with transaction handling
CREATE OR REPLACE PROCEDURE batch_transfer(
    p_from_account INTEGER,
    p_to_accounts INTEGER[],
    p_amounts DECIMAL[]
)
LANGUAGE plpgsql AS $$
DECLARE
    i INTEGER;
BEGIN
    FOR i IN 1..array_length(p_to_accounts, 1) LOOP
        BEGIN
            -- Try each transfer
            CALL transfer_funds(
                p_from_account, 
                p_to_accounts[i], 
                p_amounts[i]
            );
        EXCEPTION WHEN OTHERS THEN
            RAISE NOTICE 'Transfer % failed: %', i, SQLERRM;
            -- Continue to next transfer
        END;
    END LOOP;
END;
$$;
```

---

## Quick Reference

| Element | Syntax |
|---------|--------|
| Create Function | `CREATE FUNCTION name(params) RETURNS type AS $$ ... $$ LANGUAGE plpgsql;` |
| Create Procedure | `CREATE PROCEDURE name(params) LANGUAGE plpgsql AS $$ ... $$;` |
| Call Procedure | `CALL procedure_name(args);` |
| Use Function | `SELECT function_name(args);` |
| Drop | `DROP FUNCTION/PROCEDURE name;` |

---

## Wrap-Up Discussion

- Functions return values, procedures perform actions
- Use functions in SELECT statements
- Procedures can control transactions
- Triggers use functions for automatic actions
- Error handling prevents cascading failures

## Common Issues to Address

1. Procedures vs functions confusion
2. Forgetting RETURNS type
3. Not handling NULL values
4. Missing exception handlers

## Code Files Reference

See `code/09-procedures-functions.sql` for the complete script.
