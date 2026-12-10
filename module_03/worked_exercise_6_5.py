"""Worked Exercise 6.5: collect numbers in a list and find min and max."""

# Initialize an empty list to store numbers.
numbers = []

while True:
    user_input = input("Enter a number or 'done' to finish: ")

    if user_input == "done":
        break

    try:
        number = float(user_input)
        numbers.append(number)
    except ValueError:
        print("Invalid input. Please enter a numeric value or 'done'.")

if numbers:
    print("Maximum:", max(numbers))
    print("Minimum:", min(numbers))
else:
    print("No numbers were entered.")
