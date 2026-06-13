students = {}

while True:
    name = input("\nEnter Student Name (type 'stop' to end): ")

    if name.lower() == "stop":
        break

    mark1 = int(input("Enter Mark 1: "))
    mark2 = int(input("Enter Mark 2: "))
    mark3 = int(input("Enter Mark 3: "))

    total = mark1 + mark2 + mark3
    average = total / 3

    if average >= 90:
        grade = "A"
    elif average >= 75:
        grade = "B"
    elif average >= 50:
        grade = "C"
    else:
        grade = "Fail"

    students[name] = {
        "Total": total,
        "Average": average,
        "Grade": grade
    }

print("\n----- Student Report -----")

for name, details in students.items():
    print("\nName:", name)
    print("Total:", details["Total"])
    print("Average:", details["Average"])
    print("Grade:", details["Grade"])