# 10. Tuple
# This file demonstrates tuples in Python.

print("Tuples in Python")
print("=" * 30)

# Creating tuples
print("\n1. Creating Tuples:")
empty_tuple = ()
single_item = (64,)  # Note the comma for a single item
multiple_items = (2, 4, 6, 'mango', 'grapes')
nested_tuple = ((2, 4), (6, 8), (10, 12))
from_list = tuple([1, 2, 3, 4])
from_string = tuple('hello')

print(f"empty_tuple: {empty_tuple}")
print(f"single_item: {single_item} (type: {type(single_item)})")
print(f"multiple_items: {multiple_items}")
print(f"nested_tuple: {nested_tuple}")
print(f"from_list: {from_list}")
print(f"from_string: {from_string}")

# Tuple indexing and slicing
print("\n2. Tuple Indexing and Slicing:")
fruits = ('mango', 'grapes', 'kiwi', 'papaya', 'orange')
print(f"fruits = {fruits}")

print(f"fruits[0] = '{fruits[0]}' (first item)")
print(f"fruits[2] = '{fruits[2]}' (third item)")
print(f"fruits[-1] = '{fruits[-1]}' (last item)")
print(f"fruits[-3] = '{fruits[-3]}' (third from last)")

print(f"fruits[1:4] = {fruits[1:4]} (indexes 1,2,3)")
print(f"fruits[:3] = {fruits[:3]} (first three items)")
print(f"fruits[2:] = {fruits[2:]} (from index 2 to end)")
print(f"fruits[::2] = {fruits[::2]} (every second item)")
print(f"fruits[::-1] = {fruits[::-1]} (reversed tuple)")

# Tuple methods
print("\n3. Tuple Methods:")
numbers = (2, 4, 6, 4, 8, 4, 10)
print(f"numbers = {numbers}")

print(f"len(numbers): {len(numbers)}")
print(f"numbers.count(2): {numbers.count(2)} (how many times 2 appears)")
print(f"numbers.index(4): {numbers.index(4)} (first occurrence of 4)")
print(f"numbers.index(2, 3): {numbers.index(2, 3)} (first occurrence of 2 after index 3)")

# Tuples are immutable
print("\n4. Tuple Immutability:")
try:
    fruits[0] = 'avocado'
except TypeError as e:
    print(f"Error when trying to modify tuple: {e}")

# However, if a tuple contains mutable objects, those objects can be modified
mutable_in_tuple = ([1, 2], [3, 4])
print(f"\nTuple with lists: {mutable_in_tuple}")
mutable_in_tuple[0].append(3)
print(f"After modifying first list: {mutable_in_tuple}")

# Practical uses of tuples
print("\n5. Practical Uses of Tuples:")

# Returning multiple values from a function
def get_coordinates():
    return (23.0225, 72.5714)  # Latitude, Longitude for NYC

coords = get_coordinates()
lat, lon = coords  # Tuple unpacking
print(f"Coordinates: {coords}")
print(f"Latitude: {lat}, Longitude: {lon}")

# Swapping variables without a temporary variable
a, b = 8, 16
print(f"\nBefore swap: a = {a}, b = {b}")
a, b = b, a
print(f"After swap: a = {a}, b = {b}")

# Using tuples as dictionary keys (since they are immutable)
locations = {
    (40.7128, -74.0060): "Ahmedabad",
    (34.0522, -118.2437): "Surat",
    (41.8781, -87.6298): "Vadodara"
}
print(f"\nLocations dictionary: {locations}")
print(f"Location at (40.7128, -74.0060): {locations[(40.7128, -74.0060)]}")

# Named tuples (from collections)
from collections import namedtuple
Point = namedtuple('Point', ['x', 'y'])
p = Point(15, 25)
print(f"\nNamed tuple Point: {p}")
print(f"Access by name: p.x = {p.x}, p.y = {p.y}")
print(f"Access by index: p[0] = {p[0]}, p[1] = {p[1]}")

print("\nEnd of Tuples demonstration.")
