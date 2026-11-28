# Assignment-7 | List Problem 16: Move all zeros to the end of the list

nums = [5, -3, 8, 0, -1, 8, 2, 0, 7, -3]

non_zeros = [n for n in nums if n != 0]
zeros = [0] * (len(nums) - len(non_zeros))

print("Zeros moved to end:", non_zeros + zeros)
