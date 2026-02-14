# Demo: Transactions and Isolation Levels

## Overview

This demo covers database transactions, transaction control commands (COMMIT, ROLLBACK, SAVEPOINT), and isolation levels. Students will see how transactions ensure data consistency. This is a **Hybrid** demo combining conceptual understanding with hands-on implementation.

**Estimated Time:** 45 minutes

---

## Phase 1: The Concept (Whiteboard/Diagram)

**Time:** 15 minutes

### Transaction Lifecycle

Draw on whiteboard:

```
                    ┌──────────┐
                    │  BEGIN   │
                    └────┬─────┘
                         │
                         ▼
              ┌──────────────────────┐
              │    ACTIVE STATE      │
              │  (SQL Operations)    │
              │  INSERT/UPDATE/DELETE│
              └──────────┬───────────┘
                         │
           ┌─────────────┴─────────────┐
           │                           │
           ▼                           ▼
    ┌──────────┐                ┌──────────┐
    │  COMMIT  │                │ ROLLBACK │
    │  Success │                │  Failure │
    └────┬─────┘                └────┬─────┘
         │                           │
         ▼                           ▼
    ┌──────────┐                ┌──────────┐
    │ Changes  │                │ Changes  │
    │ SAVED    │                │ UNDONE   │
    └──────────┘                └──────────┘
```

### ACID Properties

```
A - Atomicity:    All or nothing
C - Consistency:  Valid state to valid state
I - Isolation:    Transactions don't interfere
D - Durability:   Committed = permanent
```

### Key Questions for the Class

- "What happens if the power goes out during a transaction?"
- "Can two people update the same row at the same time?"
- "How does the bank ensure your transfer doesn't lose money?"

---

## Phase 2: The Code (Implementation)

**Time:** 30 minutes

### Setup

```sql
DROP DATABASE IF EXISTS transactions_demo;
CREATE DATABASE transactions_demo;
\c transactions_demo

-- Create accounts table
CREATE TABLE accounts (
    account_id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    balance DECIMAL(10, 2) NOT NULL CHECK (balance >= 0)
);

-- Create transaction log
CREATE TABLE transaction_log (
    log_id SERIAL PRIMARY KEY,
    account_id INTEGER,
    amount DECIMAL(10, 2),
    operation VARCHAR(20),
    log_time TIMESTAMP DEFAULT NOW()
);

-- Insert initial data
INSERT INTO accounts (name, balance) VALUES
('Alice', 1000.00),
('Bob', 500.00),
('Carol', 1500.00);

SELECT * FROM accounts;
```

---

### Part 1: Basic COMMIT and ROLLBACK

```sql
-- Check autocommit setting
SHOW autocommit;  -- Usually ON in psql

-- Start explicit transaction
BEGIN;

-- Make some changes
UPDATE accounts SET balance = balance - 100 WHERE name = 'Alice';
UPDATE accounts SET balance = balance + 100 WHERE name = 'Bob';

-- View changes (visible in this session)
SELECT * FROM accounts;

-- Commit to make permanent
COMMIT;

-- Verify changes persist
SELECT * FROM accounts;
```

Now demonstrate ROLLBACK:

```sql
-- Start transaction
BEGIN;

-- Make a "mistake"
DELETE FROM accounts WHERE name = 'Carol';

-- Oops! Let's undo that
SELECT * FROM accounts;  -- Carol is "gone" in this session

ROLLBACK;

-- Carol is back
SELECT * FROM accounts;
```

---

### Part 2: SAVEPOINT for Partial Rollback

```sql
BEGIN;

-- First operation
UPDATE accounts SET balance = balance + 200 WHERE name = 'Alice';
SAVEPOINT after_alice_bonus;

-- Second operation
UPDATE accounts SET balance = balance + 200 WHERE name = 'Bob';
SAVEPOINT after_bob_bonus;

-- Third operation (mistake)
UPDATE accounts SET balance = 0 WHERE name = 'Carol';

-- View current state
SELECT * FROM accounts;

-- Undo only the Carol update
ROLLBACK TO SAVEPOINT after_bob_bonus;

-- Carol's balance is restored
SELECT * FROM accounts;

-- Continue with good operations
UPDATE accounts SET balance = balance + 50 WHERE name = 'Carol';

-- Commit the net result
COMMIT;

SELECT * FROM accounts;
```

---

### Part 3: Transaction with Error Handling

