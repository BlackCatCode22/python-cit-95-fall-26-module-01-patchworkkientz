"""Extract New Revision numbers with a regular expression and print their average."""

import re

file_name = input("Enter file:")
file_handle = open(file_name)

numbers = []

for line in file_handle:
    line = line.rstrip()
    matches = re.findall(r"^New Revision: ([0-9]+)", line)
    if len(matches) > 0:
        numbers.append(float(matches[0]))

file_handle.close()

average = sum(numbers) / len(numbers)
print(int(average))
