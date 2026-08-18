# 20. Defining Functions
# This file demonstrates how to define functions in Python.

print("Defining Functions in Python")
print("=" * 35)

# Simple function definition
print("\n1. Simple function definition:")
def greet():
    print("Hello, World!")

# Calling the function
greet()

# Function with parameters
print("\n2. Function with parameters:")
def greet_person(name):
    print(f"Hello, {name}!")

greet_person("Shivank")
greet_person("Arjun")

# Function with multiple parameters
print("\n3. Function with multiple parameters:")
def add_numbers(a, b):
    return a + b

result = add_numbers(7, 4)
print(f"5 + 3 = {result}")

# Function with default parameters
print("\n4. Function with default parameters:")
def greet_with_greeting(name, greeting="Hello"):
    print(f"{greeting}, {name}!")

greet_with_greeting("Shivank")  # Uses default greeting
greet_with_greeting("Arjun", "Hey")  # Overrides default

# Function with keyword arguments
print("\n5. Function with keyword arguments:")
def describe_pet(animal_type, pet_name):
    print(f"I have a {animal_type} named {pet_name}.")

describe_pet("rabbit", "Rohan")
describe_pet(pet_name="Harry", animal_type="hamster")  # Order doesn't matter with keywords

# Function that returns a value
print("\n6. Function that returns a value:")
def square(number):
    return number ** 2

print(f"Square of 4 is {square(4)}")

# Function that returns multiple values (as a tuple)
print("\n7. Function that returns multiple values:")
def get_name_and_age():
    return "Alice", 25

name, age = get_name_and_age()
print(f"Name: {name}, Age: {age}")

# Function with docstring
print("\n8. Function with docstring:")
def calculate_area(length, width):
    """
    Calculate the area of a rectangle.

    Args:
        length (float): The length of the rectangle
        width (float): The width of the rectangle

    Returns:
        float: The area of the rectangle
    """
    return length * width

print(f"Area of rectangle (5x3): {calculate_area(5, 3)}")
print(f"Docstring: {calculate_area.__doc__}")

# Function as an object (can be assigned to variables, passed as arguments)
print("\n9. Function as an object:")
def multiply(x, y):
    return x * y

# Assign function to a variable
operation = multiply
print(f"Using operation variable: {operation(4, 5)}")

# Pass function as argument
def apply_operation(func, a, b):
    return func(a, b)

print(f"Applying multiply to 6 and 7: {apply_operation(multiply, 6, 7)}")

# Lambda functions (anonymous functions)
print("\n10. Lambda functions:")
# Regular function
def double(x):
    return x * 2

# Equivalent lambda
double_lambda = lambda x: x * 2

print(f"Double of 5 (regular): {double(5)}")
print(f"Double of 5 (lambda): {double_lambda(5)}")

# Using lambda with built-in functions like map, filter
numbers = [1, 2, 3, 4, 5]
squared = list(map(lambda x: x**2, numbers))
print(f"Numbers: {numbers}")
print(f"Squared: {squared}")

even_numbers = list(filter(lambda x: x % 2 == 0, numbers))
print(f"Even numbers: {even_numbers}")

print("\nEnd of defining functions demonstration.")
