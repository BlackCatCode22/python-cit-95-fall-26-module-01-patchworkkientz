def comput_pay(hours_worked, hourly_rate):
    if hours_worked > 40:
        regular_pay = 40 * hourly_rate
        overtime_pay = (hours_worked - 40) * hourly_rate * 1.5
        gross_pay = regular_pay + overtime_pay
    else:
        gross_pay = hours_worked * hourly_rate
    return gross_pay


hours_worked = float(input("Enter Hours: "))
hourly_rate = float(input("Enter Rate: "))
gross_pay = comput_pay(hours_worked, hourly_rate)
print("Pay", gross_pay)
