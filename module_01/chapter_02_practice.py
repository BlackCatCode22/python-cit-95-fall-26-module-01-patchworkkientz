# Chapter 2 practice — Python for Everybody
# Variables, expressions, and statements
# Run it with: python3 chapter_02_practice.py

# Values and types
print(type('Hello, World!'))
print(type(17))
print(type(3.2))

# Variables with mnemonic names
hours_worked = 35.0
hourly_rate = 12.50
gross_pay = hours_worked * hourly_rate
print(gross_pay)

# Operators and expressions
print(20 + 32)
print(5 ** 2)
print((5 + 9) * (15 - 7))

# Modulus operator
quotient = 7 // 3
remainder = 7 % 3
print(quotient, remainder)

# Order of operations (PEMDAS)
print(2 * 3 - 1)
print(6 + 4 / 2)

# Chapter 2 Exercise 4
width = 17
height = 12.0
print(width // 2)
print(width / 2.0)
print(height / 3)
print(1 + 2 * 5)

# String concatenation and repetition
first = 'throat'
second = 'warbler'
print(first + second)
print(first * 3)

# Celsius to Fahrenheit (Chapter 2 Exercise 5)
celsius = 25.0
fahrenheit = celsius * 9.0 / 5.0 + 32.0
print(fahrenheit)
