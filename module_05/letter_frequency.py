"""Count letters a-z in a file and print them in decreasing order of frequency."""

file_name = input("Enter a file name: ")
file_handle = open(file_name)

counts = dict()

for line in file_handle:
    line = line.lower()
    for char in line:
        if char >= "a" and char <= "z":
            counts[char] = counts.get(char, 0) + 1

file_handle.close()

freq_letter_pairs = list()
for letter, count in counts.items():
    freq_letter_pairs.append((count, letter))

freq_letter_pairs.sort(reverse=True)

for count, letter in freq_letter_pairs:
    print(letter, count)
