# Demo: Creating and Importing Modules and Packages

## Overview

This demo shows how to create custom modules and packages, and demonstrates different import patterns. This is a **Hybrid** demo where we first visualize the module structure, then implement it.

**Estimated Time:** 25 minutes

---

## Phase 1: The Concept (Whiteboard/Diagram)

**Time:** 8 minutes

### Open the Diagram

Open `diagrams/module-imports.mermaid` to visualize how Python resolves imports.

### Discussion Points

1. **Module Search Path:** Explain sys.path and where Python looks for modules.
2. **Package vs Module:** A module is a .py file; a package is a directory with **init**.py.
3. **Import Resolution:** Trace how `from utils.helpers import format_name` resolves.

### Key Questions for the Class

- "What happens if two packages have a module with the same name?"
- "Why do we need **init**.py files?"
- "What's the difference between `import x` and `from x import y`?"

---

## Phase 2: The Code (Live Implementation)

**Time:** 17 minutes

### Step 1: Create the Package Structure

```bash
mkdir -p demo_project/utils demo_project/services
touch demo_project/__init__.py
touch demo_project/utils/__init__.py
touch demo_project/utils/helpers.py
touch demo_project/utils/validators.py
touch demo_project/services/__init__.py
touch demo_project/services/user_service.py
touch demo_project/main.py
```

### Step 2: Create the Helpers Module

Open `demo_project/utils/helpers.py`:

```python
"""Helper functions for string and data manipulation."""


def format_name(first, last):
    """Format a full name from first and last name."""
    return f"{first.title()} {last.title()}"


def truncate(text, length=50):
    """Truncate text to specified length with ellipsis."""
    if len(text) <= length:
        return text
    return text[:length - 3] + "..."


# Module-level constant
DEFAULT_ENCODING = "utf-8"
```

### Step 3: Create the Validators Module

Open `demo_project/utils/validators.py`:

```python
"""Validation functions for user input."""

import re


def is_valid_email(email):
    """Check if email format is valid."""
    pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'
    return bool(re.match(pattern, email))


def is_valid_age(age):
    """Check if age is within valid range."""
    return isinstance(age, int) and 0 <= age <= 150
```

### Step 4: Set Up Package Exports

Open `demo_project/utils/__init__.py`:

```python
"""Utils package - provides helper and validation utilities."""

from .helpers import format_name, truncate, DEFAULT_ENCODING
from .validators import is_valid_email, is_valid_age

__all__ = [
    'format_name',
    'truncate',
    'DEFAULT_ENCODING',
    'is_valid_email',
    'is_valid_age',
]
```

**Discussion:** Explain how **init**.py controls what's exported when someone imports the package.

### Step 5: Create the User Service

Open `demo_project/services/user_service.py`:

```python
"""User service for managing user operations."""

# Different import styles demonstrated
from demo_project.utils import format_name, is_valid_email
from demo_project.utils.validators import is_valid_age


class User:
    """Represents a user in the system."""
    
    def __init__(self, first_name, last_name, email, age):
        self.first_name = first_name
        self.last_name = last_name
        self.email = email
        self.age = age
    
    @property
    def full_name(self):
        """Get formatted full name."""
        return format_name(self.first_name, self.last_name)
    
    def validate(self):
        """Validate user data."""
        errors = []
        if not is_valid_email(self.email):
            errors.append("Invalid email format")
        if not is_valid_age(self.age):
            errors.append("Invalid age")
        return errors


def create_user(first_name, last_name, email, age):
    """Factory function to create and validate a user."""
    user = User(first_name, last_name, email, age)
    errors = user.validate()
    if errors:
        raise ValueError(f"User validation failed: {errors}")
    return user
```

### Step 6: Create the Main Entry Point

Open `demo_project/main.py`:

```python
"""Main entry point for the demo project."""

# Absolute imports
from demo_project.services.user_service import create_user, User

# Import entire module
from demo_project import utils


def main():
    """Demonstrate module usage."""
    print("--- Creating valid user ---")
    try:
        user = create_user("john", "doe", "john@example.com", 30)
        print(f"Created: {user.full_name}")
        print(f"Email: {user.email}")
    except ValueError as e:
        print(f"Error: {e}")
    
    print("\n--- Creating invalid user ---")
    try:
        user = create_user("jane", "doe", "invalid-email", 200)
    except ValueError as e:
        print(f"Error: {e}")
    
    print("\n--- Using utils directly ---")
    print(f"Truncated: {utils.truncate('This is a very long string that needs truncating', 20)}")
    print(f"Default encoding: {utils.DEFAULT_ENCODING}")


if __name__ == "__main__":
    main()
```

### Step 7: Run and Demonstrate

```bash
cd demo_project
python -m demo_project.main
```

**Expected Output:**

```
--- Creating valid user ---
Created: John Doe
Email: john@example.com

--- Creating invalid user ---
Error: User validation failed: ['Invalid email format', 'Invalid age']

--- Using utils directly ---
Truncated: This is a very l...
Default encoding: utf-8
```

### Step 8: Demonstrate Import Variations

Open Python REPL:

```python
# Different ways to import
import demo_project.utils
import demo_project.utils.helpers as helpers
from demo_project.utils import format_name
from demo_project.utils.helpers import truncate

# Show sys.path
import sys
print(sys.path)
```

---

## Wrap-Up Discussion

- **Organization:** Packages help organize related code.
- **Encapsulation:** **init**.py controls the public API.
- **Reusability:** Well-structured modules are easy to import elsewhere.

## Common Issues to Address

1. Circular imports (A imports B which imports A).
2. Relative vs absolute imports confusion.
3. Forgetting **init**.py (less of an issue in Python 3.3+).
