# 8. Strings & String Operations
# This file demonstrates strings and string operations in Python.

print("Strings & String Operations in Python")
print("=" * 50)

# Creating strings
print("\n1. Creating Strings:")
string1 = 'Good Morning, Shivank!'
string2 = "Good Morning, Shivank!"
string3 = '''Hello,
World!'''
string4 = """Hello,
World!"""

print(f"string1: {string1}")
print(f"string2: {string2}")
print(f"string3:\n{string3}")
print(f"string4:\n{string4}")

# String indexing and slicing
print("\n2. String Indexing and Slicing:")
text = "Data Structures"
print(f"text = '{text}'")
print(f"Length: {len(text)}")

print(f"\nIndexing:")
print(f"text[0] = '{text[0]}' (first character)")
print(f"text[6] = '{text[6]}' (character at index 6)")
print(f"text[-1] = '{text[-1]}' (last character)")
print(f"text[-5] = '{text[-5]}' (5th from last)")

print(f"\nSlicing:")
print(f"text[0:6] = '{text[0:6]}' (from index 0 to 5)")
print(f"text[7:] = '{text[7:]}' (from index 7 to end)")
print(f"text[:6] = '{text[:6]}' (from start to index 5)")
print(f"text[::1] = '{text[::1]}' (whole string, step 1)")
print(f"text[::2] = '{text[::2]}' (every 2nd character)")
print(f"text[::-1] = '{text[::-1]}' (reversed string)")

# String methods
print("\n3. Common String Methods:")
text = "  welcome shivank  "
print(f"Original: '{text}'")
print(f"After strip(): '{text.strip()}'")
print(f"After lstrip(): '{text.lstrip()}'")
print(f"After rstrip(): '{text.rstrip()}'")

text2 = "good morning"
print(f"\ntext2 = '{text2}'")
print(f"text2.upper() = '{text2.upper()}'")
print(f"text2.lower() = '{text2.lower()}'")
print(f"text2.title() = '{text2.title()}'")
print(f"text2.capitalize() = '{text2.capitalize()}'")

text3 = "Good Morning"
print(f"\ntext3 = '{text3}'")
print(f"text3.startswith('Hello'): {text3.startswith('Hello')}")
print(f"text3.endswith('World'): {text3.endswith('World')}")
print(f"text3.find('World'): {text3.find('World')}")  # Returns index
print(f"text3.find('xyz'): {text3.find('xyz')}")     # Returns -1 if not found
print(f"'World' in text3: {'World' in text3}")       # Boolean check

text4 = "mango,grapes,kiwi,papaya"
print(f"\ntext4 = '{text4}'")
print(f"text4.split(','): {text4.split(',')}")
print(f"text4.split(',', 2): {text4.split(',', 2)}")  # Limit splits

# String formatting
print("\n4. String Formatting:")
name = "Shivank"
age = 19
pi = 3.14159

# Old-style formatting
print(f"Old-style: 'Hello {{name}}, you are {{age}} years old.' -> 'Hello {name}, you are {age} years old.'")

# .format() method
template = 'Hello {}, you are {} years old.'
formatted = template.format(name, age)
print(f".format(): '{template}' .format(name, age) -> '{formatted}'")

# Named .format()
template_named = 'Hello {name}, you are {age} years old.'
formatted_named = template_named.format(name=name, age=age)
print(f"Named .format(): '{template_named}' .format(name=name, age=age) -> '{formatted_named}'")

# f-strings (modern way)
print(f"f-string: f'Hello {{name}}, you are {{age}} years old.' -> f'Hello {name}, you are {age} years old.'")
print(f"f-string with formatting: f'Pi rounded to 2 decimals: {{pi:.2f}}' -> f'Pi rounded to 2 decimals: {pi:.2f}'")

# String concatenation and repetition
print("\n5. String Concatenation and Repetition:")
str1 = "Hi"
str2 = "Shivank"
print(f"str1 + ' ' + str2 = '{str1 + ' ' + str2}'")
print(f"str1 * 3 = '{str1 * 3}'")

# Escape sequences
print("\n6. Escape Sequences:")
print(r"Raw string: r'C:\Users\Name' -> " + r"C:\Users\Name")
print(f"Newline: 'Line 1\nLine 2' -> 'Line 1\nLine 2'")
print(f"Tab: 'Col1\tCol2' -> 'Col1\tCol2'")
print(f"Quote inside: 'He said \"Hello\"' -> 'He said \"Hello\"'")
print(f"Single quote inside: \"It's a beautiful day\" -> \"It's a beautiful day\"")

# Practical example: formatting user information
print("\n7. Practical Example - User Information:")
username = "shivank_yadav"
email = "shivank@example.com"
age = 19
is_active = True

print("User Information:")
print(f"Username: {username}")
print(f"Email: {email}")
print(f"Age: {age}")
print(f"Active: {is_active}")
print(f"Welcome message: Welcome back, {username.title()}!")
print(f"Login URL: https://example.com/user/{username}")
print(f"Contact: {username} <{email}>")

print("\nEnd of Strings & String Operations demonstration.")
