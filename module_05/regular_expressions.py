"""Use regular expressions to find From lines and extract email addresses."""

import re

file_name = input("Enter file: ")
if len(file_name) < 1:
    file_name = "mbox-short.txt"

file_handle = open(file_name)

for line in file_handle:
    line = line.rstrip()
    if re.search(r"^From:", line):
        print(line)

file_handle.close()

print()

file_handle = open(file_name)
for line in file_handle:
    line = line.rstrip()
    emails = re.findall(r"^From (\S+@\S+)", line)
    if len(emails) > 0:
        print(emails[0])

file_handle.close()
