# Assignment-7 | Dictionary Problem 12: Sort a dictionary by values

students = {"Rahul": 85, "Neha": 92, "Amit": 78, "Priya": 45, "Karan": 78}

print("Sorted by values:", dict(sorted(students.items(), key=lambda item: item[1])))
