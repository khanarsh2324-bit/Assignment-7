# Assignment-7 | Dictionary Problem 18: Find duplicate values in a dictionary

students = {"Rahul": 85, "Neha": 92, "Amit": 78, "Priya": 45, "Karan": 78}

seen = set()
duplicate_values = set()

for v in students.values():
    if v in seen:
        duplicate_values.add(v)
    else:
        seen.add(v)

print("Duplicate values:", duplicate_values if duplicate_values else "None")
