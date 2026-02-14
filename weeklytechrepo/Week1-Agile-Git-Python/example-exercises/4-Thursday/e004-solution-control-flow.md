# Example Solutions: Control Flow

These are example solutions for the e004 Control Flow exercise.

---

## Solution: Conditional Statements

```python
# conditionals.py
"""Demonstrate conditional statements."""

# Basic if-else
age = 18

if age >= 18:
    print("You are an adult")
else:
    print("You are a minor")

# if-elif-else chain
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

# Nested conditionals
has_license = True
age = 25

if age >= 16:
    if has_license:
        print("You can drive")
    else:
        print("You need to get a license")
else:
    print("You are too young to drive")

# Ternary operator
status = "adult" if age >= 18 else "minor"
print(f"Status: {status}")

# Multiple conditions with and/or
temperature = 72
humidity = 45

if temperature > 60 and temperature < 80 and humidity < 60:
    print("Weather is pleasant")
elif temperature >= 80 or humidity >= 60:
    print("It's hot or humid")
else:
    print("It's cold")
```

---

## Solution: Loops

```python
# loops.py
"""Demonstrate loop structures."""

# For loop with range
print("Counting 1 to 5:")
for i in range(1, 6):
    print(f"  {i}")

# For loop with list
fruits = ["apple", "banana", "cherry"]
print("\nFruits:")
for fruit in fruits:
    print(f"  {fruit}")

# For loop with enumerate
print("\nFruits with index:")
for index, fruit in enumerate(fruits):
    print(f"  {index}: {fruit}")

# For loop with dictionary
person = {"name": "Alice", "age": 30, "city": "NYC"}
print("\nPerson details:")
for key, value in person.items():
    print(f"  {key}: {value}")

# While loop
print("\nCountdown:")
count = 5
while count > 0:
    print(f"  {count}")
    count -= 1
print("  Liftoff!")

# While with break
print("\nSearching for 'c':")
letters = ['a', 'b', 'c', 'd', 'e']
for letter in letters:
    if letter == 'c':
        print(f"  Found '{letter}'!")
        break
    print(f"  Checking '{letter}'...")

# Continue to skip iterations
print("\nOdd numbers only:")
for i in range(1, 11):
    if i % 2 == 0:
        continue
    print(f"  {i}")

# Nested loops
print("\nMultiplication table (1-5):")
for i in range(1, 6):
    for j in range(1, 6):
        print(f"{i*j:4}", end="")
    print()  # New line after each row
```

---

## Solution: Loop with Else

```python
# loop_else.py
"""Demonstrate loop-else pattern."""

# For-else: else runs if loop completes without break
def find_prime_factor(n):
    """Find smallest prime factor of n."""
    for i in range(2, n):
        if n % i == 0:
            print(f"Smallest prime factor of {n} is {i}")
            break
    else:
        print(f"{n} is prime!")


find_prime_factor(17)  # Prime
find_prime_factor(24)  # Not prime

# While-else
def search_value(items, target):
    """Search for target in items."""
    index = 0
    while index < len(items):
        if items[index] == target:
            print(f"Found {target} at index {index}")
            break
        index += 1
    else:
        print(f"{target} not found in list")


numbers = [1, 3, 5, 7, 9]
search_value(numbers, 5)
search_value(numbers, 4)
```

---

## Solution: Functions

