# Example Solutions: Object-Oriented Programming

These are example solutions for the e005 OOP exercise.

---

## Solution: Basic Class Definition

```python
# basic_class.py
"""Demonstrate basic class definition."""


class Person:
    """Represent a person."""
    
    def __init__(self, name, age):
        """Initialize a Person with name and age."""
        self.name = name
        self.age = age
    
    def greet(self):
        """Return a greeting message."""
        return f"Hello, my name is {self.name} and I am {self.age} years old."
    
    def have_birthday(self):
        """Increment age by one year."""
        self.age += 1
        print(f"Happy birthday, {self.name}! You are now {self.age}.")
    
    def __str__(self):
        """Return string representation."""
        return f"Person(name='{self.name}', age={self.age})"
    
    def __repr__(self):
        """Return detailed representation."""
        return f"Person('{self.name}', {self.age})"


# Usage
alice = Person("Alice", 30)
print(alice.greet())
alice.have_birthday()
print(alice)
```

---

## Solution: Class with Properties

```python
# properties.py
"""Demonstrate properties and encapsulation."""


class BankAccount:
    """A simple bank account with balance protection."""
    
    def __init__(self, owner, initial_balance=0):
        """Initialize account with owner and optional balance."""
        self.owner = owner
        self._balance = initial_balance  # Protected attribute
        self._transaction_history = []
    
    @property
    def balance(self):
        """Get current balance (read-only)."""
        return self._balance
    
    def deposit(self, amount):
        """Deposit money into account."""
        if amount <= 0:
            raise ValueError("Deposit amount must be positive")
        self._balance += amount
        self._transaction_history.append(f"Deposit: +${amount:.2f}")
        return self._balance
    
    def withdraw(self, amount):
        """Withdraw money from account."""
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive")
        if amount > self._balance:
            raise ValueError("Insufficient funds")
        self._balance -= amount
        self._transaction_history.append(f"Withdrawal: -${amount:.2f}")
        return self._balance
    
    def get_history(self):
        """Return transaction history."""
        return self._transaction_history.copy()
    
    def __str__(self):
        return f"BankAccount({self.owner}, balance=${self._balance:.2f})"


# Usage
account = BankAccount("Alice", 100)
print(account)

account.deposit(50)
print(f"After deposit: ${account.balance:.2f}")

account.withdraw(30)
print(f"After withdrawal: ${account.balance:.2f}")

print("\nTransaction history:")
for transaction in account.get_history():
    print(f"  {transaction}")
```

---

## Solution: Inheritance

```python
# inheritance.py
"""Demonstrate class inheritance."""


class Animal:
    """Base class for animals."""
    
    def __init__(self, name, species):
        self.name = name
        self.species = species
    
    def speak(self):
        """Make a sound (to be overridden)."""
        return "Some generic sound"
    
    def describe(self):
        """Describe the animal."""
        return f"{self.name} is a {self.species}"


class Dog(Animal):
    """Dog class inheriting from Animal."""
    
    def __init__(self, name, breed):
        super().__init__(name, "Dog")
        self.breed = breed
    
    def speak(self):
        """Dogs bark."""
        return f"{self.name} says: Woof!"
    
    def fetch(self):
        """Dogs can fetch."""
        return f"{self.name} is fetching the ball!"


class Cat(Animal):
    """Cat class inheriting from Animal."""
    
    def __init__(self, name, indoor=True):
        super().__init__(name, "Cat")
        self.indoor = indoor
    
    def speak(self):
        """Cats meow."""
        return f"{self.name} says: Meow!"
    
    def scratch(self):
        """Cats can scratch."""
        return f"{self.name} is scratching the furniture!"


# Usage
dog = Dog("Buddy", "Golden Retriever")
cat = Cat("Whiskers", indoor=True)

print(dog.describe())
print(dog.speak())
print(dog.fetch())

print()

print(cat.describe())
print(cat.speak())
print(cat.scratch())

# Polymorphism
animals = [dog, cat, Animal("Generic", "Unknown")]
for animal in animals:
    print(animal.speak())
```

---

## Solution: Abstract Base Classes

