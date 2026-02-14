# Demo: Exception Handling Patterns

## Overview

This demo covers try/except patterns, custom exceptions, and graceful error handling. This is a **Hybrid** demo that visualizes the exception hierarchy before implementing handlers.

**Estimated Time:** 25 minutes

---

## Phase 1: The Concept (Whiteboard/Diagram)

**Time:** 8 minutes

### Open the Diagram

Open `diagrams/exception-flow.mermaid` to visualize exception handling flow.

### Discussion Points

1. **Exception Hierarchy:** Show how exceptions inherit from BaseException.
2. **Control Flow:** Trace what happens when an exception is raised vs caught.
3. **Cleanup Guarantee:** Explain how finally always runs.

### Key Questions for the Class

- "What happens if we catch Exception instead of a specific type?"
- "When should we use else vs putting code in try?"
- "Why is finally important for resource cleanup?"

---

## Phase 2: The Code (Live Implementation)

**Time:** 17 minutes

### Step 1: Basic try/except

Open `code/exception_demo.py`:

```python
"""Demonstration of exception handling patterns."""


# Basic try/except
def divide(a, b):
    """Divide two numbers with error handling."""
    try:
        result = a / b
    except ZeroDivisionError:
        print("Error: Cannot divide by zero")
        return None
    else:
        print(f"Division successful: {result}")
        return result
    finally:
        print("Division operation completed")


# Test it
print("--- Basic try/except ---")
divide(10, 2)
print()
divide(10, 0)
```

**Run and discuss output:**

```bash
python code/exception_demo.py
```

### Step 2: Multiple Exception Types

Add to the file:

```python
def process_value(value):
    """Process a value with multiple exception handling."""
    try:
        # Multiple things can go wrong
        number = int(value)
        result = 100 / number
        return result
    except ValueError:
        print(f"Error: '{value}' is not a valid integer")
    except ZeroDivisionError:
        print("Error: Cannot divide by zero")
    except Exception as e:
        print(f"Unexpected error: {type(e).__name__}: {e}")
    return None


print("\n--- Multiple Exception Types ---")
print(process_value("5"))      # Works: 20.0
print(process_value("hello"))  # ValueError
print(process_value("0"))      # ZeroDivisionError
```

### Step 3: Creating Custom Exceptions

Add to the file:

```python
# Custom exception classes
class ValidationError(Exception):
    """Raised when validation fails."""
    pass


class InsufficientFundsError(Exception):
    """Raised when account balance is too low."""
    def __init__(self, balance, amount):
        self.balance = balance
        self.amount = amount
        self.deficit = amount - balance
        super().__init__(
            f"Cannot withdraw ${amount}. "
            f"Balance: ${balance}. "
            f"Deficit: ${self.deficit}"
        )


class BankAccount:
    """Simple bank account with custom exceptions."""
    
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance
    
    def deposit(self, amount):
        if amount <= 0:
            raise ValidationError("Deposit amount must be positive")
        self.balance += amount
        return self.balance
    
    def withdraw(self, amount):
        if amount <= 0:
            raise ValidationError("Withdrawal amount must be positive")
        if amount > self.balance:
            raise InsufficientFundsError(self.balance, amount)
        self.balance -= amount
        return self.balance


print("\n--- Custom Exceptions ---")
account = BankAccount("Alice", 100)

try:
    account.deposit(50)
    print(f"Balance after deposit: ${account.balance}")
    
    account.withdraw(200)  # Will fail
except ValidationError as e:
    print(f"Validation Error: {e}")
except InsufficientFundsError as e:
    print(f"Insufficient Funds: {e}")
    print(f"You need ${e.deficit} more")
```

### Step 4: Exception Chaining

Add to the file:

```python
def load_config(filename):
    """Load configuration with exception chaining."""
    try:
        with open(filename) as f:
            return f.read()
    except FileNotFoundError as e:
        raise RuntimeError(f"Configuration failed for {filename}") from e


print("\n--- Exception Chaining ---")
try:
    config = load_config("nonexistent.json")
except RuntimeError as e:
    print(f"Error: {e}")
    print(f"Caused by: {e.__cause__}")
```

### Step 5: Context Managers for Cleanup

Add to the file:

```python
class DatabaseConnection:
    """Simulated database connection with cleanup."""
    
    def __init__(self, host):
        self.host = host
        self.connected = False
    
    def connect(self):
        print(f"Connecting to {self.host}...")
        self.connected = True
    
    def disconnect(self):
        print(f"Disconnecting from {self.host}...")
        self.connected = False
    
    def query(self, sql):
        if not self.connected:
            raise RuntimeError("Not connected")
        print(f"Executing: {sql}")
        if "DROP" in sql.upper():
            raise PermissionError("DROP not allowed")
        return ["result1", "result2"]


print("\n--- Resource Cleanup with finally ---")
db = DatabaseConnection("localhost")
try:
    db.connect()
    results = db.query("SELECT * FROM users")
    print(f"Results: {results}")
    
    # This will fail
    db.query("DROP TABLE users")
except PermissionError as e:
    print(f"Permission denied: {e}")
finally:
    # Always clean up
    if db.connected:
        db.disconnect()
```

### Step 6: Run Complete Demo

```bash
python code/exception_demo.py
```

---

## Wrap-Up Discussion

- **Specificity:** Catch specific exceptions, not bare except.
- **Custom Exceptions:** Make your errors meaningful.
- **Cleanup:** Use finally or context managers for resource cleanup.
- **Chaining:** Preserve the original error context.

## Common Issues to Address

1. Catching Exception too broadly hides bugs.
2. Silently passing exceptions without logging.
3. Forgetting cleanup in error paths.
