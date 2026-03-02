# d006: Demo - Object-Oriented Programming

## Overview

**Topic:** Classes, Objects, Inheritance, and Polymorphism  
**Type:** Hybrid (Component A + Component B)  
**Time:** 35-40 minutes  
**Prerequisites:** Written content c039-classes-and-objects.md through c043-scope.md

## Learning Objectives

By the end of this demo, trainees will be able to:

- Define classes with constructors, attributes, and methods
- Create objects and interact with them
- Implement inheritance and method overriding
- Understand polymorphism through practical examples

---

## Phase 1: The Concept (Whiteboard/Diagram)

**Time:** 10 minutes

### Setup

1. Open `diagrams/oop-hierarchy.mermaid` or draw on whiteboard.
2. Explain the relationship between classes and objects.

### Talking Points

**Classes vs Objects:**

- "A class is a blueprint. An object is a house built from that blueprint."
- "You define a class once. You can create many objects from it."

**The Four Pillars:**

1. **Encapsulation:** Bundle data and methods together
2. **Abstraction:** Hide complexity, expose simple interface
3. **Inheritance:** Create specialized versions of classes
4. **Polymorphism:** Same method name, different behavior

### Diagram Discussion

```
       Animal (Parent)
      /      \
   Dog        Cat
  /   \
Poodle  Bulldog
```

**Question for class:**
> "If Animal has a `speak()` method, how might Dog and Cat implement it differently?"

---

## Phase 2: Building Classes (Live Coding)

**Time:** 15 minutes

### Step 1: Basic Class

```python
class Dog:
    """A simple Dog class."""
    
    # Class attribute (shared by all instances)
    species = "Canis familiaris"
    
    def __init__(self, name, age):
        """Initialize a new Dog."""
        self.name = name  # Instance attribute
        self.age = age
    
    def bark(self):
        """Make the dog bark."""
        print(f"{self.name} says Woof!")
    
    def describe(self):
        """Return a description of the dog."""
        return f"{self.name} is {self.age} years old"

# Creating objects
buddy = Dog("Buddy", 3)
max_dog = Dog("Max", 5)

# Using methods
buddy.bark()           # Buddy says Woof!
print(buddy.describe())  # Buddy is 3 years old

# Accessing attributes
print(buddy.name)      # Buddy
print(Dog.species)     # Canis familiaris
```

**Talking Point:** "Notice `self` - it's how the object refers to itself. Every method gets it automatically."

### Step 2: Magic Methods (String Representation)

**Talking Point:** "Methods surrounded by double underscores like `__init__` are called 'dunder' or 'magic' methods. They allow our custom objects to hook into built-in Python behavior."

**Common Magic Methods:**

- **Initialization:** `__init__` (Creating objects)
- **String Representation:** `__str__` (for users), `__repr__` (for developers)
- **Math Operators:** `__add__` (+), `__sub__` (-)
- **Comparison:** `__eq__` (==), `__lt__` (<)
- **Collections:** `__len__` (length), `__getitem__` (indexing)
- **Iteration:** `__iter__` (for loops)

"Let's look at `__str__` and `__repr__`, which control how our object is converted to a string."

```python
class Dog:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    
    def __str__(self):
        """Human-readable string."""
        return f"Dog({self.name}, {self.age})"
    
    def __repr__(self):
        """Developer-friendly string."""
        return f"Dog(name='{self.name}', age={self.age})"

buddy = Dog("Buddy", 3)
print(buddy)       # Dog(Buddy, 3)
print(repr(buddy)) # Dog(name='Buddy', age=3)
```

---

## Phase 3: Inheritance

**Time:** 8 minutes

### Live Coding

```python
# Parent class
class Animal:
    def __init__(self, name):
        self.name = name
    
    def speak(self):
        """To be overridden by subclasses."""
        raise NotImplementedError("Subclasses must implement speak()")
    
    def describe(self):
        return f"I am {self.name}"

# Child classes
class Dog(Animal):
    def speak(self):
        return f"{self.name} says Woof!"
    
    def fetch(self):
        return f"{self.name} fetches the ball!"

class Cat(Animal):
    def speak(self):
        return f"{self.name} says Meow!"
    
    def scratch(self):
        return f"{self.name} scratches the furniture!"

# Create instances
buddy = Dog("Buddy")
whiskers = Cat("Whiskers")

# Inherited method
print(buddy.describe())     # I am Buddy
print(whiskers.describe())  # I am Whiskers

# Overridden method
print(buddy.speak())        # Buddy says Woof!
print(whiskers.speak())     # Whiskers says Meow!

# Unique methods
print(buddy.fetch())        # Buddy fetches the ball!
print(whiskers.scratch())   # Whiskers scratches the furniture!
```

---

## Phase 4: Polymorphism

**Time:** 5 minutes

### Live Coding

```python
# Polymorphism in action
animals = [Dog("Buddy"), Cat("Whiskers"), Dog("Max")]

for animal in animals:
    print(animal.speak())

# Output:
# Buddy says Woof!
# Whiskers says Meow!
# Max says Woof!

# Function that works with any Animal
def animal_concert(animals):
    """Make all animals speak."""
    print("Animal Concert!")
    print("-" * 20)
    for animal in animals:
        print(f"  {animal.speak()}")

animal_concert(animals)
```

**Talking Point:** "We don't check the type. We just call `speak()`. Python trusts that each object knows how to speak. This is duck typing - if it quacks like a duck..."

---

## Phase 5: Using super()

```python
class Animal:
    def __init__(self, name, age):
        self.name = name
        self.age = age

class Dog(Animal):
    def __init__(self, name, age, breed):
        super().__init__(name, age)  # Call parent's __init__
        self.breed = breed
    
    def describe(self):
        return f"{self.name} is a {self.age}-year-old {self.breed}"

buddy = Dog("Buddy", 3, "Golden Retriever")
print(buddy.describe())  # Buddy is a 3-year-old Golden Retriever
```

---

## Wrap-Up

**Recap Questions:**

1. What's the difference between a class and an object?
2. What does `__init__` do?
3. How does inheritance help us avoid code duplication?
4. What is polymorphism?

**Week 1 Complete!**
> "You now have the foundations: Agile workflow, Git for version control, and Python fundamentals including OOP. Next week, we'll build on this with more advanced topics."

---

## Files Generated

- `diagrams/oop-hierarchy.mermaid`
- `code/oop_demo.py`
- `d006-demo-oop.md` (this file)
