# 19. break, continue, and pass
# This file demonstrates break, continue, and pass statements in Python.

print("Break, Continue, and Pass Statements in Python")
print("=" * 50)

# Break statement
print("\n1. Break statement:")
print("Breaking out of a loop early:")
for i in range(1, 11):
    if i == 6:
        print(f"Breaking at i = {i}")
        break
    print(f"i = {i}")
print("Loop ended due to break")

# Break in while loop
print("\n2. Break in while loop:")
count = 1
while True:
    print(f"Count: {count}")
    count += 1
    if count >= 4:
        print("Breaking out of while loop")
        break
print("While loop ended")

# Continue statement
print("\n3. Continue statement:")
print("Skipping certain iterations:")
for i in range(1, 11):
    if i % 2 == 0:  # If even number
        print(f"Skipping {i} (even)")
        continue
    print(f"i = {i} (odd)")
print("Loop ended")

# Continue in while loop
print("\n4. Continue in while loop:")
count = 1
while count < 12:
    count += 1
    if count % 2 == 0:  # Skip even numbers
        continue
    print(f"Count: {count} (odd)")
print("While loop ended")

# Pass statement
print("\n5. Pass statement:")
print("Using pass as a placeholder:")
for i in range(1, 6):
    if i == 3:
        print(f"Encountered {i}, doing nothing for now (pass)")
        pass  # Do nothing, just a placeholder
    print(f"Processing i = {i}")
print("Loop ended")

# Pass in function definition
print("\n6. Pass in function definition:")
def future_function():
    pass  # TODO: implement this function later

def another_function():
    print("This function is implemented")
    pass  # Can also be at the end

print("Calling future_function():")
future_function()
print("Calling another_function():")
another_function()

# Pass in class definition
print("\n7. Pass in class definition:")
class FutureClass:
    pass  # TODO: implement this class later

class AnotherClass:
    def __init__(self):
        self.value = 42
    pass  # Another placeholder

print("Creating instances:")
future_obj = FutureClass()
another_obj = AnotherClass()
print(f"FutureClass object: {future_obj}")
print(f"AnotherClass object value: {another_obj.value}")

# Practical example: searching with break
print("\n8. Practical example - Searching with break:")
numbers = [10, 20, 30, 40, 50, 60, 70, 80, 90]
target = 50
print(f"Searching for {target} in {numbers}:")
for index, number in enumerate(numbers):
    print(f"  Checking index {index}: {number}")
    if number == target:
        print(f"  Found {target} at index {index}!")
        break
    print(f"  {number} is not the target, continuing...")
else:
    print(f"  {target} not found in the list")

# Practical example: skipping invalid data with continue
print("\n9. Practical example - Skipping invalid data with continue:")
data = [10, -5, 20, 0, 15, -3, 25]
print(f"Processing data: {data}")
print("Calculating square roots of positive numbers only:")
import math
for value in data:
    if value <= 0:
        print(f"  Skipping {value} (not positive)")
        continue
    sqrt_value = math.sqrt(value)
    print(f"  Square root of {value} = {sqrt_value:.2f}")

# Practical example: input validation loop
print("\n10. Practical example - Input validation loop:")
print("Simulating input validation:")
valid_options = ['y', 'yes', 'n', 'no']
# Simulate user inputs
test_inputs = ['maybe', 'yeah', 'yes', 'no']
for user_input in test_inputs:
    print(f"  User entered: '{user_input}'")
    if user_input not in valid_options:
        print(f"  Invalid input '{user_input}', please try again")
        continue
    print(f"  Valid input '{user_input}' received!")
    if user_input in ['y', 'yes']:
        print("  User said yes")
        break
    else:
        print("  User said no")
        break

# Combining break, continue, and pass
print("\n11. Combining break, continue, and pass:")
print("Processing a list with various conditions:")
items = ['apple', '', 'banana', None, 'cherry', '', 'date']
print(f"Items to process: {items}")
processed_count = 1
for item in items:
    # Skip empty strings and None values
    if not item:  # True for empty string, None, 0, False, etc.
        print(f"  Skipping empty/None item: {repr(item)}")
        continue

    # Process valid items
    print(f"  Processing: {item}")
    processed_count += 1

    # Stop after processing 3 valid items
    if processed_count >= 4:
        print(f"  Processed {processed_count} items, stopping")
        break

    # Placeholder for future processing logic
    # TODO: add more sophisticated processing here
    pass

print(f"Total items processed: {processed_count}")

print("\nEnd of break, continue, and pass demonstration.")
