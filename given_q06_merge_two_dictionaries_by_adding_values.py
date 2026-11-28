# Assignment-7 | Given Program 6: Merge Two Dictionaries by Adding Values of Common Keys

dict1 = {"A": 10, "B": 20, "C": 30}
dict2 = {"B": 15, "C": 25, "D": 40}

result = dict1.copy()

for key, value in dict2.items():
    if key in result:
        result[key] += value
    else:
        result[key] = value

print(result)
