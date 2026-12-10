# Chapter 3 practice — Python for Everybody
# Conditional execution
# Run it with: python3 chapter_03_practice.py

# Boolean expressions and comparison operators
print(5 == 5)
print(5 == 6)
print(type(True))

x = 7
y = 3
print(x > y)
print(x != y)

# Logical operators
print(x > 0 and x < 10)
print(x % 2 == 0 or x % 3 == 0)
print(not (x > y))

# if statement
if x > 0:
    print('x is positive')

# if / else
if x % 2 == 0:
    print('x is even')
else:
    print('x is odd')

# if / elif / else
if x < y:
    print('x is less than y')
elif x > y:
    print('x is greater than y')
else:
    print('x and y are equal')

# Nested conditionals simplified with and
if 0 < x and x < 10:
    print('x is a positive single-digit number')

# Score to grade (Chapter 3 Exercise 3 pattern)
score = 0.75
if score < 0.0 or score > 1.0:
    print('Bad score')
elif score >= 0.9:
    print('A')
elif score >= 0.8:
    print('B')
elif score >= 0.7:
    print('C')
elif score >= 0.6:
    print('D')
else:
    print('F')

# try / except — valid numeric input
temperature_input = '72'
try:
    fahrenheit = float(temperature_input)
    celsius = (fahrenheit - 32.0) * 5.0 / 9.0
    print(celsius)
except:
    print('Please enter a number')

# try / except — invalid input
temperature_input = 'fred'
try:
    fahrenheit = float(temperature_input)
    celsius = (fahrenheit - 32.0) * 5.0 / 9.0
    print(celsius)
except:
    print('Please enter a number')
