# Assignment-7 | Tuple Problem 15: Create a tuple containing only even numbers from another tuple

mixed = (1, 2, 3, 4, 5, 6, 7, 8, 9, 10)

evens = tuple(x for x in mixed if x % 2 == 0)
print("Even numbers tuple:", evens)
