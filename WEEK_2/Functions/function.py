def calculate_total(m1, m2, m3):
    total = m1 + m2 + m3
    return total

def calculate_average(total):
    avg = total / 3
    return avg

mark1 = int(input("Enter Mark 1: "))
mark2 = int(input("Enter Mark 2: "))
mark3 = int(input("Enter Mark 3: "))

total = calculate_total(mark1, mark2, mark3)
average = calculate_average(total)

print("Total Marks:", total)
print("Average Marks:", average)