```sql
-- Attempt a transfer that would fail
BEGIN;

-- Try to withdraw more than available
UPDATE accounts SET balance = balance - 5000 WHERE name = 'Bob';
-- ERROR: new row for relation "accounts" violates check constraint

-- Transaction is now aborted
SELECT * FROM accounts;  -- ERROR: current transaction is aborted

ROLLBACK;  -- Required to clear the aborted state

-- Verify no changes occurred
SELECT * FROM accounts;
```

---

### Part 4: Bank Transfer Example (Atomicity)

```sql
-- Proper transfer function
CREATE OR REPLACE FUNCTION transfer(
    from_account VARCHAR,
    to_account VARCHAR,
    amount DECIMAL
) RETURNS VOID AS $$
BEGIN
    -- Debit source
    UPDATE accounts 
    SET balance = balance - amount 
    WHERE name = from_account;
    
    -- Credit destination
    UPDATE accounts 
    SET balance = balance + amount 
    WHERE name = to_account;
    
    -- Log the transaction
    INSERT INTO transaction_log (account_id, amount, operation)
    SELECT account_id, -amount, 'DEBIT' FROM accounts WHERE name = from_account;
    
    INSERT INTO transaction_log (account_id, amount, operation)
    SELECT account_id, amount, 'CREDIT' FROM accounts WHERE name = to_account;
    
    -- If we get here, commit happens automatically
END;
$$ LANGUAGE plpgsql;

-- Test the transfer
SELECT * FROM accounts;

SELECT transfer('Alice', 'Bob', 250.00);

SELECT * FROM accounts;
SELECT * FROM transaction_log;
```

---

### Part 5: Isolation Levels Demo

**Setup two terminal sessions to demonstrate.**

```sql
-- Session 1: Set isolation level
BEGIN TRANSACTION ISOLATION LEVEL READ COMMITTED;

-- Session 2: Default isolation
BEGIN;

-- Session 1: Read current value
SELECT balance FROM accounts WHERE name = 'Alice';

-- Session 2: Update Alice
UPDATE accounts SET balance = balance + 500 WHERE name = 'Alice';
COMMIT;

-- Session 1: Read again (sees new value)
SELECT balance FROM accounts WHERE name = 'Alice';

COMMIT;
```

### Isolation Level Overview

| Level | Dirty Reads | Non-Repeatable | Phantom |
|-------|-------------|----------------|---------|
| READ UNCOMMITTED | Possible | Possible | Possible |
| READ COMMITTED | No | Possible | Possible |
| REPEATABLE READ | No | No | Possible |
| SERIALIZABLE | No | No | No |

```sql
-- Demonstrate SERIALIZABLE
BEGIN TRANSACTION ISOLATION LEVEL SERIALIZABLE;

-- This prevents concurrent modifications
SELECT SUM(balance) FROM accounts;

-- If another transaction tries to modify, 
-- one will fail with serialization error

COMMIT;
```

---

### Part 6: Deadlock Demonstration

**This requires two sessions:**

```sql
-- Session 1:
BEGIN;
UPDATE accounts SET balance = balance + 100 WHERE account_id = 1;

-- Session 2:
BEGIN;
UPDATE accounts SET balance = balance + 100 WHERE account_id = 2;

-- Session 1: Try to update account 2 (waits)
UPDATE accounts SET balance = balance - 100 WHERE account_id = 2;

-- Session 2: Try to update account 1 (DEADLOCK!)
UPDATE accounts SET balance = balance - 100 WHERE account_id = 1;

-- PostgreSQL detects deadlock and aborts one transaction
```

---

## Transaction Quick Reference

| Command | Purpose |
|---------|---------|
| BEGIN | Start transaction |
| COMMIT | Save changes permanently |
| ROLLBACK | Undo all changes |
| SAVEPOINT name | Create restore point |
| ROLLBACK TO name | Undo to savepoint |
| RELEASE name | Remove savepoint |

---

## Wrap-Up Discussion

- Transactions ensure atomicity (all or nothing)
- COMMIT makes changes permanent
- ROLLBACK undoes changes
- SAVEPOINT allows partial rollback
- Isolation levels control concurrency

## Common Issues to Address

1. Forgetting COMMIT (changes lost on disconnect)
2. Long-running transactions (locks resources)
3. Deadlocks from improper access patterns
4. Not handling transaction errors properly

## Code Files Reference

See `code/07-transactions.sql` for the complete script.
