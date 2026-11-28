# Assignment-7 | List Problem 11: Remove all duplicate elements from a list

nums = [5, -3, 8, 0, -1, 8, 2, 0, 7, -3]

unique = []

for n in nums:
    if n not in unique:
        unique.append(n)

print("List without duplicates:", unique)
