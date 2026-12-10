"""Count how many messages came from each email address."""

file_name = input("Enter file name: ")
file_handle = open(file_name)

counts = dict()

for line in file_handle:
    if line.startswith("From "):
        words = line.split()
        email = words[1]
        counts[email] = counts.get(email, 0) + 1

file_handle.close()
print(counts)
