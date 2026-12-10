"""Store each word from words.txt as a dictionary key, then check membership."""

file_handle = open("words.txt")
word_dict = dict()

for line in file_handle:
    words = line.split()
    for word in words:
        word_dict[word] = True

file_handle.close()

print("programs" in word_dict)
print("python" in word_dict)
