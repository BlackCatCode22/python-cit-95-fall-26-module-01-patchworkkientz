def create_detailed_message(num1, num2, num3):
    if num1 >= num2:
        if num1 >= num3:
            largest = num1
            largest_name = "num1"
        else:
            largest = num3
            largest_name = "num3"
    else:
        if num2 >= num3:
            largest = num2
            largest_name = "num2"
        else:
            largest = num3
            largest_name = "num3"

    message = (
        "Message to User: You entered three numbers, "
        + str(num1)
        + ", "
        + str(num2)
        + ", and "
        + str(num3)
        + ". The first whole number you entered was assigned to a variable named num1, "
        + "the second ("
        + str(num2)
        + ") to num2, and finally the third ("
        + str(num3)
        + ") was assigned to num3. Your input was processed and the largest number you entered was "
        + str(largest)
        + ", which belonged to an integer variable named "
        + largest_name
        + "."
    )
    return message


num1 = int(input("Enter the first integer: "))
num2 = int(input("Enter the second integer: "))
num3 = int(input("Enter the third integer: "))

print(create_detailed_message(num1, num2, num3))
