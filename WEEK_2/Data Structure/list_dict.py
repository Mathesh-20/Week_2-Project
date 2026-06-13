students = ["Mathesh", "Dhanush", "Harini"]

print("Student List:")
for student in students:
    print(student)

student_marks = {
    "Mathesh": 90,
    "Dhanush": 85,
    "Harini": 95
}

print("\nStudent Marks:")
for name, mark in student_marks.items():
    print(name, ":", mark)