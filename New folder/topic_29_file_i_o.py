# Writing
with open('test.txt', 'w') as f:
    f.write("Hello from Shivank's file!")

# Reading
with open('test.txt', 'r') as f:
    content = f.read()
    print(content)
