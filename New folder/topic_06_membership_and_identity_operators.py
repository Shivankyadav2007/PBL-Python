# 6. Membership & Identity Operators
# This file demonstrates membership and identity operators in Python.

print("Membership & Identity Operators in Python")
print("=" * 50)

# Membership Operators: in, not in
print("\n1. Membership Operators (in, not in):")

# With lists
fruits = ['mango', 'grapes', 'kiwi', 'papaya']
print(f"fruits = {fruits}")

print(f"'apple' in fruits: {'apple' in fruits}")       # True
print(f"'orange' in fruits: {'orange' in fruits}")     # False
print(f"'orange' not in fruits: {'orange' not in fruits}")  # True
print(f"'banana' not in fruits: {'banana' not in fruits}")  # False

# With strings
text = "Data science"
print(f"\ntext = '{text}'")
print(f"'Python' in text: {'Python' in text}")         # True
print(f"'java' in text: {'java' in text}")            # False
print(f"'java' not in text: {'java' not in text}")    # True
print(f"'pro' in text: {'pro' in text}")              # True (substring)

# With tuples
colors = ('black', 'white', 'orange')
print(f"\ncolors = {colors}")
print(f"'green' in colors: {'green' in colors}")      # True
print(f"'yellow' in colors: {'yellow' in colors}")    # False

# With dictionaries (checks keys by default)
person = {'name': 'Shivank', 'age': 19, 'city': 'Ahmedabad'}
print(f"\nperson = {person}")
print(f"'name' in person: {'name' in person}")        # True (key)
print(f"'Shivank' in person: {'Shivank' in person}")      # False (checks keys, not values)
print(f"'age' not in person: {'age' not in person}")  # False
print(f"'country' not in person: {'country' not in person}")  # True

# To check values in dict, use .values()
print(f"'Shivank' in person.values(): {'Shivank' in person.values()}")  # True
print(f"'Tokyo' in person.values(): {'Tokyo' in person.values()}")  # False

# Identity Operators: is, is not
print("\n2. Identity Operators (is, is not):")

# Small integers are cached
a = 5
b = 5
print(f"a = {a}, b = {b}")
print(f"a is b: {a is b}")          # True (same object due to interning)
print(f"a is not b: {a is not b}")  # False

# Larger integers may not be cached (implementation dependent)
x = 500
y = 500
print(f"\nx = {x}, y = {y}")
print(f"x is y: {x is y}")          # May be False, depends on Python implementation
print(f"x == y: {x == y}")          # True (value equality)
print(f"x is not y: {x is not y}")  # May be True

# Strings: interning for short strings
s1 = "hello"
s2 = "hello"
print(f"\ns1 = '{s1}', s2 = '{s2}'")
print(f"s1 is s2: {s1 is s2}")      # Often True due to string interning
print(f"s1 == s2: {s1 == s2}")      # True

s3 = "Hello World!"
s4 = "Hello World!"
print(f"\ns3 = '{s3}', s4 = '{s4}'")
print(f"s3 is s4: {s3 is s4}")      # May be False (longer strings less likely interned)
print(f"s3 == s4: {s3 == s4}")      # True

# Lists: each creation creates a new object
list1 = [1, 2, 3]
list2 = [1, 2, 3]
print(f"\nlist1 = {list1}, list2 = {list2}")
print(f"list1 is list2: {list1 is list2}")  # False (different objects)
print(f"list1 == list2: {list1 == list2}")  # True (same content)
print(f"list1 is not list2: {list1 is not list2}")  # True

# Assignment creates reference, not copy
list3 = list1
print(f"\nlist3 = list1 (assignment)")
print(f"list3 is list1: {list3 is list1}")    # True (same object)
print(f"list3 == list1: {list3 == list1}")    # True

# None is a singleton
var1 = None
var2 = None
print(f"\nvar1 = {var1}, var2 = {var2}")
print(f"var1 is var2: {var1 is var2}")        # True (None is singleton)
print(f"var1 is not var2: {var1 is not var2}") # False

# Boolean values are singletons
b1 = True
b2 = True
print(f"\nb1 = {b1}, b2 = {b2}")
print(f"b1 is b2: {b1 is b2}")                # True
print(f"b1 == b2: {b1 == b2}")                # True

# Practical examples
print("\n3. Practical Examples:")

# Check if item exists in inventory
inventory = ['laptop', 'mouse', 'keyboard', 'charger']
item = 'keyboard'
if item in inventory:
    print(f"You have {item} in your inventory.")
else:
    print(f"You need to find {item}.")

# Check if user is not in banned list
banned_users = ['user1', 'user2', 'bot3']
username = 'shivank'
if username not in banned_users:
    print(f"Welcome, {username}!")
else:
    print(f"Access denied for {username}.")

# Check if a variable is None before using it
def process_data(data):
    if data is None:
        print("No data to process.")
        return
    print(f"Processing data: {data}")

process_data(None)
process_data([4, 5, 6])

# Check if two variables refer to the same object (useful for caching)
cache = {}
def get_cached_value(key):
    if key in cache and cache[key] is not None:
        return cache[key]
    # compute and store
    result = key * 2
    cache[key] = result
    return result

print(f"\nCached value for 5: {get_cached_value(7)}")
print(f"Cached value for 5 (again): {get_cached_value(7)}")
print(f"Cache contents: {cache}")

print("\nEnd of Membership & Identity Operators demonstration.")
