# Assignment-7 | Dictionary Problem 14: Count the frequency of each word in a paragraph

paragraph = "python is easy and python is powerful and python is fun"
word_count = {}

for word in paragraph.split():
    word_count[word] = word_count.get(word, 0) + 1

print("Word frequency:", word_count)
