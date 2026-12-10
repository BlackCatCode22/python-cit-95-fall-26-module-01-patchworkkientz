"""Count words, then sort (count, word) tuples to print the most common words."""

file_name = input("Enter file: ")
if len(file_name) < 1:
    file_name = "clown.txt"

file_handle = open(file_name)
counts = dict()

for line in file_handle:
    words = line.split()
    for word in words:
        counts[word] = counts.get(word, 0) + 1

file_handle.close()

count_word_pairs = list()
for word, count in counts.items():
    count_word_pairs.append((count, word))

count_word_pairs.sort(reverse=True)

for count, word in count_word_pairs[:5]:
    print(word, count)
