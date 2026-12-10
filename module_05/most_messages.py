"""Find who sent the most messages in a mailbox file."""

file_name = input("Enter a file name: ")
file_handle = open(file_name)

counts = dict()

for line in file_handle:
    if line.startswith("From "):
        words = line.split()
        email = words[1]
        counts[email] = counts.get(email, 0) + 1

file_handle.close()

most_address = None
most_count = None
for email, count in counts.items():
    if most_count is None or count > most_count:
        most_address = email
        most_count = count

print(most_address, most_count)
