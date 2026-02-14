# Demo: Testing with pytest

## Overview

This demo covers writing and running tests with pytest, including fixtures and parametrization. This is a **Code-focused** demo with emphasis on practical testing patterns.

**Estimated Time:** 30 minutes

---

## Phase 1: The Concept (Brief Discussion)

**Time:** 5 minutes

### Key Concepts to Cover

1. **Test Structure:** Arrange-Act-Assert pattern.
2. **Fixtures:** Setup and teardown shared across tests.
3. **Parametrize:** Running the same test with different inputs.

### Test Organization Diagram

```
tests/
  |-- conftest.py      (shared fixtures)
  |-- test_calculator.py
  |-- test_user.py
```

---

## Phase 2: The Code (Live Implementation)

**Time:** 25 minutes

### Step 1: Create the Module to Test

Create `code/calculator.py`:

```python
"""Simple calculator module for demonstration."""


class Calculator:
    """Basic calculator with history tracking."""
    
    def __init__(self):
        self.history = []
    
    def add(self, a, b):
        """Add two numbers."""
        result = a + b
        self.history.append(f"{a} + {b} = {result}")
        return result
    
    def subtract(self, a, b):
        """Subtract b from a."""
        result = a - b
        self.history.append(f"{a} - {b} = {result}")
        return result
    
    def multiply(self, a, b):
        """Multiply two numbers."""
        result = a * b
        self.history.append(f"{a} * {b} = {result}")
        return result
    
    def divide(self, a, b):
        """Divide a by b. Raises ValueError if b is zero."""
        if b == 0:
            raise ValueError("Cannot divide by zero")
        result = a / b
        self.history.append(f"{a} / {b} = {result}")
        return result
    
    def clear_history(self):
        """Clear the calculation history."""
        self.history = []
```

### Step 2: Create Basic Tests

Create `code/test_calculator.py`:

```python
"""Tests for the calculator module."""

import pytest
from calculator import Calculator


class TestCalculatorBasics:
    """Basic operation tests."""
    
    def test_add_positive_numbers(self):
        """Test addition with positive numbers."""
        calc = Calculator()
        result = calc.add(2, 3)
        assert result == 5
    
    def test_add_negative_numbers(self):
        """Test addition with negative numbers."""
        calc = Calculator()
        result = calc.add(-2, -3)
        assert result == -5
    
    def test_subtract(self):
        """Test subtraction."""
        calc = Calculator()
        result = calc.subtract(10, 4)
        assert result == 6
    
    def test_multiply(self):
        """Test multiplication."""
        calc = Calculator()
        result = calc.multiply(3, 4)
        assert result == 12
    
    def test_divide(self):
        """Test division."""
        calc = Calculator()
        result = calc.divide(10, 2)
        assert result == 5.0
```

**Run the tests:**

```bash
cd code
pytest test_calculator.py -v
```

### Step 3: Testing Exceptions

Add to `test_calculator.py`:

```python
class TestCalculatorExceptions:
    """Exception handling tests."""
    
    def test_divide_by_zero_raises_error(self):
        """Division by zero should raise ValueError."""
        calc = Calculator()
        with pytest.raises(ValueError):
            calc.divide(10, 0)
    
    def test_divide_by_zero_error_message(self):
        """Check the error message for division by zero."""
        calc = Calculator()
        with pytest.raises(ValueError, match="Cannot divide by zero"):
            calc.divide(10, 0)
```

### Step 4: Using Fixtures

Add to `test_calculator.py`:

```python
# Fixture at module level
@pytest.fixture
def calculator():
    """Provide a fresh Calculator instance for each test."""
    return Calculator()


@pytest.fixture
def calculator_with_history(calculator):
    """Provide a Calculator with some history."""
    calculator.add(1, 2)
    calculator.multiply(3, 4)
    return calculator


class TestWithFixtures:
    """Tests using fixtures."""
    
    def test_history_tracking(self, calculator):
        """Test that operations are tracked in history."""
        calculator.add(5, 3)
        calculator.multiply(2, 4)
        
        assert len(calculator.history) == 2
        assert "5 + 3 = 8" in calculator.history
        assert "2 * 4 = 8" in calculator.history
    
    def test_clear_history(self, calculator_with_history):
        """Test clearing the history."""
        assert len(calculator_with_history.history) == 2
        
        calculator_with_history.clear_history()
        
        assert len(calculator_with_history.history) == 0
```

### Step 5: Parametrized Tests

Add to `test_calculator.py`:

```python
class TestParametrized:
    """Parametrized tests for multiple inputs."""
    
    @pytest.mark.parametrize("a, b, expected", [
        (2, 3, 5),
        (0, 0, 0),
        (-1, 1, 0),
        (100, 200, 300),
        (-5, -3, -8),
    ])
    def test_add_various_inputs(self, calculator, a, b, expected):
        """Test addition with various input combinations."""
        result = calculator.add(a, b)
        assert result == expected
    
    @pytest.mark.parametrize("a, b, expected", [
        (10, 2, 5.0),
        (9, 3, 3.0),
        (1, 4, 0.25),
        (-10, 2, -5.0),
    ])
    def test_divide_various_inputs(self, calculator, a, b, expected):
        """Test division with various input combinations."""
        result = calculator.divide(a, b)
        assert result == expected
```

### Step 6: Create conftest.py for Shared Fixtures

Create `code/conftest.py`:

```python
"""Shared fixtures for all tests."""

import pytest


@pytest.fixture(scope="session")
def global_config():
    """Session-scoped fixture available to all tests."""
    return {
        "precision": 2,
        "max_history": 100,
    }


@pytest.fixture
def sample_numbers():
    """Provide sample numbers for testing."""
    return [1, 2, 3, 4, 5, 10, 20, 50, 100]
```

### Step 7: Using Markers

Add to `test_calculator.py`:

```python
class TestWithMarkers:
    """Tests demonstrating pytest markers."""
    
    @pytest.mark.slow
    def test_large_calculation(self, calculator):
        """Slow test marked for optional skipping."""
        result = 0
        for i in range(1000):
            result = calculator.add(result, i)
        assert result == sum(range(1000))
    
    @pytest.mark.skip(reason="Feature not implemented yet")
    def test_future_feature(self, calculator):
        """Skipped test for upcoming feature."""
        pass
    
    @pytest.mark.skipif(True, reason="Demonstrating conditional skip")
    def test_conditional_skip(self, calculator):
        """Conditionally skipped test."""
        pass
```

### Step 8: Run Tests with Different Options

```bash
# Run all tests verbosely
pytest -v

# Run only tests matching a pattern
pytest -v -k "add"

# Run and show print output
pytest -v -s

# Stop on first failure
pytest -x

# Skip slow tests
pytest -v -m "not slow"

# Generate coverage report (if pytest-cov installed)
# pytest --cov=calculator --cov-report=html
```

---

## Wrap-Up Discussion

- **Arrange-Act-Assert:** Keep tests clear and focused.
- **Fixtures:** Share setup code, not test state.
- **Parametrize:** One test function, multiple test cases.
- **Markers:** Organize and categorize tests.

## Common Issues to Address

1. Tests that depend on each other (not isolated).
2. Over-mocking leading to tests that pass but code fails.
3. Not testing edge cases (empty input, None, etc.).
