# control_flow_demo.py - Control Flow Demo
# Demo file for d005-demo-control-flow

print("=" * 50)
print("Python Control Flow Demo")
print("=" * 50)

# --- CONDITIONALS ---
print("\n--- CONDITIONALS ---")

age = 20
if age >= 18:
    print(f"Age {age}: You are an adult")
else:
    print(f"Age {age}: You are a minor")

score = 85
if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
elif score >= 70:
    grade = "C"
else:
    grade = "F"
print(f"Score {score} = Grade {grade}")

# Ternary
status = "adult" if age >= 18 else "minor"
print(f"Ternary result: {status}")

# --- FOR LOOPS ---
print("\n--- FOR LOOPS ---")

fruits = ["apple", "banana", "cherry"]
print("Fruits:")
for fruit in fruits:
    print(f"  - {fruit}")

print("\nRange 0-4:")
for i in range(5):
    print(f"  {i}", end=" ")
print()

print("\nEnumerate:")
for index, fruit in enumerate(fruits):
    print(f"  {index}: {fruit}")

# --- WHILE LOOPS ---
print("\n--- WHILE LOOPS ---")

count = 0
print("Counting to 4:")
while count < 5:
    print(f"  {count}", end=" ")
    count += 1
print()

# --- FUNCTIONS ---
print("\n--- FUNCTIONS ---")


def greet(name, greeting="Hello"):
    """Greet someone with a customizable greeting."""
    return f"{greeting}, {name}!"


print(greet("Alice"))
print(greet("Bob", "Welcome"))


def get_stats(numbers):
    """Return min, max, and sum of a list."""
    return min(numbers), max(numbers), sum(numbers)


nums = [3, 1, 4, 1, 5, 9, 2, 6]
low, high, total = get_stats(nums)
print(f"Stats of {nums}: min={low}, max={high}, sum={total}")

# --- LAMBDA ---
print("\n--- LAMBDA ---")

numbers = [1, 2, 3, 4, 5]

squares = list(map(lambda x: x ** 2, numbers))
print(f"Squares: {squares}")

evens = list(filter(lambda x: x % 2 == 0, numbers))
print(f"Evens: {evens}")

words = ["banana", "pie", "apple"]
by_length = sorted(words, key=lambda x: len(x))
print(f"Sorted by length: {by_length}")

# --- FIZZBUZZ ---
print("\n--- FIZZBUZZ (1-15) ---")


def fizzbuzz(n):
    for i in range(1, n + 1):
        if i % 3 == 0 and i % 5 == 0:
            print("FizzBuzz", end=" ")
        elif i % 3 == 0:
            print("Fizz", end=" ")
        elif i % 5 == 0:
            print("Buzz", end=" ")
        else:
            print(i, end=" ")
    print()


fizzbuzz(15)

print("\n" + "=" * 50)
print("Demo Complete!")
