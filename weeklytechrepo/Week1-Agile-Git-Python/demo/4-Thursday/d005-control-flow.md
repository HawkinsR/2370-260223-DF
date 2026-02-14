# d005: Demo - Control Flow

## Overview

**Topic:** Conditionals, Loops, and Functions  
**Type:** Implementation (Component B)  
**Time:** 30-35 minutes  
**Prerequisites:** Written content c033-if-else.md through c038-lambda.md

## Learning Objectives

By the end of this demo, trainees will be able to:

- Write conditional statements with if/elif/else
- Use while and for loops effectively
- Define and call functions with parameters and return values
- Apply lambda expressions with map, filter

---

## Phase 1: Conditionals

**Time:** 8 minutes

### Live Coding

```python
# Basic if-else
age = 20

if age >= 18:
    print("You are an adult")
else:
    print("You are a minor")

# Multiple conditions with elif
score = 85

if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
elif score >= 70:
    grade = "C"
elif score >= 60:
    grade = "D"
else:
    grade = "F"

print(f"Score: {score}, Grade: {grade}")

# Logical operators
has_ticket = True
has_id = True

if has_ticket and has_id:
    print("Welcome to the event!")
elif has_ticket or has_id:
    print("You need both ticket and ID")
else:
    print("Access denied")

# Ternary expression
status = "adult" if age >= 18 else "minor"
print(f"Status: {status}")
```

**Talking Point:** "Python's indentation isn't just style - it's syntax. The block under the if must be indented."

---

## Phase 2: Loops

**Time:** 10 minutes

### While Loops

```python
# Basic while
count = 0
while count < 5:
    print(f"Count: {count}")
    count += 1

# While with break
while True:
    user_input = input("Enter 'quit' to exit: ")
    if user_input.lower() == 'quit':
        break
    print(f"You typed: {user_input}")

# While with continue
n = 0
while n < 10:
    n += 1
    if n % 2 == 0:
        continue  # Skip even numbers
    print(n)  # Prints 1, 3, 5, 7, 9
```

### For Loops

```python
# Iterating over a list
fruits = ["apple", "banana", "cherry"]
for fruit in fruits:
    print(fruit)

# Using range
for i in range(5):
    print(i)  # 0, 1, 2, 3, 4

for i in range(2, 8):
    print(i)  # 2, 3, 4, 5, 6, 7

for i in range(0, 10, 2):
    print(i)  # 0, 2, 4, 6, 8

# enumerate for index + value
for index, fruit in enumerate(fruits):
    print(f"{index}: {fruit}")

# zip for parallel iteration
names = ["Alice", "Bob", "Charlie"]
ages = [25, 30, 35]
for name, age in zip(names, ages):
    print(f"{name} is {age}")
```

**Discussion Prompt:**
> "When would you use `while` vs `for`?"

---

## Phase 3: Functions

**Time:** 10 minutes

### Live Coding

```python
# Basic function
def greet(name):
    """Greet a person by name."""
    print(f"Hello, {name}!")

greet("Alice")

# Function with return
def add(a, b):
    """Add two numbers and return the result."""
    return a + b

result = add(5, 3)
print(f"5 + 3 = {result}")

# Default parameters
def greet_with_title(name, title="Mr."):
    print(f"Hello, {title} {name}!")

greet_with_title("Smith")
greet_with_title("Johnson", "Dr.")

# Multiple return values
def get_min_max(numbers):
    return min(numbers), max(numbers)

low, high = get_min_max([3, 1, 4, 1, 5, 9])
print(f"Min: {low}, Max: {high}")

# *args and **kwargs
def print_all(*args):
    for item in args:
        print(item)

print_all("a", "b", "c")

def print_info(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")

print_info(name="Alice", age=30, city="NYC")
```

---

## Phase 4: Lambda and Functional Programming

**Time:** 5 minutes

### Live Coding

```python
# Lambda basics
square = lambda x: x ** 2
print(square(5))  # 25

add = lambda a, b: a + b
print(add(3, 4))  # 7

# Lambda with map
numbers = [1, 2, 3, 4, 5]
squares = list(map(lambda x: x ** 2, numbers))
print(squares)  # [1, 4, 9, 16, 25]

# Lambda with filter
evens = list(filter(lambda x: x % 2 == 0, numbers))
print(evens)  # [2, 4]

# Lambda with sorted
words = ["banana", "pie", "apple", "cherry"]
by_length = sorted(words, key=lambda x: len(x))
print(by_length)  # ['pie', 'apple', 'banana', 'cherry']

# Compare: lambda vs def
# Lambda for simple, one-line operations
# def for complex, reusable logic
```

---

## Putting It Together: FizzBuzz

```python
def fizzbuzz(n):
    """
    Print numbers 1 to n.
    - Divisible by 3: print 'Fizz'
    - Divisible by 5: print 'Buzz'
    - Divisible by both: print 'FizzBuzz'
    """
    for i in range(1, n + 1):
        if i % 3 == 0 and i % 5 == 0:
            print("FizzBuzz")
        elif i % 3 == 0:
            print("Fizz")
        elif i % 5 == 0:
            print("Buzz")
        else:
            print(i)

fizzbuzz(15)
```

---

## Wrap-Up

**Recap Questions:**

1. What's the difference between `break` and `continue`?
2. When would you use `enumerate()`?
3. What's a lambda function good for?

**Preview:**
> "Tomorrow we enter Object-Oriented Programming - where we create our own types and model real-world concepts."

---

## Files Generated

- `code/control_flow_demo.py`
- `d005-demo-control-flow.md` (this file)
