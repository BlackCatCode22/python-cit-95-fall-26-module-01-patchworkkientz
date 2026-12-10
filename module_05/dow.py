"""Count how many mail messages were sent on each day of the week."""

file_name = input("Enter a file name: ")
file_handle = open(file_name)

days = dict()

for line in file_handle:
    if line.startswith("From "):
        words = line.split()
        day = words[2]
        days[day] = days.get(day, 0) + 1

file_handle.close()
print(days)
