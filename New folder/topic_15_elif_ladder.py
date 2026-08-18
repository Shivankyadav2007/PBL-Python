# 15. elif
# This file demonstrates elif (else if) statements in Python.

print("Elif Statements in Python")
print("=" * 30)

# Basic elif example
print("\n1. Basic elif example:")
score = 73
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

# Multiple elif conditions
print("\n2. Multiple elif conditions:")
temperature = 29
if temperature > 35:
    description = "Extremely hot"
elif temperature > 30:
    description = "Hot"
elif temperature > 25:
    description = "Warm"
elif temperature > 20:
    description = "Pleasant"
elif temperature > 10:
    description = "Cool"
elif temperature > 0:
    description = "Cold"
else:
    description = "Freezing"
print(f"Temperature: {temperature}°C, Description: {description}")

# elif with logical operators
print("\n3. elif with logical operators:")
age = 19
has_id = True
if age >= 21 and has_id:
    print("Can enter bar and drink alcohol")
elif age >= 18 and has_id:
    print("Can enter bar but cannot drink alcohol")
elif age < 18:
    print("Too young to enter bar")
else:
    print("Need ID to enter")

# elif in functions
print("\n4. elif in functions:")
def get_letter_grade(score):
    if score >= 97:
        return "A+"
    elif score >= 93:
        return "A"
    elif score >= 90:
        return "A-"
    elif score >= 87:
        return "B+"
    elif score >= 83:
        return "B"
    elif score >= 80:
        return "B-"
    elif score >= 77:
        return "C+"
    elif score >= 73:
        return "C"
    elif score >= 70:
        return "C-"
    elif score >= 67:
        return "D+"
    elif score >= 63:
        return "D"
    elif score >= 60:
        return "D-"
    else:
        return "F"

test_scores = [95, 88, 72, 65, 59]
for score in test_scores:
    grade = get_letter_grade(score)
    print(f"Score: {score} -> Grade: {grade}")

# elif vs multiple if statements
print("\n5. elif vs multiple if statements:")
score = 73

# Using elif (only one block executes)
if score >= 90:
    result1 = "A"
elif score >= 80:
    result1 = "B"
elif score >= 70:
    result1 = "C"
else:
    result1 = "F"

# Using multiple if statements (multiple blocks could execute)
if score >= 90:
    result2 = "A"
if score >= 80:
    result2 = "B"
if score >= 70:
    result2 = "C"
else:
    result2 = "F"

print(f"With elif: Score {score} -> Grade {result1}")
print(f"With multiple if: Score {score} -> Grade {result2}")

# Practical example: traffic light
print("\n6. Practical example - Traffic Light:")
light = "yellow"
if light == "red":
    action = "Stop"
elif light == "yellow":
    action = "Slow down"
elif light == "green":
    action = "Go"
else:
    action = "Invalid light color"
print(f"Light is {light}: {action}")

print("\nEnd of elif demonstration.")
