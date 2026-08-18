# 11. Set
# This file demonstrates sets in Python.

print("Sets in Python")
print("=" * 25)

# Creating sets
print("\n1. Creating Sets:")
empty_set = set()  # Note: {} creates an empty dict, not set
numbers = {2, 4, 6, 8, 10}
mixed = {2, 'Shivank', 2.71, False}
from_list = set([1, 2, 2, 3, 3, 3, 4, 4])  # Duplicates removed

print(f"empty_set: {empty_set} (type: {type(empty_set)})")
print(f"numbers: {numbers}")
print(f"mixed: {mixed}")
print(f"from_list: {from_list} (duplicates removed)")

# Set operations
print("\n2. Set Operations:")
set_a = {2, 4, 6, 8, 10}
set_b = {8, 10, 12, 14, 16}
print(f"set_a = {set_a}")
print(f"set_b = {set_b}")

print(f"\nUnion (| or .union()):")
print(f"set_a | set_b = {set_a | set_b}")
print(f"set_a.union(set_b) = {set_a.union(set_b)}")

print(f"\nIntersection (& or .intersection()):")
print(f"set_a & set_b = {set_a & set_b}")
print(f"set_a.intersection(set_b) = {set_a.intersection(set_b)}")

print(f"\nDifference (- or .difference()):")
print(f"set_a - set_b = {set_a - set_b}")  # Items in a but not in b
print(f"set_b - set_a = {set_b - set_a}")  # Items in b but not in a
print(f"set_a.difference(set_b) = {set_a.difference(set_b)}")

print(f"\nSymmetric difference (^ or .symmetric_difference()):")
print(f"set_a ^ set_b = {set_a ^ set_b}")  # Items in either set but not both
print(f"set_a.symmetric_difference(set_b) = {set_a.symmetric_difference(set_b)}")

# Modifying sets
print("\n3. Modifying Sets:")
fruits = {'mango', 'grapes', 'kiwi'}
print(f"Original fruits: {fruits}")

# Add element
fruits.add('papaya')
print(f"After add('orange'): {fruits}")

# Add multiple elements
fruits.update(['orange', 'melon'])
print(f"After update(['mango', 'grape']): {fruits}")

# Remove element
fruits.remove('grapes')  # Raises KeyError if not found
print(f"After remove('banana'): {fruits}")

# Discard element (no error if not found)
fruits.discard('watermelon')  # Doesn't raise error
print(f"After discard('watermelon'): {fruits}")

# Pop random element
popped = fruits.pop()
print(f"After pop(): removed '{popped}', set is now: {fruits}")

# Clear set
fruits.clear()
print(f"After clear(): {fruits}")

# Set relationships
print("\n4. Set Relationships:")
set_x = {1, 2, 3}
set_y = {1, 2, 3, 4, 5}
set_z = {1, 2, 3}

print(f"set_x = {set_x}")
print(f"set_y = {set_y}")
print(f"set_z = {set_z}")

print(f"\nSubset (<= or .issubset()):")
print(f"set_x <= set_y: {set_x <= set_y}")
print(f"set_x.issubset(set_y): {set_x.issubset(set_y)}")
print(f"set_y <= set_x: {set_y <= set_x}")

print(f"\nSuperset (>= or .issuperset()):")
print(f"set_y >= set_x: {set_y >= set_x}")
print(f"set_y.issuperset(set_x): {set_y.issuperset(set_x)}")
print(f"set_x >= set_y: {set_x >= set_y}")

print(f"\nDisjoint (.isdisjoint()):")
set_a = {1, 2, 3}
set_b = {4, 5, 6}
set_c = {3, 4, 5}
print(f"set_a = {set_a}, set_b = {set_b}, set_c = {set_c}")
print(f"set_a.isdisjoint(set_b): {set_a.isdisjoint(set_b)}")  # True - no overlap
print(f"set_a.isdisjoint(set_c): {set_a.isdisjoint(set_c)}")  # False - shares 3

# Practical examples
print("\n5. Practical Examples:")

# Removing duplicates from a list
duplicates = [2, 4, 4, 6, 8, 8, 10, 10, 10]
unique = list(set(duplicates))
print(f"Original list with duplicates: {duplicates}")
print(f"List with duplicates removed: {unique}")

# Finding common items
list1 = ['mango', 'grapes', 'orange', 'melon']
list2 = ['grapes', 'melon', 'kiwi', 'papaya']
common = set(list1) & set(list2)
print(f"\nList1: {list1}")
print(f"List2: {list2}")
print(f"Common fruits: {list(common)}")

# Checking membership
permissions = {'read', 'write', 'execute', 'delete'}
user_permission = 'execute'
if user_permission in permissions:
    print(f"\nUser has permission: {user_permission}")
else:
    print(f"\nUser does not have permission: {user_permission}")

# Mathematical set operations
primes = {2, 3, 5, 7, 11, 13}
odds = {1, 3, 5, 7, 9, 11, 13, 15}
print(f"\nPrimes: {primes}")
print(f"Odds: {odds}")
print(f"Prime odds (intersection): {primes & odds}")
print(f"Prime or odd (union): {primes | odds}")
print(f"Odd but not prime: {odds - primes}")
print(f"Prime but not odd: {primes - odds}")

print("\nEnd of Sets demonstration.")
