# oop_demo.py - Object-Oriented Programming Demo
# Demo file for d006-demo-oop

print("=" * 50)
print("Python OOP Demo")
print("=" * 50)

# --- BASIC CLASS ---
print("\n--- BASIC CLASS ---")


class Dog:
    """A simple Dog class demonstrating OOP basics."""
    
    species = "Canis familiaris"  # Class attribute
    
    def __init__(self, name, age):
        self.name = name  # Instance attribute
        self.age = age
    
    def bark(self):
        print(f"{self.name} says Woof!")
    
    def describe(self):
        return f"{self.name} is {self.age} years old"
    
    def __str__(self):
        return f"Dog({self.name}, {self.age})"


buddy = Dog("Buddy", 3)
max_dog = Dog("Max", 5)

buddy.bark()
print(buddy.describe())
print(f"Species: {Dog.species}")
print(f"String representation: {buddy}")

# --- INHERITANCE ---
print("\n--- INHERITANCE ---")


class Animal:
    """Base class for all animals."""
    
    def __init__(self, name):
        self.name = name
    
    def speak(self):
        raise NotImplementedError("Subclasses must implement speak()")
    
    def describe(self):
        return f"I am {self.name}"


class Dog(Animal):
    """Dog inherits from Animal."""
    
    def speak(self):
        return f"{self.name} says Woof!"
    
    def fetch(self):
        return f"{self.name} fetches the ball!"


class Cat(Animal):
    """Cat inherits from Animal."""
    
    def speak(self):
        return f"{self.name} says Meow!"
    
    def scratch(self):
        return f"{self.name} scratches!"


buddy = Dog("Buddy")
whiskers = Cat("Whiskers")

print(buddy.describe())     # Inherited
print(buddy.speak())        # Overridden
print(buddy.fetch())        # Unique to Dog

print(whiskers.describe())  # Inherited
print(whiskers.speak())     # Overridden
print(whiskers.scratch())   # Unique to Cat

# --- POLYMORPHISM ---
print("\n--- POLYMORPHISM ---")

animals = [Dog("Buddy"), Cat("Whiskers"), Dog("Max"), Cat("Mittens")]

print("Animal Concert:")
for animal in animals:
    print(f"  {animal.speak()}")

# --- SUPER() ---
print("\n--- USING SUPER() ---")


class Animal:
    def __init__(self, name, age):
        self.name = name
        self.age = age


class Dog(Animal):
    def __init__(self, name, age, breed):
        super().__init__(name, age)
        self.breed = breed
    
    def describe(self):
        return f"{self.name} is a {self.age}-year-old {self.breed}"


rex = Dog("Rex", 4, "German Shepherd")
print(rex.describe())

# --- CHECKING TYPES ---
print("\n--- TYPE CHECKING ---")

print(f"Is rex a Dog? {isinstance(rex, Dog)}")
print(f"Is rex an Animal? {isinstance(rex, Animal)}")
print(f"Is Dog a subclass of Animal? {issubclass(Dog, Animal)}")

print("\n" + "=" * 50)
print("Demo Complete!")
