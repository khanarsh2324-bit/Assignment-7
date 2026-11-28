# Assignment-7 | Dictionary Problem 15: Find the student with the highest marks

students = {"Rahul": 85, "Neha": 92, "Amit": 78, "Priya": 45, "Karan": 78}

top_student = max(students, key=students.get)

print("Highest marks:", top_student, "-", students[top_student])
