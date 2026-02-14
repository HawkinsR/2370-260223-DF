# greeting.py - A simple introduction to Python I/O
# Demo file for d003-demo-python-basics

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
