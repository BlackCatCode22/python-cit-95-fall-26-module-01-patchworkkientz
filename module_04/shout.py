"""Read a file and print each line in uppercase."""

file_name = input("Enter a file name: ")
file_handle = open(file_name)

for line in file_handle:
    print(line.rstrip().upper())

file_handle.close()
