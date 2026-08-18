# 13. Boolean Expressions
# This file demonstrates boolean expressions in Python.

print("Boolean Expressions in Python")
print("=" * 35)

# Boolean values and literals
print("\n1. Boolean Values:")
print(f"True: {True} (type: {type(True)})")
print(f"False: {False} (type: {type(False)})")

# Boolean from conditions
print("\n2. Boolean from Conditions:")
x = 14
y = 7
print(f"x = {x}, y = {y}")
print(f"x > y: {x > y}")
print(f"x < y: {x < y}")
print(f"x == y: {x == y}")
print(f"x != y: {x != y}")
print(f"x >= y: {x >= y}")
print(f"x <= y: {x <= y}")

# Boolean from objects
print("\n3. Boolean from Objects:")
print(f"bool({2}): {bool(0)} (False for zero)")
print(f"bool({3}): {bool(1)} (True for non-zero)")
print(f"bool({-3}): {bool(-1)} (True for non-zero)")
print(f"bool({[]}): {bool([])} (False for empty list)")
print(f"bool({[1]}): {bool([1])} (True for non-empty list)")
print(f"bool({''}): {bool('')} (False for empty string)")
print(f"bool({'Shivank'}): {bool('hello')} (True for non-empty string)")
print(f"bool({{}}): {bool({})} (False for empty dict)")
print(f"bool({{'a': 1}}): {bool({'a': 1})} (True for non-empty dict)")
print(f"bool({set()}): {bool(set())} (False for empty set)")
print(f"bool({{1}}): {bool({1})} (True for non-empty set)")
print(f"bool({None}): {bool(None)} (False for None)")

# Boolean operators
print("\n4. Boolean Operators:")
a = True
b = False
print(f"a = {a}, b = {b}")

print(f"\nAND (and):")
print(f"a and b: {a and b}")
print(f"b and a: {b and a}")
print(f"a and a: {a and a}")
print(f"b and b: {b and b}")

print(f"\nOR (or):")
print(f"a or b: {a or b}")
print(f"b or a: {b or a}")
print(f"a or a: {a or a}")
print(f"b or b: {b or b}")

print(f"\nNOT (not):")
print(f"not a: {not a}")
print(f"not b: {not b}")

# Combining boolean expressions
print("\n5. Combining Boolean Expressions:")
age = 25
income = 45000
has_license = True
is_student = False

print(f"age = {age}")
print(f"income = {income}")
print(f"has_license = {has_license}")
print(f"is_student = {is_student}")

# Complex conditions
is_adult = age >= 18
print(f"is_adult (age >= 18): {is_adult}")

has_high_income = income > 40000
print(f"has_high_income (income > 40000): {has_high_income}")

eligible_for_discount = is_student or age > 65
print(f"eligible_for_discount (is_student OR age > 65): {eligible_for_discount}")

qualifies_for_loan = is_adult and has_high_income and has_license
print(f"qualifies_for_loan (adult AND high income AND license): {qualifies_for_loan}")

can_rent_car = (age >= 21 or (age >= 18 and has_license)) and income > 30000
print(f"can_rent_car (complex): {can_rent_car}")

# Truth tables for operators
print("\n6. Truth Tables:")
print("AND Operator:")
print(f"True and True  = {True and True}")
print(f"True and False = {True and False}")
print(f"False and True = {False and True}")
print(f"False and False= {False and False}")

print("\nOR Operator:")
print(f"True or True   = {True or True}")
print(f"True or False  = {True or False}")
print(f"False or True  = {False or True}")
print(f"False or False = {False or False}")

# Short-circuit evaluation
print("\n7. Short-circuit Evaluation:")
def true_func():
    print("  true_func called")
    return True

def false_func():
    print("  false_func called")
    return False

print("AND short-circuit (False and ...):")
result = false_func() and true_func()  # false_func called, true_func not called
print(f"Result: {result}")

print("\nOR short-circuit (True or ...):")
result = true_func() or false_func()  # true_func called, false_func not called
print(f"Result: {result}")

# Practical examples with boolean expressions
print("\n8. Practical Examples:")

# Password validation
password = "MySecurePass123"
has_upper = any(c.isupper() for c in password)
has_lower = any(c.islower() for c in password)
has_digit = any(c.isdigit() for c in password)
has_length = len(password) >= 8

is_strong = has_upper and has_lower and has_digit and has_length
print(f"Password: {password}")
print(f"Has uppercase: {has_upper}")
print(f"Has lowercase: {has_lower}")
print(f"Has digit: {has_digit}")
print(f"Has minimum length (8): {has_length}")
print(f"Strong password: {is_strong}")

# Access control
user_role = "editor"
resource = "article_42"
required_role = "admin"
is_owner = user_role == "owner" and resource.startswith("article_")
has_permission = user_role == required_role or is_owner
print(f"\nAccess Control:")
print(f"User role: {user_role}")
print(f"Resource: {resource}")
print(f"Is owner: {is_owner}")
print(f"Has permission: {has_permission}")

# Game logic
player_x = 14
player_y = 20
treasure_x = 15
treasure_y = 25
distance_threshold = 10

distance = ((player_x - treasure_x)**2 + (player_y - treasure_y)**2)**0.5
found_treasure = distance <= distance_threshold
print(f"\nGame Logic:")
print(f"Player position: ({player_x}, {player_y})")
print(f"Treasure position: ({treasure_x}, {treasure_y})")
print(f"Distance to treasure: {distance:.2f}")
print(f"Within threshold ({distance_threshold}): {found_treasure}")

print("\nEnd of Boolean Expressions demonstration.")
