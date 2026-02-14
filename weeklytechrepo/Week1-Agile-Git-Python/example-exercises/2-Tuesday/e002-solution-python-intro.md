# Example Solutions: Python Introduction

These are example solutions for the e002 Python Introduction exercise.

---

## Solution: Hello World

```python
# hello.py
"""First Python program."""

print("Hello, World!")
print("Welcome to Python programming!")
```

---

## Solution: Variables and Data Types

```python
# variables.py
"""Demonstrate Python variables and data types."""

# String variables
name = "Alice"
greeting = "Hello"

# Integer variables
age = 25
year = 2024

# Float variables
height = 5.8
pi = 3.14159

# Boolean variables
is_student = True
has_completed = False

# Print all variables with their types
print(f"Name: {name} (type: {type(name).__name__})")
print(f"Age: {age} (type: {type(age).__name__})")
print(f"Height: {height} (type: {type(height).__name__})")
print(f"Is Student: {is_student} (type: {type(is_student).__name__})")
```

---

## Solution: String Operations

```python
# strings.py
"""Demonstrate string operations."""

# String creation
first_name = "John"
last_name = "Doe"

# Concatenation
full_name = first_name + " " + last_name
print(f"Full name: {full_name}")

# String methods
message = "  Hello, Python World!  "
print(f"Original: '{message}'")
print(f"Stripped: '{message.strip()}'")
print(f"Uppercase: '{message.upper()}'")
print(f"Lowercase: '{message.lower()}'")
print(f"Title Case: '{message.title()}'")

# String slicing
text = "Python Programming"
print(f"\nSlicing examples with '{text}':")
print(f"First 6 chars: {text[:6]}")
print(f"Last 11 chars: {text[7:]}")
print(f"Every 2nd char: {text[::2]}")
print(f"Reversed: {text[::-1]}")

# String formatting
name = "Alice"
age = 30
# f-string (recommended)
print(f"{name} is {age} years old.")
# format method
print("{} is {} years old.".format(name, age))
# % formatting (older style)
print("%s is %d years old." % (name, age))
```

---

## Solution: User Input

```python
# user_input.py
"""Demonstrate user input handling."""

# Get user's name
name = input("What is your name? ")
print(f"Hello, {name}!")

# Get user's age (with type conversion)
age_str = input("How old are you? ")
age = int(age_str)
birth_year = 2024 - age
print(f"You were born around {birth_year}.")

# Get a float value
height_str = input("What is your height in feet? ")
height = float(height_str)
height_cm = height * 30.48
print(f"That's {height_cm:.1f} centimeters.")
```

---

## Solution: Basic Math Operations

```python
# math_operations.py
"""Demonstrate basic math operations."""

# Arithmetic operators
a = 15
b = 4

print(f"a = {a}, b = {b}")
print(f"Addition: a + b = {a + b}")
print(f"Subtraction: a - b = {a - b}")
print(f"Multiplication: a * b = {a * b}")
print(f"Division: a / b = {a / b}")
print(f"Floor Division: a // b = {a // b}")
print(f"Modulus: a % b = {a % b}")
print(f"Exponent: a ** b = {a ** b}")

# Using the math module
import math

number = 16
print(f"\nMath module examples with {number}:")
print(f"Square root: {math.sqrt(number)}")
print(f"Ceiling of 4.3: {math.ceil(4.3)}")
print(f"Floor of 4.7: {math.floor(4.7)}")
print(f"Pi: {math.pi}")
print(f"e: {math.e}")
```

---

## Solution: Simple Calculator

```python
# calculator.py
"""A simple calculator program."""

def calculator():
    """Perform basic calculations based on user input."""
    print("=== Simple Calculator ===")
    print("Operations: +, -, *, /")
    
    # Get input
    num1 = float(input("Enter first number: "))
    operator = input("Enter operator (+, -, *, /): ")
    num2 = float(input("Enter second number: "))
    
    # Perform calculation
    if operator == "+":
        result = num1 + num2
    elif operator == "-":
        result = num1 - num2
    elif operator == "*":
        result = num1 * num2
    elif operator == "/":
        if num2 != 0:
            result = num1 / num2
        else:
            print("Error: Cannot divide by zero!")
            return
    else:
        print("Error: Invalid operator!")
        return
    
    print(f"Result: {num1} {operator} {num2} = {result}")


if __name__ == "__main__":
    calculator()
```

---

## Solution: Temperature Converter

```python
# temperature.py
"""Convert temperatures between Celsius and Fahrenheit."""

def celsius_to_fahrenheit(celsius):
    """Convert Celsius to Fahrenheit."""
    return (celsius * 9/5) + 32


def fahrenheit_to_celsius(fahrenheit):
    """Convert Fahrenheit to Celsius."""
    return (fahrenheit - 32) * 5/9


def main():
    """Main function to run temperature converter."""
    print("=== Temperature Converter ===")
    print("1. Celsius to Fahrenheit")
    print("2. Fahrenheit to Celsius")
    
    choice = input("Enter choice (1 or 2): ")
    
    if choice == "1":
        celsius = float(input("Enter temperature in Celsius: "))
        fahrenheit = celsius_to_fahrenheit(celsius)
        print(f"{celsius}C = {fahrenheit:.2f}F")
    elif choice == "2":
        fahrenheit = float(input("Enter temperature in Fahrenheit: "))
        celsius = fahrenheit_to_celsius(fahrenheit)
        print(f"{fahrenheit}F = {celsius:.2f}C")
    else:
        print("Invalid choice!")


if __name__ == "__main__":
    main()
```

---

## Expected Output Examples

```
$ python hello.py
Hello, World!
Welcome to Python programming!

$ python calculator.py
=== Simple Calculator ===
Operations: +, -, *, /
Enter first number: 10
Enter operator (+, -, *, /): *
Enter second number: 5
Result: 10.0 * 5.0 = 50.0

$ python temperature.py
=== Temperature Converter ===
1. Celsius to Fahrenheit
2. Fahrenheit to Celsius
Enter choice (1 or 2): 1
Enter temperature in Celsius: 100
100.0C = 212.00F
```
