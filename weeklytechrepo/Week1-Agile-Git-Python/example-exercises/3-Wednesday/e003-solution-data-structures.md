# Example Solutions: Data Structures

These are example solutions for the e003 Data Structures exercise.

---

## Solution: Working with Lists

```python
# lists.py
"""Demonstrate list operations."""

# Create a list
fruits = ["apple", "banana", "cherry", "date"]
print(f"Original list: {fruits}")

# Access elements
print(f"First fruit: {fruits[0]}")
print(f"Last fruit: {fruits[-1]}")
print(f"Second and third: {fruits[1:3]}")

# Modify list
fruits.append("elderberry")
print(f"After append: {fruits}")

fruits.insert(1, "apricot")
print(f"After insert at index 1: {fruits}")

# Remove elements
removed = fruits.pop()
print(f"After pop: {fruits} (removed: {removed})")

fruits.remove("banana")
print(f"After remove 'banana': {fruits}")

# List operations
numbers = [3, 1, 4, 1, 5, 9, 2, 6]
print(f"\nNumbers: {numbers}")
print(f"Length: {len(numbers)}")
print(f"Sum: {sum(numbers)}")
print(f"Min: {min(numbers)}")
print(f"Max: {max(numbers)}")
print(f"Sorted: {sorted(numbers)}")
print(f"Reversed: {list(reversed(numbers))}")

# List comprehension
squares = [x**2 for x in range(1, 6)]
print(f"\nSquares 1-5: {squares}")

evens = [x for x in range(10) if x % 2 == 0]
print(f"Even numbers 0-9: {evens}")
```

---

## Solution: Working with Tuples

```python
# tuples.py
"""Demonstrate tuple operations."""

# Create tuples
point = (3, 4)
rgb = (255, 128, 0)
person = ("Alice", 30, "Engineer")

print(f"Point: {point}")
print(f"RGB: {rgb}")
print(f"Person: {person}")

# Access elements
print(f"\nPerson name: {person[0]}")
print(f"Person age: {person[1]}")

# Tuple unpacking
x, y = point
print(f"x = {x}, y = {y}")

name, age, job = person
print(f"{name} is a {age} year old {job}")

# Tuples are immutable
# point[0] = 5  # This would raise an error

# But you can create new tuples
new_point = (point[0] + 1, point[1] + 1)
print(f"New point: {new_point}")

# Named tuples for better readability
from collections import namedtuple

Person = namedtuple("Person", ["name", "age", "job"])
bob = Person("Bob", 25, "Developer")
print(f"\nNamed tuple: {bob}")
print(f"Bob's job: {bob.job}")
```

---

## Solution: Working with Dictionaries

```python
# dictionaries.py
"""Demonstrate dictionary operations."""

# Create a dictionary
student = {
    "name": "Alice",
    "age": 20,
    "major": "Computer Science",
    "gpa": 3.8
}

print(f"Student: {student}")

# Access values
print(f"Name: {student['name']}")
print(f"Age: {student.get('age')}")
print(f"Missing key with default: {student.get('grade', 'N/A')}")

# Modify dictionary
student["age"] = 21
student["year"] = "Junior"
print(f"Updated: {student}")

# Remove items
removed_gpa = student.pop("gpa")
print(f"After removing GPA: {student}")

# Iterate over dictionary
print("\nIterating:")
for key in student:
    print(f"  {key}: {student[key]}")

print("\nUsing items():")
for key, value in student.items():
    print(f"  {key} = {value}")

# Dictionary comprehension
squares = {x: x**2 for x in range(1, 6)}
print(f"\nSquares dict: {squares}")

# Nested dictionaries
class_roster = {
    "CS101": {
        "instructor": "Dr. Smith",
        "students": ["Alice", "Bob", "Charlie"]
    },
    "CS102": {
        "instructor": "Dr. Jones",
        "students": ["David", "Eve"]
    }
}

print(f"\nCS101 instructor: {class_roster['CS101']['instructor']}")
print(f"CS101 students: {class_roster['CS101']['students']}")
```

---

## Solution: Working with Sets

```python
# sets.py
"""Demonstrate set operations."""

# Create sets
fruits = {"apple", "banana", "cherry"}
citrus = {"orange", "lemon", "lime"}
common = {"apple", "orange", "grape"}

print(f"Fruits: {fruits}")
print(f"Citrus: {citrus}")
print(f"Common: {common}")

# Add and remove elements
fruits.add("date")
print(f"After add: {fruits}")

fruits.remove("banana")
print(f"After remove: {fruits}")

# Set operations
all_fruits = fruits.union(citrus)
print(f"\nUnion: {all_fruits}")

overlap = fruits.intersection(common)
print(f"Intersection of fruits and common: {overlap}")

only_in_fruits = fruits.difference(common)
print(f"Only in fruits: {only_in_fruits}")

symmetric = fruits.symmetric_difference(common)
print(f"Symmetric difference: {symmetric}")

# Membership testing
print(f"\nIs 'apple' in fruits? {'apple' in fruits}")
print(f"Is 'mango' in fruits? {'mango' in fruits}")

# Set from list (removes duplicates)
numbers = [1, 2, 2, 3, 3, 3, 4, 4, 4, 4]
unique_numbers = set(numbers)
print(f"\nOriginal list: {numbers}")
print(f"Unique numbers: {unique_numbers}")
```

