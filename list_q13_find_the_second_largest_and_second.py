# Assignment-7 | List Problem 13: Find the second largest and second smallest elements

nums = [5, -3, 8, 0, -1, 8, 2, 0, 7, -3]

distinct = sorted(set(nums))

print("Second largest:", distinct[-2])
print("Second smallest:", distinct[1])
