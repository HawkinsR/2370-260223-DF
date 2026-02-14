# d004: Demo - Python Data Types

## Overview

**Topic:** Python Data Structures - Lists, Tuples, Sets, Dictionaries, Datetime  
**Type:** Implementation (Component B)  
**Time:** 30-35 minutes  
**Prerequisites:** Written content c020-namespaces.md through c032-datetime.md

## Learning Objectives

By the end of this demo, trainees will be able to:

- Create and manipulate lists, tuples, sets, and dictionaries
- Understand when to use each data structure
- Work with dates and times using the datetime module

---

## Phase 1: Lists - The Workhorse

**Time:** 8 minutes

### Live Coding

```python
# Creating lists
fruits = ["apple", "banana", "cherry"]
numbers = [1, 2, 3, 4, 5]
mixed = [1, "hello", 3.14, True]

# Accessing elements
print(fruits[0])     # apple
print(fruits[-1])    # cherry (last item)

# Slicing
print(numbers[1:4])  # [2, 3, 4]
print(numbers[:3])   # [1, 2, 3]
print(numbers[::2])  # [1, 3, 5] (every 2nd)

# Modifying lists
fruits.append("date")
print(fruits)  # ['apple', 'banana', 'cherry', 'date']

fruits.insert(1, "blueberry")
print(fruits)  # ['apple', 'blueberry', 'banana', 'cherry', 'date']

fruits.remove("banana")
print(fruits)  # ['apple', 'blueberry', 'cherry', 'date']

# List comprehension (preview)
squares = [x**2 for x in range(1, 6)]
print(squares)  # [1, 4, 9, 16, 25]
```

**Talking Point:** "Lists are mutable and ordered. Use them when you need to modify a collection of items."

---

## Phase 2: Tuples - Immutable Lists

**Time:** 5 minutes

### Live Coding

```python
# Creating tuples
point = (3, 4)
rgb = (255, 128, 0)

# Accessing (same as lists)
print(point[0])  # 3

# Immutability
# point[0] = 5  # TypeError! Tuples can't be modified

# Tuple unpacking
x, y = point
print(f"x={x}, y={y}")  # x=3, y=4

# Functions returning multiple values
def get_stats(numbers):
    return min(numbers), max(numbers), sum(numbers)

low, high, total = get_stats([1, 2, 3, 4, 5])
print(f"Min: {low}, Max: {high}, Total: {total}")
```

**Talking Point:** "Tuples are like lists, but you can't change them. Great for data that shouldn't be modified."

---

## Phase 3: Sets - Unique Values

**Time:** 5 minutes

### Live Coding

```python
# Creating sets
colors = {"red", "green", "blue"}
numbers = {1, 2, 2, 3, 3, 3}  # Duplicates removed
print(numbers)  # {1, 2, 3}

# Adding and removing
colors.add("yellow")
colors.discard("red")
print(colors)

# Set operations
a = {1, 2, 3, 4}
b = {3, 4, 5, 6}

print(a | b)  # Union: {1, 2, 3, 4, 5, 6}
print(a & b)  # Intersection: {3, 4}
print(a - b)  # Difference: {1, 2}

# Membership testing (very fast)
print(2 in a)  # True

# Remove duplicates from list
items = [1, 2, 2, 3, 3, 3]
unique = list(set(items))
print(unique)  # [1, 2, 3]
```

**Talking Point:** "Sets are unordered and only hold unique values. Great for membership testing and removing duplicates."

---

## Phase 4: Dictionaries - Key-Value Pairs

**Time:** 8 minutes

### Live Coding

```python
# Creating dictionaries
person = {
    "name": "Alice",
    "age": 30,
    "city": "New York"
}

# Accessing values
print(person["name"])  # Alice
print(person.get("email", "N/A"))  # N/A (default)

# Adding/updating
person["email"] = "alice@example.com"
person["age"] = 31

# Iterating
for key in person:
    print(f"{key}: {person[key]}")

# Keys, values, items
print(person.keys())
print(person.values())
print(person.items())

# Dictionary comprehension
squares = {x: x**2 for x in range(1, 6)}
print(squares)  # {1: 1, 2: 4, 3: 9, 4: 16, 5: 25}

# Nested dictionaries
users = {
    "user1": {"name": "Alice", "age": 30},
    "user2": {"name": "Bob", "age": 25}
}
print(users["user1"]["name"])  # Alice
```

**Talking Point:** "Dictionaries are your go-to for structured data with named fields. Think of JSON - it's basically nested dictionaries."

---

## Phase 5: Datetime

**Time:** 5 minutes

### Live Coding

```python
from datetime import datetime, date, timedelta

# Current date/time
now = datetime.now()
today = date.today()
print(f"Now: {now}")
print(f"Today: {today}")

# Creating specific dates
birthday = date(1990, 5, 20)
event = datetime(2024, 12, 25, 18, 0, 0)

# Formatting dates
print(now.strftime("%Y-%m-%d"))        # 2024-01-15
print(now.strftime("%B %d, %Y"))       # January 15, 2024
print(now.strftime("%I:%M %p"))        # 02:30 PM

# Parsing strings to dates
date_str = "2024-06-15"
parsed = datetime.strptime(date_str, "%Y-%m-%d")
print(parsed)

# Date arithmetic
tomorrow = today + timedelta(days=1)
last_week = today - timedelta(weeks=1)
print(f"Tomorrow: {tomorrow}")
print(f"Last week: {last_week}")
```

---

## Choosing the Right Data Structure

| Structure | Ordered | Mutable | Duplicates | Use Case |
|-----------|---------|---------|------------|----------|
| List | Yes | Yes | Yes | General collections |
| Tuple | Yes | No | Yes | Fixed data, function returns |
| Set | No | Yes | No | Unique values, membership |
| Dict | Yes* | Yes | Keys: No | Structured data, lookups |

*Dicts maintain insertion order in Python 3.7+

---

## Wrap-Up

**Recap Questions:**

1. Which data structure would you use for a shopping cart?
2. How do you remove duplicates from a list?
3. What's the difference between a list and a tuple?

**Preview:**
> "Tomorrow we'll control program flow with conditionals and loops - the decision-making part of programming."

---

## Files Generated

- `code/data_types_demo.py`
- `d004-demo-data-types.md` (this file)
