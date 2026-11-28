# Assignment-7 | List Problem 18: Find elements that are present in the first list but not in the second

list1 = [1, 2, 3, 4, 5]
list2 = [4, 5, 6, 7]

only_first = [x for x in list1 if x not in list2]
print("In first but not in second:", only_first)
