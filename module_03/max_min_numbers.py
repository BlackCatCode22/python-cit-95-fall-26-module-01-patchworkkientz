"""Read numbers until done, then display the maximum and minimum."""

numbers = []

while True:
    user_input = input("Enter a number or 'done' to finish: ")
    if user_input == "done":
        break

    try:
        numbers.append(float(user_input))
    except ValueError:
        print("Invalid input. Please enter a number or 'done'.")

if numbers:
    print("Maximum:", max(numbers))
    print("Minimum:", min(numbers))
else:
    print("No numbers were entered.")
