"""Print sender addresses from From lines and count how many there are."""

file_name = input("Enter a file name: ")
file_handle = open(file_name)

count = 0

for line in file_handle:
    if line.startswith("From "):
        words = line.split()
        print(words[1])
        count += 1

file_handle.close()
print("There were", count, "lines in the file with From as the first word")
