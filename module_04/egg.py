"""Count Subject lines in a mailbox file, with an Easter egg file name."""

file_name = input("Enter the file name: ")

if file_name == "na na boo boo":
    print("NA NA BOO BOO TO YOU - You have been punk'd!")
    quit()

try:
    file_handle = open(file_name)
except FileNotFoundError:
    print("File cannot be opened:", file_name)
    quit()

count = 0
for line in file_handle:
    if line.startswith("Subject:"):
        count += 1

file_handle.close()
print("There were", count, "subject lines in", file_name)