```python
# abstract_classes.py
"""Demonstrate abstract base classes."""

from abc import ABC, abstractmethod
import math


class Shape(ABC):
    """Abstract base class for shapes."""
    
    @abstractmethod
    def area(self):
        """Calculate area of the shape."""
        pass
    
    @abstractmethod
    def perimeter(self):
        """Calculate perimeter of the shape."""
        pass
    
    def describe(self):
        """Describe the shape."""
        return f"{self.__class__.__name__}: Area={self.area():.2f}, Perimeter={self.perimeter():.2f}"


class Rectangle(Shape):
    """Rectangle shape."""
    
    def __init__(self, width, height):
        self.width = width
        self.height = height
    
    def area(self):
        return self.width * self.height
    
    def perimeter(self):
        return 2 * (self.width + self.height)


class Circle(Shape):
    """Circle shape."""
    
    def __init__(self, radius):
        self.radius = radius
    
    def area(self):
        return math.pi * self.radius ** 2
    
    def perimeter(self):
        return 2 * math.pi * self.radius


class Triangle(Shape):
    """Triangle shape."""
    
    def __init__(self, a, b, c):
        self.a = a
        self.b = b
        self.c = c
    
    def area(self):
        # Heron's formula
        s = (self.a + self.b + self.c) / 2
        return math.sqrt(s * (s - self.a) * (s - self.b) * (s - self.c))
    
    def perimeter(self):
        return self.a + self.b + self.c


# Usage
shapes = [
    Rectangle(5, 3),
    Circle(4),
    Triangle(3, 4, 5)
]

for shape in shapes:
    print(shape.describe())
```

---

## Solution: Class Methods and Static Methods

```python
# class_methods.py
"""Demonstrate class methods and static methods."""

from datetime import date


class Employee:
    """Employee class with class and static methods."""
    
    # Class attribute
    company = "TechCorp"
    employee_count = 0
    
    def __init__(self, name, birth_year, salary):
        self.name = name
        self.birth_year = birth_year
        self.salary = salary
        Employee.employee_count += 1
    
    # Instance method
    def get_age(self):
        """Calculate employee age."""
        return date.today().year - self.birth_year
    
    # Class method - works with class, not instance
    @classmethod
    def set_company(cls, new_company):
        """Change company name for all employees."""
        cls.company = new_company
    
    @classmethod
    def get_employee_count(cls):
        """Get total number of employees."""
        return cls.employee_count
    
    @classmethod
    def from_birth_year(cls, name, birth_year, salary):
        """Alternative constructor from birth year."""
        return cls(name, birth_year, salary)
    
    # Static method - utility function, doesn't need class or instance
    @staticmethod
    def is_workday(day):
        """Check if day is a workday (Mon-Fri)."""
        return day.weekday() < 5
    
    @staticmethod
    def format_salary(salary):
        """Format salary as currency string."""
        return f"${salary:,.2f}"
    
    def __str__(self):
        return f"{self.name} ({self.get_age()} years old) - {Employee.format_salary(self.salary)}"


# Usage
emp1 = Employee("Alice", 1990, 75000)
emp2 = Employee("Bob", 1985, 85000)

print(emp1)
print(emp2)

print(f"\nTotal employees: {Employee.get_employee_count()}")
print(f"Company: {Employee.company}")

Employee.set_company("NewTechCorp")
print(f"Updated company: {emp1.company}")

today = date.today()
print(f"\nIs today a workday? {Employee.is_workday(today)}")
```

---

## Solution: Complete OOP Project - Library System

