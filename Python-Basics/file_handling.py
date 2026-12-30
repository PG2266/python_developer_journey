# Writing to a File

file = open("student.txt", "w")
file.write("Welcome to Python Development!\n")
file.write("Learning File Handling.")
file.close()

print("File created successfully!")

# Reading from a File

file = open("student.txt", "r")
content = file.read()
print("File Content:")
print(content)
file.close()

# Appending to a File

file = open("student.txt", "a")
file.write("\nPython is interesting!")
file.close()

print("New content added successfully!")

# Reading Updated Content

file = open("student.txt", "r")
print("Updated File Content:")
print(file.read())
file.close()