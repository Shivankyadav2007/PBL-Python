# 22. Return Values
# This file demonstrates return values in Python functions.

print("Return Values in Python")
print("=" * 25)

# 1. Functions that don't return a value (implicitly return None)
print("\n1. Functions that don't return a value:")
def greet():
    print("Hello!")

result = greet()
print(f"Result of greet(): {result} (type: {type(result)})")

# 2. Functions that return a single value
print("\n2. Functions that return a single value:")
def add_numbers(a, b):
    return a + b

sum_result = add_numbers(7, 6)
print(f"3 + 5 = {sum_result}")

# 3. Functions that return multiple values (as a tuple)
print("\n3. Functions that return multiple values:")
def get_name_and_age():
    return "Shivank", 19

name, age = get_name_and_age()
print(f"Name: {name}, Age: {age}")

# You can also access the tuple directly
person_info = get_name_and_age()
print(f"Person info as tuple: {person_info}")
print(f"First element: {person_info[0]}")
print(f"Second element: {person_info[1]}")

# 4. Returning different types based on conditions
print("\n4. Returning different types:")
def get_direction(x, y):
    if x > 0 and y > 0:
        return "NE"
    elif x < 0 and y > 0:
        return "NW"
    elif x < 0 and y < 0:
        return "SW"
    elif x > 0 and y < 0:
        return "SE"
    elif x == 0 and y != 0:
        return "N" if y > 0 else "S"
    elif y == 0 and x != 0:
        return "E" if x > 0 else "W"
    else:
        return "origin"

print(f"Direction for (3, 4): {get_direction(3, 4)}")
print(f"Direction for (-2, 5): {get_direction(-2, 5)}")
print(f"Direction for (0, 0): {get_direction(0, 0)}")

# 5. Early returns
print("\n5. Early returns:")
def is_even(number):
    if number % 2 == 0:
        return True
    return False  # This line only runs if number is odd

print(f"Is 4 even? {is_even(4)}")
print(f"Is 7 even? {is_even(7)}")

# More practical example with early return
def find_item(items, target):
    for item in items:
        if item == target:
            return True  # Early return - found the item
    return False  # Only reached if item wasn't found

inventory = ["sword", "shield", "potion", "armor"]
print(f"Is 'potion' in inventory? {find_item(inventory, 'potion')}")
print(f"Is 'gold' in inventory? {find_item(inventory, 'gold')}")

# 6. Returning complex data structures
print("\n6. Returning complex data structures:")
def create_person(name, age, city):
    return {
        "name": name,
        "age": age,
        "city": city,
        "is_adult": age >= 18
    }

person = create_person("Bob", 25, "New York")
print(f"Person: {person}")
print(f"Is adult: {person['is_adult']}")

# 7. Returning functions (higher-order functions)
print("\n7. Returning functions:")
def make_multiplier(factor):
    def multiplier(x):
        return x * factor
    return multiplier

double = make_multiplier(2)
triple = make_multiplier(3)

print(f"Double of 5: {double(5)}")
print(f"Triple of 5: {triple(5)}")

# 8. Returning None explicitly
print("\n8. Returning None explicitly:")
def do_nothing():
    return None

result = do_nothing()
print(f"Do nothing returned: {result}")

# 9. Practical example: temperature conversion
print("\n9. Practical example - Temperature conversion:")
def celsius_to_fahrenheit(celsius):
    return (celsius * 9/5) + 32

def fahrenheit_to_celsius(fahrenheit):
    return (fahrenheit - 32) * 5/9

temp_c = 25
temp_f = celsius_to_fahrenheit(temp_c)
print(f"{temp_c}°C = {temp_f}°F")

temp_f = 77
temp_c = fahrenheit_to_celsius(temp_f)
print(f"{temp_f}°F = {temp_c}°C")

# 10. Practical example: quadratic formula solver
print("\n10. Practical example - Quadratic formula:")
import math

def solve_quadratic(a, b, c):
    """Solve ax^2 + bx + c = 0, returning roots as a tuple."""
    discriminant = b**2 - 4*a*c

    if discriminant < 0:
        return ()  # No real roots
    elif discriminant == 0:
        root = -b / (2*a)
        return (root,)  # One real root (as tuple)
    else:
        root1 = (-b + math.sqrt(discriminant)) / (2*a)
        root2 = (-b - math.sqrt(discriminant)) / (2*a)
        return (root1, root2)  # Two real roots

# Test cases
print(f"x^2 - 5x + 6 = 0 -> Roots: {solve_quadratic(1, -5, 6)}")
print(f"x^2 + 2x + 1 = 0 -> Roots: {solve_quadratic(1, 2, 1)}")
print(f"x^2 + x + 1 = 0 -> Roots: {solve_quadratic(1, 1, 1)} (no real roots)")

print("\nEnd of return values demonstration.")