```python
# functions.py
"""Demonstrate function definitions."""

# Basic function
def greet(name):
    """Greet a person by name."""
    return f"Hello, {name}!"


print(greet("Alice"))

# Function with default parameters
def greet_formal(name, title="Mr."):
    """Greet with formal title."""
    return f"Hello, {title} {name}!"


print(greet_formal("Smith"))
print(greet_formal("Johnson", "Dr."))

# Function with multiple parameters
def calculate_total(price, quantity, tax_rate=0.08):
    """Calculate total with tax."""
    subtotal = price * quantity
    tax = subtotal * tax_rate
    total = subtotal + tax
    return total


print(f"Total: ${calculate_total(10.00, 3):.2f}")

# Function with *args
def sum_all(*numbers):
    """Sum all provided numbers."""
    return sum(numbers)


print(f"Sum: {sum_all(1, 2, 3, 4, 5)}")

# Function with **kwargs
def print_info(**kwargs):
    """Print all keyword arguments."""
    for key, value in kwargs.items():
        print(f"  {key}: {value}")


print("Person info:")
print_info(name="Alice", age=30, city="NYC")

# Return multiple values
def get_min_max(numbers):
    """Get minimum and maximum from list."""
    return min(numbers), max(numbers)


nums = [3, 1, 4, 1, 5, 9, 2, 6]
minimum, maximum = get_min_max(nums)
print(f"Min: {minimum}, Max: {maximum}")

# Lambda functions
square = lambda x: x ** 2
print(f"Square of 5: {square(5)}")

# Using lambda with built-in functions
points = [(1, 2), (3, 1), (5, 4), (2, 3)]
sorted_by_y = sorted(points, key=lambda p: p[1])
print(f"Sorted by y: {sorted_by_y}")
```

---

## Solution: Number Guessing Game

```python
# guessing_game.py
"""Number guessing game implementation."""

import random


def play_game():
    """Play a number guessing game."""
    secret = random.randint(1, 100)
    attempts = 0
    max_attempts = 7
    
    print("=== Number Guessing Game ===")
    print(f"I'm thinking of a number between 1 and 100.")
    print(f"You have {max_attempts} attempts.")
    
    while attempts < max_attempts:
        attempts += 1
        remaining = max_attempts - attempts
        
        try:
            guess = int(input(f"\nAttempt {attempts}: Enter your guess: "))
        except ValueError:
            print("Please enter a valid number!")
            attempts -= 1  # Don't count invalid input
            continue
        
        if guess < 1 or guess > 100:
            print("Please guess between 1 and 100!")
            attempts -= 1
            continue
        
        if guess == secret:
            print(f"\nCongratulations! You guessed it in {attempts} attempts!")
            return True
        elif guess < secret:
            print(f"Too low! {remaining} attempts remaining.")
        else:
            print(f"Too high! {remaining} attempts remaining.")
    
    print(f"\nGame over! The number was {secret}.")
    return False


def main():
    """Main game loop."""
    while True:
        play_game()
        play_again = input("\nPlay again? (y/n): ").lower()
        if play_again != 'y':
            print("Thanks for playing!")
            break


if __name__ == "__main__":
    main()
```

---

## Solution: FizzBuzz

```python
# fizzbuzz.py
"""Classic FizzBuzz implementation."""

def fizzbuzz(n):
    """Return FizzBuzz result for number n."""
    if n % 15 == 0:
        return "FizzBuzz"
    elif n % 3 == 0:
        return "Fizz"
    elif n % 5 == 0:
        return "Buzz"
    else:
        return str(n)


def print_fizzbuzz(limit):
    """Print FizzBuzz sequence up to limit."""
    for i in range(1, limit + 1):
        print(fizzbuzz(i))


# Run FizzBuzz for 1-30
print_fizzbuzz(30)
```

---

## Solution: Prime Number Checker

```python
# prime_checker.py
"""Check if numbers are prime."""

def is_prime(n):
    """Check if n is a prime number."""
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    
    # Check odd numbers up to square root
    for i in range(3, int(n ** 0.5) + 1, 2):
        if n % i == 0:
            return False
    return True


def get_primes_up_to(limit):
    """Get all prime numbers up to limit."""
    return [n for n in range(2, limit + 1) if is_prime(n)]


# Test
print("Primes up to 50:")
print(get_primes_up_to(50))

# Check specific numbers
test_numbers = [1, 2, 17, 24, 97, 100]
for n in test_numbers:
    status = "is prime" if is_prime(n) else "is not prime"
    print(f"{n} {status}")
```

---

## Expected Output

```
$ python fizzbuzz.py
1
2
Fizz
4
Buzz
Fizz
7
8
Fizz
Buzz
11
Fizz
13
14
FizzBuzz
...

$ python prime_checker.py
Primes up to 50:
[2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]
1 is not prime
2 is prime
17 is prime
24 is not prime
97 is prime
100 is not prime
```
