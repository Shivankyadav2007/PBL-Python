# Topic 2: Installation & Working with Python
# This file demonstrates how to check Python installation and work with basics.

import sys
import platform

print("Python Installation & Working Guide")
print("=" * 40)

# Check Python version
print(f"Python Version: {sys.version}")
print(f"Python Executive: {sys.executable}")
print(f"Platform: {platform.platform()}")

# Show sys.path (where Python looks for modules)
print("\nPython Module Search Path (first 3 entries):")
for p in sys.path[:3]:
    print(f"  {p}")

# Simple demonstration of working with Python
print("\nWorking with Python Basics:")

# String operations
text = "Data Science Basics"
print(f"Original text: {text}")
print(f"Uppercase: {text.upper()}")
print(f"Length: {len(text)}")
print(f"Contains 'Pro': {'Pro' in text}")

# List operations
numbers = [2, 4, 6, 8, 10]
print(f"\nNumbers list: {numbers}")
print(f"Sum: {sum(numbers)}")
print(f"Average: {sum(numbers)/len(numbers)}")

# Dictionary example
person = {"name": "Shivank", "age": 19, "language": "Python"}
print(f"\nPerson info: {person}")
print(f"Name: {person['name']}")

# Working with files (example - reading current file)
try:
    with open(__file__, 'r') as f:
        lines = f.readlines()
        print(f"\nThis file has {len(lines)} lines.")
except Exception as e:
    print(f"Could not read file: {e}")

print("\nInstallation Tips:")
print("- Download Python from python.org")
print("- Use pip to install packages: pip install package_name")
print("- Use virtual environments for project isolation")
print("- IDEs like VS Code, PyCharm enhance Python development")
