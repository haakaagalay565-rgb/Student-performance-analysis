import csv

# Read student data
with open("Students.csv", "r") as file:
    students = csv.DictReader(file)

    print("STUDENT PERFORMANCE ANALYSIS")
    print("-----------------------------")

    for student in students:
        name = student["Name"]

        marks = [
            int(student["Math"]),
            int(student["English"]),
            int(student["Science"])
        ]

        average = sum(marks) / len(marks)

        result = "Pass" if average >= 50 else "Fail"

        print(f"Name: {name}")
        print(f"Average: {average:.2f}")
        print(f"Result: {result}")
        print("-----------------------------")
