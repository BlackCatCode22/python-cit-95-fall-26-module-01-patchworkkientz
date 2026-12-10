"""Count how many messages were sent during each hour of the day."""

file_name = input("Enter a file name: ")
file_handle = open(file_name)

counts = dict()

for line in file_handle:
    if line.startswith("From "):
        words = line.split()
        time = words[5]
        hour = time.split(":")[0]
        counts[hour] = counts.get(hour, 0) + 1

file_handle.close()

for hour, count in sorted(counts.items()):
    print(hour, count)