---

## Solution: Combining Data Structures

```python
# combining.py
"""Demonstrate combining data structures."""

# List of dictionaries (common pattern for records)
employees = [
    {"id": 1, "name": "Alice", "department": "Engineering", "salary": 75000},
    {"id": 2, "name": "Bob", "department": "Marketing", "salary": 65000},
    {"id": 3, "name": "Charlie", "department": "Engineering", "salary": 80000},
    {"id": 4, "name": "Diana", "department": "HR", "salary": 60000},
]

# Find all employees in Engineering
engineering = [e for e in employees if e["department"] == "Engineering"]
print("Engineering employees:")
for emp in engineering:
    print(f"  {emp['name']}: ${emp['salary']:,}")

# Calculate average salary
total_salary = sum(e["salary"] for e in employees)
avg_salary = total_salary / len(employees)
print(f"\nAverage salary: ${avg_salary:,.2f}")

# Group by department
from collections import defaultdict

by_department = defaultdict(list)
for emp in employees:
    by_department[emp["department"]].append(emp["name"])

print("\nEmployees by department:")
for dept, names in by_department.items():
    print(f"  {dept}: {names}")

# Dictionary of lists
course_students = {
    "Python 101": ["Alice", "Bob", "Charlie"],
    "JavaScript 101": ["Bob", "Diana", "Eve"],
    "Database 101": ["Alice", "Charlie", "Frank"]
}

# Find students taking multiple courses
all_students = []
for students in course_students.values():
    all_students.extend(students)

from collections import Counter
student_counts = Counter(all_students)
multi_course = [s for s, count in student_counts.items() if count > 1]
print(f"\nStudents in multiple courses: {multi_course}")
```

---

## Solution: Shopping Cart Exercise

```python
# shopping_cart.py
"""A shopping cart implementation using data structures."""

class ShoppingCart:
    """Shopping cart using dictionary to store items."""
    
    def __init__(self):
        self.items = {}  # {product_name: {"price": float, "quantity": int}}
    
    def add_item(self, name, price, quantity=1):
        """Add item to cart or update quantity if exists."""
        if name in self.items:
            self.items[name]["quantity"] += quantity
        else:
            self.items[name] = {"price": price, "quantity": quantity}
        print(f"Added {quantity}x {name} to cart")
    
    def remove_item(self, name):
        """Remove item from cart."""
        if name in self.items:
            del self.items[name]
            print(f"Removed {name} from cart")
        else:
            print(f"{name} not in cart")
    
    def update_quantity(self, name, quantity):
        """Update item quantity."""
        if name in self.items:
            if quantity <= 0:
                self.remove_item(name)
            else:
                self.items[name]["quantity"] = quantity
                print(f"Updated {name} quantity to {quantity}")
        else:
            print(f"{name} not in cart")
    
    def get_total(self):
        """Calculate total price."""
        total = sum(
            item["price"] * item["quantity"] 
            for item in self.items.values()
        )
        return total
    
    def display(self):
        """Display cart contents."""
        print("\n=== Shopping Cart ===")
        if not self.items:
            print("Cart is empty")
            return
        
        for name, details in self.items.items():
            subtotal = details["price"] * details["quantity"]
            print(f"{name}: ${details['price']:.2f} x {details['quantity']} = ${subtotal:.2f}")
        
        print(f"\nTotal: ${self.get_total():.2f}")


# Demo usage
if __name__ == "__main__":
    cart = ShoppingCart()
    
    cart.add_item("Apple", 0.50, 5)
    cart.add_item("Banana", 0.30, 6)
    cart.add_item("Orange", 0.75, 3)
    
    cart.display()
    
    cart.add_item("Apple", 0.50, 3)  # Add more apples
    cart.update_quantity("Banana", 10)
    cart.remove_item("Orange")
    
    cart.display()
```

---

## Expected Output

```
$ python shopping_cart.py
Added 5x Apple to cart
Added 6x Banana to cart
Added 3x Orange to cart

=== Shopping Cart ===
Apple: $0.50 x 5 = $2.50
Banana: $0.30 x 6 = $1.80
Orange: $0.75 x 3 = $2.25

Total: $6.55
Added 3x Apple to cart
Updated Banana quantity to 10
Removed Orange from cart

=== Shopping Cart ===
Apple: $0.50 x 8 = $4.00
Banana: $0.30 x 10 = $3.00

Total: $7.00
```