```python
# library_system.py
"""A library management system demonstrating OOP concepts."""

from datetime import date, timedelta
from abc import ABC, abstractmethod


class LibraryItem(ABC):
    """Abstract base class for library items."""
    
    def __init__(self, title, item_id):
        self.title = title
        self.item_id = item_id
        self.is_checked_out = False
        self.due_date = None
    
    @abstractmethod
    def get_checkout_period(self):
        """Return checkout period in days."""
        pass
    
    def checkout(self):
        """Check out the item."""
        if self.is_checked_out:
            raise ValueError(f"'{self.title}' is already checked out")
        self.is_checked_out = True
        self.due_date = date.today() + timedelta(days=self.get_checkout_period())
        return self.due_date
    
    def return_item(self):
        """Return the item."""
        if not self.is_checked_out:
            raise ValueError(f"'{self.title}' is not checked out")
        self.is_checked_out = False
        self.due_date = None
    
    def __str__(self):
        status = f"Due: {self.due_date}" if self.is_checked_out else "Available"
        return f"[{self.item_id}] {self.title} ({status})"


class Book(LibraryItem):
    """A book in the library."""
    
    def __init__(self, title, item_id, author, pages):
        super().__init__(title, item_id)
        self.author = author
        self.pages = pages
    
    def get_checkout_period(self):
        return 21  # 3 weeks
    
    def __str__(self):
        base = super().__str__()
        return f"Book: {base} by {self.author}"


class DVD(LibraryItem):
    """A DVD in the library."""
    
    def __init__(self, title, item_id, director, runtime_minutes):
        super().__init__(title, item_id)
        self.director = director
        self.runtime = runtime_minutes
    
    def get_checkout_period(self):
        return 7  # 1 week
    
    def __str__(self):
        base = super().__str__()
        return f"DVD: {base} ({self.runtime} min)"


class Magazine(LibraryItem):
    """A magazine in the library."""
    
    def __init__(self, title, item_id, issue_number):
        super().__init__(title, item_id)
        self.issue_number = issue_number
    
    def get_checkout_period(self):
        return 7  # 1 week
    
    def __str__(self):
        base = super().__str__()
        return f"Magazine: {base} Issue #{self.issue_number}"


class LibraryMember:
    """A library member who can borrow items."""
    
    MAX_ITEMS = 5
    
    def __init__(self, name, member_id):
        self.name = name
        self.member_id = member_id
        self.checked_out_items = []
    
    def checkout_item(self, item):
        """Checkout an item from the library."""
        if len(self.checked_out_items) >= self.MAX_ITEMS:
            raise ValueError(f"Maximum {self.MAX_ITEMS} items allowed")
        
        due_date = item.checkout()
        self.checked_out_items.append(item)
        return due_date
    
    def return_item(self, item):
        """Return an item to the library."""
        if item not in self.checked_out_items:
            raise ValueError("This item is not checked out by you")
        
        item.return_item()
        self.checked_out_items.remove(item)
    
    def list_items(self):
        """List all checked out items."""
        return self.checked_out_items.copy()
    
    def __str__(self):
        return f"Member: {self.name} ({self.member_id}) - {len(self.checked_out_items)} items"


class Library:
    """The library containing items and members."""
    
    def __init__(self, name):
        self.name = name
        self.catalog = {}  # item_id -> LibraryItem
        self.members = {}  # member_id -> LibraryMember
    
    def add_item(self, item):
        """Add an item to the catalog."""
        self.catalog[item.item_id] = item
    
    def add_member(self, member):
        """Register a new member."""
        self.members[member.member_id] = member
    
    def search_by_title(self, keyword):
        """Search items by title keyword."""
        keyword = keyword.lower()
        return [item for item in self.catalog.values() 
                if keyword in item.title.lower()]
    
    def get_available_items(self):
        """Get all available items."""
        return [item for item in self.catalog.values() 
                if not item.is_checked_out]
    
    def display_catalog(self):
        """Display the full catalog."""
        print(f"\n=== {self.name} Catalog ===")
        for item in self.catalog.values():
            print(f"  {item}")


# Demo usage
if __name__ == "__main__":
    # Create library
    library = Library("City Public Library")
    
    # Add items
    library.add_item(Book("Python Crash Course", "B001", "Eric Matthes", 544))
    library.add_item(Book("Clean Code", "B002", "Robert Martin", 464))
    library.add_item(DVD("Inception", "D001", "Christopher Nolan", 148))
    library.add_item(Magazine("National Geographic", "M001", 256))
    
    # Create member
    alice = LibraryMember("Alice Smith", "MEM001")
    library.add_member(alice)
    
    # Display catalog
    library.display_catalog()
    
    # Checkout items
    print(f"\n{alice}")
    
    book = library.catalog["B001"]
    due = alice.checkout_item(book)
    print(f"Checked out '{book.title}', due: {due}")
    
    dvd = library.catalog["D001"]
    due = alice.checkout_item(dvd)
    print(f"Checked out '{dvd.title}', due: {due}")
    
    # List member's items
    print(f"\n{alice.name}'s items:")
    for item in alice.list_items():
        print(f"  {item}")
    
    # Check available items
    print("\nAvailable items:")
    for item in library.get_available_items():
        print(f"  {item}")
    
    # Return an item
    alice.return_item(book)
    print(f"\nReturned '{book.title}'")
    print(f"{alice}")
```

---

## Expected Output

```
$ python library_system.py

=== City Public Library Catalog ===
  Book: [B001] Python Crash Course (Available) by Eric Matthes
  Book: [B002] Clean Code (Available) by Robert Martin
  DVD: [D001] Inception (Available) (148 min)
  Magazine: [M001] National Geographic (Available) Issue #256

Member: Alice Smith (MEM001) - 0 items
Checked out 'Python Crash Course', due: 2024-02-08
Checked out 'Inception', due: 2024-01-25

Alice Smith's items:
  Book: [B001] Python Crash Course (Due: 2024-02-08) by Eric Matthes
  DVD: [D001] Inception (Due: 2024-01-25) (148 min)

Available items:
  Book: [B002] Clean Code (Available) by Robert Martin
  Magazine: [M001] National Geographic (Available) Issue #256

Returned 'Python Crash Course'
Member: Alice Smith (MEM001) - 1 items
```
