# 7. Bitwise Operators
# This file demonstrates bitwise operators in Python.

print("Bitwise Operators in Python")
print("=" * 40)

# Bitwise operators work on integers at the binary level
print("\n1. Bitwise Operators:")

# Example numbers
a = 45  # 60 = 0011 1100 (binary)
b = 10  # 13 = 0000 1101 (binary)

print(f"a = {a} (binary: {bin(a)})")
print(f"b = {b} (binary: {bin(b)})")

print(f"\na & b = {a & b} (binary: {bin(a & b)})")  # AND
print(f"a | b = {a | b} (binary: {bin(a | b)})")  # OR
print(f"a ^ b = {a ^ b} (binary: {bin(a ^ b)})")  # XOR
print(f"~a = {~a} (binary: {bin(~a & 0xFF)})")   # NOT (showing 8-bit for clarity)
print(f"a << 2 = {a << 2} (binary: {bin(a << 2)})") # Left shift
print(f"a >> 2 = {a >> 2} (binary: {bin(a >> 2)})") # Right shift

# More examples
print("\n2. More Bitwise Examples:")
x = 9   # 0101
y = 6   # 0011

print(f"x = {x} (binary: {bin(x)})")
print(f"y = {y} (binary: {bin(y)})")
print(f"x & y = {x & y} (binary: {bin(x & y)})")  # 0001 = 1
print(f"x | y = {x | y} (binary: {bin(x | y)})")  # 0111 = 7
print(f"x ^ y = {x ^ y} (binary: {bin(x ^ y)})")  # 0110 = 6

# Practical examples
print("\n3. Practical Examples:")

# Checking if a number is even or odd using bitwise AND
num = 12
if num & 1:
    print(f"{num} is odd (because {num} & 1 = {num & 1})")
else:
    print(f"{num} is even (because {num} & 1 = {num & 1})")

# Setting, clearing, and toggling bits
flags = 0b0000  # Start with no flags set
READ_FLAG = 0b0001   # 1
WRITE_FLAG = 0b0010  # 2
EXEC_FLAG = 0b0100   # 4

# Set read flag
flags |= READ_FLAG
print(f"After setting READ_FLAG: {flags} (binary: {bin(flags)})")

# Set write flag
flags |= WRITE_FLAG
print(f"After setting WRITE_FLAG: {flags} (binary: {bin(flags)})")

# Check if read flag is set
if flags & READ_FLAG:
    print("READ flag is set")
else:
    print("READ flag is not set")

# Toggle execute flag
flags ^= EXEC_FLAG
print(f"After toggling EXEC_FLAG: {flags} (binary: {bin(flags)})")

# Clear write flag
flags &= ~WRITE_FLAG
print(f"After clearing WRITE_FLAG: {flags} (binary: {bin(flags)})")

# Bitwise operations on ASCII characters
print("\n4. Bitwise on Characters:")
char_a = 'B'
char_b = 'b'
print(f"'{char_a}' = {ord(char_a)} (binary: {bin(ord(char_a))})")
print(f"'{char_b}' = {ord(char_b)} (binary: {bin(ord(char_b))})")

# Convert uppercase to lowercase using bitwise OR with 32
uppercase_char = 'B'
lowercase_ascii = ord(uppercase_char) | 32  # 32 = 0b00100000
lowercase_char = chr(lowercase_ascii)
print(f"'{uppercase_char}' to lowercase: '{lowercase_char}' (using OR with 32)")

# Convert lowercase to uppercase using bitwise AND with ~32
lowercase_char = 'b'
uppercase_ascii = ord(lowercase_char) & ~32  # ~32 = ...11101111
uppercase_char = chr(uppercase_ascii)
print(f"'{lowercase_char}' to uppercase: '{uppercase_char}' (using AND with ~32)")

print("\nEnd of Bitwise Operators demonstration.")
