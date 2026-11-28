# Assignment-7 | Given Program 4: Count Vowels Using a Dictionary

text = input("Enter a string: ")
vowels = "aeiouAEIOU"
count = {}

for ch in text:
    if ch in vowels:
        count[ch] = count.get(ch, 0) + 1

print(count)
