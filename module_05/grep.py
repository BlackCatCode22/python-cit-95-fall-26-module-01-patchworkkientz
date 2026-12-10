"""Count how many lines in a mailbox file match a regular expression."""

import re

pattern = input("Enter a regular expression: ")
file_name = "mbox.txt"
try:
    file_handle = open(file_name)
except FileNotFoundError:
    file_name = "../module_04/mbox.txt"
    file_handle = open(file_name)

count = 0
for line in file_handle:
    line = line.rstrip()
    if re.search(pattern, line):
        count += 1

file_handle.close()
print("mbox.txt had", count, "lines that matched", pattern)
