# 12. Dictionary
# This file demonstrates dictionaries in Python.

print("Dictionaries in Python")
print("=" * 30)

# Creating dictionaries
print("\n1. Creating Dictionaries:")
empty_dict = {}
person = {"name": "Shivank", "age": 19, "city": "Ahmedabad"}
from_tuples = dict([("name", "Arjun"), ("age", 21), ("city", "Surat")])
from_keys = dict.fromkeys(["a", "b", "c"], 0)

print(f"empty_dict: {empty_dict}")
print(f"person: {person}")
print(f"from_tuples: {from_tuples}")
print(f"from_keys: {from_keys}")

# Accessing values
print("\n2. Accessing Values:")
student = {"name": "Shivank", "grade": "B+", "subjects": ["Python", "DBMS"]}
print(f"student: {student}")

print(f"student['name']: {student['name']}")
print(f"student['grade']: {student['grade']}")
print(f"student['subjects']: {student['subjects']}")

# Using .get() method (safer access)
print(f"student.get('name'): {student.get('name')}")
print(f"student.get('age', 'Not specified'): {student.get('age', 'Not specified')}")
print(f"student.get('nonexistent', 'Default'): {student.get('nonexistent', 'Default')}")

# Modifying dictionaries
print("\n3. Modifying Dictionaries:")
# Adding/updating key-value pairs
student["age"] = 19
student["gender"] = "Male"
print(f"After adding/updating: {student}")

# Removing key-value pairs
removed_grade = student.pop("grade")  # Returns removed value
print(f"After popping 'grade': {student}")
print(f"Removed grade: {removed_grade}")

removed_item = student.popitem()  # Removes and returns last inserted item (Python 3.7+)
print(f"After popping item: {student}")
print(f"Removed item: {removed_item}")

# Using del
del student["age"]
print(f"After deleting 'age': {student}")

# Clearing dictionary
clear_dict = {"a": 1, "b": 2, "c": 3}
print(f"\nBefore clear: {clear_dict}")
clear_dict.clear()
print(f"After clear(): {clear_dict}")

# Dictionary methods
print("\n4. Dictionary Methods:")
employee = {"name": "Karan", "position": "Analyst", "salary": 58000, "department": "Data"}

print(f"employee.keys(): {list(employee.keys())}")
print(f"employee.values(): {list(employee.values())}")
print(f"employee.items(): {list(employee.items())}")

print(f"'name' in employee: {'name' in employee}")
print(f"'address' in employee: {'address' in employee}")

# Copying dictionaries
print("\n5. Copying Dictionaries:")
original = {"name": "Meera", "age": 24}
shallow_copy = original.copy()  # Shallow copy
another_copy = dict(original)   # Using dict() constructor

print(f"original: {original}")
print(f"shallow_copy: {shallow_copy}")
print(f"another_copy: {another_copy}")

# Modifying copy to show independence
shallow_copy["age"] = 25
print(f"\nAfter modifying copy:")
print(f"original: {original}")
print(f"shallow_copy: {shallow_copy}")

# Nested dictionaries
print("\n6. Nested Dictionaries:")
company = {
    "employee1": {"name": "Neha", "position": "Manager", "salary": 72000},
    "employee2": {"name": "Pooja", "position": "Developer", "salary": 63000},
    "employee3": {"name": "Aman", "position": "Designer", "salary": 57000}
}

print(f"company: {company}")
print(f"company['employee1']: {company['employee1']}")
print(f"company['employee1']['name']: {company['employee1']['name']}")
print(f"company['employee2']['salary']: {company['employee2']['salary']}")

# Updating nested dictionary
company["employee1"]["salary"] = 78000
print(f"After updating Frank's salary: {company['employee1']}")

# Dictionary comprehensions
print("\n7. Dictionary Comprehensions:")
# Create a dictionary of squares
squares = {x: x**2 for x in range(1, 6)}
print(f"Squares dictionary: {squares}")

# Create a dictionary from two lists
keys = ['name', 'age', 'city']
values = ['Alice', 25, 'New York']
combined = {keys[i]: values[i] for i in range(len(keys))}
print(f"Combined from lists: {combined}")

# Filter in comprehension
numbers = range(1, 11)
even_squares = {x: x**2 for x in numbers if x % 2 == 0}
print(f"Even squares: {even_squares}")

# Practical examples
print("\n8. Practical Examples:")

# Word frequency counter
text = "python coding python data coding python"
words = text.split()
word_freq = {}
for word in words:
    word_freq[word] = word_freq.get(word, 0) + 1
print(f"Text: '{text}'")
print(f"Word frequencies: {word_freq}")

# Configuration settings
config = {
    "debug": True,
    "host": "localhost",
    "port": 8080,
    "timeout": 30
}
print(f"\nConfiguration: {config}")
print(f"Debug mode: {config['debug']}")
print(f"Server: {config['host']}:{config['port']}")

# Inventory management
inventory = {
    "notebooks": {"price": 40, "quantity": 100},
    "pens": {"price": 15, "quantity": 150},
    "bags": {"price": 350, "quantity": 80}
}
print(f"\nInventory: {inventory}")
total_value = sum(item["price"] * item["quantity"] for item in inventory.values())
print(f"Total inventory value: ${total_value:.2f}")

print("\nEnd of Dictionaries demonstration.")
