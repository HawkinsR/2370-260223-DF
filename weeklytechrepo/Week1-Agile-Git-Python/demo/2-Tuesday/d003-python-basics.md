# d003: Demo - Python Basics

## Overview

**Topic:** Python Fundamentals - Variables, Types, and I/O  
**Type:** Implementation (Component B)  
**Time:** 25-30 minutes  
**Prerequisites:** Written content c014-what-is-python-why-python.md through c019-user-input-and-output.md

## Learning Objectives

By the end of this demo, trainees will be able to:

- Create variables and understand dynamic typing
- Use Python's basic data types
- Get user input and display formatted output
- Write and run a simple Python script

---

## Phase 1: Interactive REPL Exploration

**Time:** 10 minutes

### Setup

1. Open terminal
2. Start Python REPL: `python` or `python3`

### Live Coding

```python
# Variables and dynamic typing
>>> name = "Alice"
>>> age = 25
>>> height = 5.8
>>> is_student = True

# Check types
>>> type(name)
<class 'str'>
>>> type(age)
<class 'int'>
>>> type(height)
<class 'float'>
>>> type(is_student)
<class 'bool'>

# Dynamic typing in action
>>> x = 10
>>> type(x)
<class 'int'>
>>> x = "Now I'm a string"
>>> type(x)
<class 'str'>
```

**Talking Point:** "Python figures out the type automatically. This is called dynamic typing. Convenient, but be careful - it means you need to track types yourself."

### Operators Demo

```python
# Arithmetic
>>> 10 + 3    # 13
>>> 10 - 3    # 7
>>> 10 * 3    # 30
>>> 10 / 3    # 3.333...
>>> 10 // 3   # 3 (floor division)
>>> 10 % 3    # 1 (remainder)
>>> 10 ** 3   # 1000 (power)

# Comparison
>>> 5 > 3     # True
>>> 5 == 5    # True
>>> 5 != 3    # True

# Logical
>>> True and False   # False
>>> True or False    # True
>>> not True         # False
```

### Discussion Prompt
>
> "What's the difference between `/` and `//`? When would you use each?"

---

## Phase 2: Building a Script

**Time:** 15-20 minutes

### Step 1: Create the File

```bash
# Exit REPL first (Ctrl+D or exit())
# Create file
touch code/greeting.py
```

### Step 2: Write the Script

Open `code/greeting.py` in editor:

```python
# greeting.py - A simple introduction to Python I/O

# Getting user input
print("Welcome to Python!")
print("-" * 30)

name = input("What is your name? ")
age_str = input("How old are you? ")

# Type conversion (input always returns string)
age = int(age_str)

# Calculations
birth_year = 2024 - age
future_age = age + 10

# Output with f-strings
print()
print(f"Hello, {name}!")
print(f"You were born around {birth_year}.")
print(f"In 10 years, you'll be {future_age} years old.")

# Bonus: string methods
print(f"Your name in uppercase: {name.upper()}")
print(f"Your name has {len(name)} characters.")
```

### Step 3: Run the Script

```bash
python code/greeting.py
```

**Sample Output:**

```
Welcome to Python!
------------------------------
What is your name? Alice
How old are you? 25

Hello, Alice!
You were born around 1999.
In 10 years, you'll be 35 years old.
Your name in uppercase: ALICE
Your name has 5 characters.
```

### Step 4: Discuss Key Concepts

1. **input() returns a string**
   - Always convert to int/float for math

2. **f-strings for formatting**
   - Cleaner than concatenation
   - Expressions allowed inside {}

3. **String methods**
   - .upper(), .lower(), len()
   - Strings are objects with behavior

---

## Phase 3: Common Mistakes

**Time:** 5 minutes

### Mistake 1: Forgetting Type Conversion

```python
age = input("Age: ")
next_year = age + 1  # Error! Can't add string and int
```

**Fix:** `age = int(input("Age: "))`

### Mistake 2: Indentation Errors

```python
if True:
print("Wrong!")  # IndentationError
```

**Fix:** Use 4 spaces for indentation.

### Mistake 3: Case Sensitivity

```python
Name = "Alice"
print(name)  # NameError: name 'name' is not defined
```

**Fix:** Python is case-sensitive. Be consistent.

---

## Wrap-Up

**Recap Questions:**

1. What function gets user input?
2. Why do we need `int()` or `float()` with input?
3. What does the `f` in f-strings stand for?

**Preview:**
> "Tomorrow we'll explore Python's data structures - lists, dictionaries, and more. These let you store collections of data."

---

## Files Generated

- `code/greeting.py`
- `d003-demo-python-basics.md` (this file)
