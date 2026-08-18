# Writing binary data
data = b'\x05\x06\x07\x08\x09'
with open('binary.dat', 'wb') as f:
    f.write(data)

# Reading binary data
with open('binary.dat', 'rb') as f:
    content = f.read()
    print(f"Bytes: {list(content)}")
