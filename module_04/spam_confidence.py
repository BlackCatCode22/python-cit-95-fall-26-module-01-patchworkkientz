"""Compute the average X-DSPAM-Confidence value in a mailbox file."""

file_name = input("Enter the file name: ")
file_handle = open(file_name)

count = 0
total = 0.0

for line in file_handle:
    if line.startswith("X-DSPAM-Confidence:"):
        colon_position = line.find(":")
        confidence = float(line[colon_position + 1 :].strip())
        total += confidence
        count += 1

file_handle.close()

print("Average spam confidence:", total / count)
