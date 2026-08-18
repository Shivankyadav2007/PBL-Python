# 16. while Loop
# This file demonstrates while loops in Python.

print("While Loops in Python")
print("=" * 25)

# Basic while loop
print("\n1. Basic while loop:")
count = 2
while count <= 6:
    print(f"Count: {count}")
    count += 1  # Important: increment to avoid infinite loop
print("Loop finished!")

# While loop with condition that becomes false
print("\n2. While loop with becoming false condition:")
temperature = 90
while temperature > 75:
    print(f"Current temperature: {temperature}°C - Cooling down...")
    temperature -= 3
print(f"Temperature is now {temperature}°C - Cool enough!")

# While loop with user input simulation
print("\n3. While loop simulating user input:")
attempts = 0
max_attempts = 4
correct_password = "python456"

# Simulating user attempts
passwords_tried = ["wrong", "tryagain", "python456"]
while attempts < max_attempts:
    password = passwords_tried[attempts]  # In real code, this would be input()
    attempts += 1
    if password == correct_password:
        print(f"Access granted on attempt {attempts}!")
        break
    else:
        print(f"Attempt {attempts} failed. Try again.")
else:
    print("Maximum attempts exceeded. Access denied.")

# While loop with else clause
print("\n4. While loop with else clause:")
count = 0
while count < 3:
    print(f"Inside loop: count = {count}")
    count += 1
else:
    print("Loop completed normally (no break)")

# While loop with break (else won't execute)
print("\n5. While loop with break (else skipped):")
count = 0
while count < 5:
    print(f"Inside loop: count = {count}")
    if count == 2:
        print("Breaking at count = 2")
        break
    count += 1
else:
    print("This won't print because loop was broken")

# Infinite while loop with break (use with caution!)
print("\n6. Controlled infinite loop:")
import random
rolls = 0
while True:  # This would run forever without the break
    rolls += 1
    dice_roll = random.randint(1, 6)
    print(f"Roll {rolls}: {dice_roll}")
    if dice_roll == 6:
        print("Rolled a 6! Stopping.")
        break
    if rolls >= 10:  # Safety break
        print("Reached maximum rolls.")
        break

# Practical example: sum of numbers
print("\n7. Practical example - Sum of numbers:")
n = 100
total = 0
i = 1
while i <= n:
    total += i
    i += 1
print(f"Sum of numbers from 1 to {n}: {total}")

# Practical example: factorial
print("\n8. Practical example - Factorial:")
number = 5
factorial = 1
current = number
while current > 0:
    factorial *= current
    current -= 1
print(f"Factorial of {number}: {factorial}")

print("\nEnd of while loop demonstration.")
