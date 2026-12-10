"""Count messages by the domain name in each From address."""

file_name = input("Enter a file name: ")
file_handle = open(file_name)

counts = dict()

for line in file_handle:
    if line.startswith("From "):
        words = line.split()
        email = words[1]
        domain = email.split("@")[1]
        counts[domain] = counts.get(domain, 0) + 1

file_handle.close()
print(counts)
