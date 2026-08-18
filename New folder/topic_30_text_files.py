# Reading line by line
with open('notes.txt', 'r') as f:
    for line_num, line in enumerate(f, 1):
        print(f"{line_num}: {line.strip()}")

# Writing multiple lines
lines = ["Shivank line", "Python line", "Journal line"]
with open('notes.txt', 'w') as f:
    f.write('\n'.join(lines))
