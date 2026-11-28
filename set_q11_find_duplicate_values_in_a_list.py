# Assignment-7 | Set Problem 11: Find duplicate values in a list using a set

values = [1, 2, 2, 3, 3, 3, 4]

seen = set()
duplicates = set()

for v in values:
    if v in seen:
        duplicates.add(v)
    else:
        seen.add(v)

print("Duplicate values:", duplicates)
