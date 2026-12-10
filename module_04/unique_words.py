"""List unique words from a file, sorted alphabetically."""

file_name = input("Enter file: ")
file_handle = open(file_name)

unique_words = []

for line in file_handle:
    words = line.split()
    for word in words:
        if word not in unique_words:
            unique_words.append(word)

file_handle.close()
unique_words.sort()
print(unique_words)
