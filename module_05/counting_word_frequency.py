"""Count how often each word appears in a file and print the most common word."""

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

most_common_word = None
most_common_count = None
for word, count in counts.items():
    if most_common_count is None or count > most_common_count:
        most_common_word = word
        most_common_count = count

print(most_common_word, most_common_count)
