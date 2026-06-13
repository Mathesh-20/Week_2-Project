file = open("student.txt", "w")

name = input("Enter Student Name: ")

file.write(name)

file.close()

file = open("student.txt", "r")

content = file.read()

print("\nFile Content:")
print(content)

file.close()