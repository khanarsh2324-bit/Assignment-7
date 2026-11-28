# Assignment-7 | Dictionary Problem 19: Remove dictionary entries with values less than 50

students = {"Rahul": 85, "Neha": 92, "Amit": 78, "Priya": 45, "Karan": 78}

filtered = {k: v for k, v in students.items() if v >= 50}
print("After removing values less than 50:", filtered)
