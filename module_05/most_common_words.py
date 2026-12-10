"""Count words in a file and print the ten most common, sorted by count."""

import string

file_name = input("Enter a file name: ")
if len(file_name) < 1:
    file_name = "romeo.txt"

file_handle = open(file_name)
counts = dict()

for line in file_handle:
    line = line.translate(str.maketrans("", "", string.punctuation))
    line = line.lower()
    words = line.split()
    for word in words:
        counts[word] = counts.get(word, 0) + 1

file_handle.close()

lst = list()
for key, val in counts.items():
    lst.append((val, key))

lst.sort(reverse=True)

for key, val in lst[:10]:
    print(key, val)
