"""Count From addresses, then use sorted tuples to print who sent the most."""

file_name = input("Enter a file name: ")
file_handle = open(file_name)

counts = dict()

for line in file_handle:
    if line.startswith("From "):
        words = line.split()
        email = words[1]
        counts[email] = counts.get(email, 0) + 1

file_handle.close()

count_email_pairs = list()
for email, count in counts.items():
    count_email_pairs.append((count, email))

count_email_pairs.sort(reverse=True)
most_count, most_address = count_email_pairs[0]
print(most_address, most_count)
