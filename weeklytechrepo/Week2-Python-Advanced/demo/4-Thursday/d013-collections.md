# Demo: Collections Module

## Overview

This demo covers Counter, namedtuple, and OrderedDict with practical examples. This is a **Code-focused** demo emphasizing when and how to use specialized collections.

**Estimated Time:** 25 minutes

---

## Phase 1: The Concept (Brief Discussion)

**Time:** 5 minutes

### Key Concepts to Cover

1. **Counter:** When you need to count things efficiently.
2. **namedtuple:** When you want readable tuple access.
3. **defaultdict:** When you want automatic default values.
4. **deque:** When you need efficient operations on both ends.

### When to Use Each

| Need | Use |
|------|-----|
| Count occurrences | Counter |
| Struct-like immutable | namedtuple |
| Dict with defaults | defaultdict |
| Fast append/pop both ends | deque |

---

## Phase 2: The Code (Live Implementation)

**Time:** 20 minutes

### Step 1: Counter Basics

Create `code/collections_demo.py`:

```python
"""Demonstration of the collections module."""

from collections import Counter, namedtuple, defaultdict, deque

# =========================================
# COUNTER
# =========================================
print("=" * 50)
print("COUNTER DEMONSTRATION")
print("=" * 50)

# Count elements in a list
colors = ["red", "blue", "red", "green", "blue", "blue", "red", "yellow"]
color_counts = Counter(colors)

print("\n--- Basic Counting ---")
print(f"Color counts: {color_counts}")
print(f"Most common: {color_counts.most_common(2)}")
print(f"Count of red: {color_counts['red']}")
print(f"Count of purple (missing): {color_counts['purple']}")  # Returns 0, not KeyError
```

### Step 2: Counter with Text Analysis

Add to the file:

```python
# Word frequency analysis
print("\n--- Word Frequency ---")
text = """
Python is a great programming language.
Python is used for web development.
Python is also used for data science.
Data science is becoming very popular.
"""

words = text.lower().split()
word_counts = Counter(words)

print("Top 5 words:")
for word, count in word_counts.most_common(5):
    print(f"  {word}: {count}")
```

### Step 3: Counter Operations

Add to the file:

```python
# Counter arithmetic
print("\n--- Counter Arithmetic ---")
inventory_start = Counter(widgets=10, gadgets=5, cables=20)
sold = Counter(widgets=3, gadgets=2, cables=5)
restocked = Counter(widgets=5, cables=10)

inventory_end = inventory_start - sold + restocked

print(f"Start: {dict(inventory_start)}")
print(f"Sold: {dict(sold)}")
print(f"Restocked: {dict(restocked)}")
print(f"End: {dict(inventory_end)}")
```

### Step 4: namedtuple Basics

Add to the file:

```python
# =========================================
# NAMEDTUPLE
# =========================================
print("\n" + "=" * 50)
print("NAMEDTUPLE DEMONSTRATION")
print("=" * 50)

# Define a namedtuple type
Point = namedtuple("Point", ["x", "y"])
Person = namedtuple("Person", ["name", "age", "city"])

# Create instances
origin = Point(0, 0)
target = Point(x=3, y=4)
alice = Person("Alice", 30, "New York")

print("\n--- Creating Named Tuples ---")
print(f"Origin: {origin}")
print(f"Target: {target}")
print(f"Alice: {alice}")
```

### Step 5: namedtuple Access Patterns

Add to the file:

```python
# Access by name (the main benefit)
print("\n--- Access by Name ---")
print(f"Alice's name: {alice.name}")
print(f"Alice's age: {alice.age}")
print(f"Alice's city: {alice.city}")

# Still works as a tuple
print(f"\nAs tuple index: {alice[0]}, {alice[1]}, {alice[2]}")

# Unpacking
name, age, city = alice
print(f"Unpacked: {name} is {age} from {city}")
```

### Step 6: namedtuple Methods

Add to the file:

```python
# Useful methods
print("\n--- namedtuple Methods ---")

# Create modified copy (namedtuples are immutable)
bob = alice._replace(name="Bob", age=35)
print(f"Original: {alice}")
print(f"Modified: {bob}")

# Convert to dictionary
person_dict = alice._asdict()
print(f"As dict: {person_dict}")

# Get field names
print(f"Fields: {Person._fields}")
```

### Step 7: defaultdict

Add to the file:

```python
# =========================================
# DEFAULTDICT
# =========================================
print("\n" + "=" * 50)
print("DEFAULTDICT DEMONSTRATION")
print("=" * 50)

# Group items by category
print("\n--- Grouping with defaultdict(list) ---")
items = [
    ("fruit", "apple"),
    ("vegetable", "carrot"),
    ("fruit", "banana"),
    ("meat", "chicken"),
    ("vegetable", "broccoli"),
    ("fruit", "orange"),
]

# Without defaultdict (verbose)
groups_manual = {}
for category, item in items:
    if category not in groups_manual:
        groups_manual[category] = []
    groups_manual[category].append(item)

# With defaultdict (clean)
groups = defaultdict(list)
for category, item in items:
    groups[category].append(item)

print("Grouped items:")
for category, item_list in groups.items():
    print(f"  {category}: {item_list}")
```

### Step 8: defaultdict with Counting

Add to the file:

```python
# Counting with defaultdict
print("\n--- Counting with defaultdict(int) ---")
letter_counts = defaultdict(int)
for char in "mississippi":
    letter_counts[char] += 1

print(f"Letter counts: {dict(letter_counts)}")
```

### Step 9: deque

Add to the file:

```python
# =========================================
# DEQUE
# =========================================
print("\n" + "=" * 50)
print("DEQUE DEMONSTRATION")
print("=" * 50)

# Basic deque operations
print("\n--- Basic Operations ---")
d = deque([1, 2, 3])
print(f"Initial: {d}")

d.append(4)
print(f"After append(4): {d}")

d.appendleft(0)
print(f"After appendleft(0): {d}")

popped = d.pop()
print(f"After pop(): {d} (removed {popped})")

popped_left = d.popleft()
print(f"After popleft(): {d} (removed {popped_left})")
```

### Step 10: deque as Sliding Window

Add to the file:

```python
# Fixed-size deque (sliding window)
print("\n--- Sliding Window (maxlen) ---")
recent_logs = deque(maxlen=3)

logs = ["Login", "View Page", "Add Cart", "Checkout", "Payment"]
for log in logs:
    recent_logs.append(log)
    print(f"After '{log}': {list(recent_logs)}")

print(f"\nFinal (last 3 actions): {list(recent_logs)}")
```

### Step 11: Run the Demo

```bash
python code/collections_demo.py
```

---

## Wrap-Up Discussion

- **Counter:** Simplifies counting and frequency analysis.
- **namedtuple:** Makes tuples self-documenting.
- **defaultdict:** Eliminates key existence checks.
- **deque:** Efficient for queue and stack patterns.

## Common Issues to Address

1. Using list when deque would be more efficient.
2. Not using defaultdict for grouping patterns.
3. Overcomplicating code that Counter would simplify.
