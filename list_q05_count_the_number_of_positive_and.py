# Assignment-7 | List Problem 5: Count the number of positive and negative numbers

nums = [5, -3, 8, 0, -1, 8, 2, 0, 7, -3]

positive = 0
negative = 0

for n in nums:
    if n > 0:
        positive += 1
    elif n < 0:
        negative += 1

print("Positive numbers:", positive)
print("Negative numbers:", negative)
