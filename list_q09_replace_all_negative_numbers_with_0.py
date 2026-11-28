# Assignment-7 | List Problem 9: Replace all negative numbers with 0

nums = [5, -3, 8, 0, -1, 8, 2, 0, 7, -3]

replaced = [0 if n < 0 else n for n in nums]
print("After replacing negatives with 0:", replaced)
