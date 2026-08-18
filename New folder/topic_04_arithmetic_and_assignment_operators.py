# 4. Arithmetic & Assignment Operators
# This file demonstrates arithmetic and assignment operators in Python.

print("Arithmetic & Assignment Operators in Python")
print("=" * 50)

# Arithmetic Operators
print("\n1. Arithmetic Operators:")
a = 18
b = 4

print(f"a = {a}, b = {b}")
print(f"a + b = {a + b}")   # Addition
print(f"a - b = {a - b}")   # Subtraction
print(f"a * b = {a * b}")   # Multiplication
print(f"a / b = {a / b}")   # Division (float)
print(f"a // b = {a // b}") # Floor division
print(f"a % b = {a % b}")   # Modulus (remainder)
print(f"a ** b = {a ** b}") # Exponentiation

# More examples with floats
x = 9.5
y = 1.5
print(f"\nWith floats: x = {x}, y = {y}")
print(f"x / y = {x / y}")
print(f"x // y = {x // y}")  # Floor division with floats
print(f"x % y = {x % y}")    # Modulus with floats

# Assignment Operators
print("\n2. Assignment Operators:")
counter = 2
print(f"Initial counter: {counter}")

counter += 7  # Same as counter = counter + 5
print(f"After counter += 7: {counter}")

counter -= 3  # Same as counter = counter - 2
print(f"After counter -= 3: {counter}")

counter *= 2  # Same as counter = counter * 3
print(f"After counter *= 2: {counter}")

counter /= 5  # Same as counter = counter / 4
print(f"After counter /= 5: {counter}")

# Reset for demo
counter = 12
print(f"\nReset counter to: {counter}")


counter //= 4  # Floor division assignment
print(f"After counter //= 4: {counter}")

counter %= 3   # Modulus assignment
print(f"After counter %= 3: {counter}")

counter **= 2  # Exponentiation assignment
print(f"After counter **= 2: {counter}")

# Combined assignment with other types
text = "Hi"
text += " Shivank"  # String concatenation assignment
print(f"\nString assignment: text = '{text}'")

numbers = [2, 4]
numbers += [6, 8]  # List concatenation assignment
print(f"List assignment: numbers = {numbers}")
# Operator Precedence Examples
print("\n3. Operator Precedence:")
result = 4 + 5 * 3
print(f"2 + 3 * 4 = {result} (multiplication before addition)")
result = (4 + 5) * 3
print(f"(2 + 3) * 4 = {result} (parentheses change precedence)")
result = 3 ** 2 + 2
print(f"2 ** 3 + 1 = {result} (exponentiation before addition)")
result = 3 ** (2 + 1)
print(f"2 ** (3 + 1) = {result} (parentheses change precedence)")
# Complex expression
expr = 12 + 4 * 3 ** 2 - 8 / 2
print(f"\nComplex expression: 10 + 5 * 2 ** 3 - 10 / 2 = {expr}")
print("Steps:")
print("  2 ** 3 = 8")
print("  5 * 8 = 40")
print("  10 / 2 = 5.0")
print("  10 + 40 - 5.0 = 45.0")
print("\nEnd of Arithmetic & Assignment Operators demonstration.")
