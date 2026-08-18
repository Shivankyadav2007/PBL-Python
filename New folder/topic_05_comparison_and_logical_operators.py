# 5. Comparison & Logical Operators
# This file demonstrates comparison and logical operators in Python.

print("Comparison & Logical Operators in Python")
print("=" * 50)

# Comparison Operators
print("\n1. Comparison Operators:")
a = 15
b = 25
c = 15
d = "python"
e = "python"
f = "coding"

print(f"a = {a}, b = {b}, c = {c}")
print(f"d = '{d}', e = '{e}', f = '{f}'")

print(f"\nNumeric comparisons:")
print(f"a == b: {a == b}")   # Equal to
print(f"a == c: {a == c}")   # Equal to
print(f"a != b: {a != b}")   # Not equal to
print(f"a < b: {a < b}")     # Less than
print(f"a > b: {a > b}")     # Greater than
print(f"a <= b: {a <= b}")   # Less than or equal to
print(f"b <= a: {b <= a}")   # Less than or equal to
print(f"a >= b: {a >= b}")   # Greater than or equal to
print(f"b >= a: {b >= a}")   # Greater than or equal to

print(f"\nString comparisons:")
print(f"d == e: {d == e}")   # Equal to
print(f"d == f: {d == f}")   # Equal to
print(f"d != f: {d != f}")   # Not equal to
print(f"d < f: {d < f}")     # Lexicographical comparison
print(f"f < d: {f < d}")     # Lexicographical comparison

# Logical Operators
print("\n2. Logical Operators:")
x = True
y = False
print(f"x = {x}, y = {y}")

print(f"\nLogical operations:")
print(f"x and y: {x and y}")  # AND - True only if both are True
print(f"x or y: {x or y}")    # OR - True if at least one is True
print(f"not x: {not x}")      # NOT - Inverts the boolean value
print(f"not y: {not y}")

# Combining comparison and logical operators
print("\n3. Combining Comparison & Logical Operators:")
age = 21
income = 65000
has_degree = True

print(f"age = {age}, income = {income}, has_degree = {has_degree}")

# Examples of combined conditions
is_adult = age >= 18
print(f"is_adult (age >= 18): {is_adult}")

high_earner = income > 40000
print(f"high_earner (income > 40000): {high_earner}")

qualifies_for_loan = is_adult and high_earner and has_degree
print(f"qualifies_for_loan (adult AND high earner AND has degree): {qualifies_for_loan}")

eligible_for_discount = age < 18 or age > 65
print(f"eligible_for_discount (age < 18 OR age > 65): {eligible_for_discount}")

not_a_student = not has_degree  # Simple negation example
print(f"not_a_student (not has_degree): {not_a_student}")

# Complex condition example
can_vote = age >= 18 and not (has_degree == False and income < 10000)
print(f"can_vote (complex example): {can_vote}")

# Operator Precedence
print("\n4. Operator Precedence:")
print("Precedence (highest to lowest):")
print("1. Parentheses ()")
print("2. Not (not)")
print("3. Comparison operators (==, !=, <, >, <=, >=)")
print("4. Logical AND (and)")
print("5. Logical OR (or)")

# Demonstrating precedence
p = True
q = False
r = True

result1 = p or q and r  # and has higher precedence than or
print(f"\np or q and r: {result1} (same as: p or (q and r))")

result2 = (p or q) and r  # parentheses change precedence
print(f"(p or q) and r: {result2}")

# More complex example
score = 88
attendance = 92
fee_paid = True

# Without parentheses - and evaluated before or
result3 = score > 80 or attendance > 95 and fee_paid
print(f"\nscore > 80 or attendance > 95 and fee_paid: {result3}")
print("Evaluation: (score > 80) or ((attendance > 95) and fee_paid)")

# With parentheses to force or first
result4 = (score > 80 or attendance > 95) and fee_paid
print(f"(score > 80 or attendance > 95) and fee_paid: {result4}")

print("\nEnd of Comparison & Logical Operators demonstration.")
