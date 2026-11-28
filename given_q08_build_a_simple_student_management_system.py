# Assignment-7 | Given Program 8: Build a Simple Student Management System

students = []

students.append({"Name": "Rahul", "Marks": 85})
students.append({"Name": "Neha", "Marks": 92})
students.append({"Name": "Amit", "Marks": 78})

print("Student Details")

for student in students:
    print(student["Name"], "-", student["Marks"])
