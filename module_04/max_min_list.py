"""Store numbers in a list, then print the maximum and minimum."""

numbers = []

while True:
    user_input = input("Enter a number: ")
    if user_input == "done":
        break

    try:
        number = float(user_input)
        numbers.append(number)
    except ValueError:
        print("Invalid input")
        continue

print("Maximum:", max(numbers))
print("Minimum:", min(numbers))
