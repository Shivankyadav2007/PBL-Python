# 14. if and if-else
# This file demonstrates if and if-else statements in Python.

print("If and If-Else Statements in Python")
print("=" * 40)

# Simple if statement
print("\n1. Simple if statement:")
age = 22
if age >= 18:
    print("You are an adult.")

# if-else statement
print("\n2. if-else statement:")
age = 17
if age >= 18:
    print("You can vote.")
else:
    print("You cannot vote yet.")

# Multiple conditions with if-elif-else (will be covered in next topic, but mentioning)
print("\n3. if-elif-else (brief preview):")
score = 92
if score >= 90:
    print("Grade: A")
elif score >= 80:
    print("Grade: B")
else:
    print("Grade: C or below")

# Nested if statements
print("\n4. Nested if statements:")
x = 12
y = 8
if x > 0:
    print("x is positive")
    if y > 0:
        print("y is also positive")
    else:
        print("y is not positive")
else:
    print("x is not positive")

# Using logical operators in conditions
print("\n5. Using logical operators:")
age = 20
has_license = True
if age >= 18 and has_license:
    print("You can drive.")
else:
    print("You cannot drive.")

# Example: grading system
print("\n6. Example - Grading System:")
score = 86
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

# Example: temperature check
print("\n7. Example - Temperature Check:")
temperature = 25
if temperature > 30:
    print("It's hot outside.")
elif temperature > 20:
    print("It's warm outside.")
elif temperature > 10:
    print("It's cool outside.")
else:
    print("It's cold outside.")

print("\nEnd of if and if-else demonstration.")
