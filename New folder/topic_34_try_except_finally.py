try:
    file = open('student_data.txt', 'r')
    content = file.read()
except FileNotFoundError:
    print("File not found, creating sample data")
    with open('student_data.txt', 'w') as f:
        f.write("Shivank sample data")
finally:
    print("File operation attempted")
