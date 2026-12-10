"""Read integers until done, then display their total, count, and average."""

total = 0
count = 0

while True:
    user_input = input("Enter an integer or 'done' to finish: ")
    if user_input == "done":
        break

    try:
        number = int(user_input)
    except ValueError:
        print("Invalid input. Please enter an integer or 'done'.")
        continue

    total += number
    count += 1

if count > 0:
    print("Total:", total)
    print("Count:", count)
    print("Average:", total / count)
else:
    print("No integers were entered.")
