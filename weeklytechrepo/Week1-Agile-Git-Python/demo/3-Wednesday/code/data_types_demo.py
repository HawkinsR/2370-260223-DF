# data_types_demo.py - Python Data Structures Demo
# Demo file for d004-demo-data-types

from datetime import datetime, date, timedelta

print("=" * 50)
print("Python Data Types Demo")
print("=" * 50)

# --- LISTS ---
print("\n--- LISTS ---")
fruits = ["apple", "banana", "cherry"]
print(f"Original fruits: {fruits}")

fruits.append("date")
print(f"After append: {fruits}")

fruits.insert(1, "blueberry")
print(f"After insert: {fruits}")

# Slicing
print(f"First two: {fruits[:2]}")
print(f"Last two: {fruits[-2:]}")

# List comprehension
squares = [x**2 for x in range(1, 6)]
print(f"Squares 1-5: {squares}")

# --- TUPLES ---
print("\n--- TUPLES ---")
point = (3, 4)
print(f"Point: {point}")

x, y = point  # Unpacking
print(f"x={x}, y={y}")

# --- SETS ---
print("\n--- SETS ---")
numbers = {1, 2, 2, 3, 3, 3}
print(f"Set from duplicates: {numbers}")

a = {1, 2, 3, 4}
b = {3, 4, 5, 6}
print(f"Union: {a | b}")
print(f"Intersection: {a & b}")

# --- DICTIONARIES ---
print("\n--- DICTIONARIES ---")
person = {
    "name": "Alice",
    "age": 30,
    "city": "New York"
}
print(f"Person: {person}")
print(f"Name: {person['name']}")

# Iterating
print("Key-value pairs:")
for key, value in person.items():
    print(f"  {key}: {value}")

# --- DATETIME ---
print("\n--- DATETIME ---")
now = datetime.now()
today = date.today()

print(f"Current datetime: {now}")
print(f"Formatted: {now.strftime('%B %d, %Y at %I:%M %p')}")

tomorrow = today + timedelta(days=1)
print(f"Tomorrow: {tomorrow}")

print("\n" + "=" * 50)
print("Demo Complete!")
