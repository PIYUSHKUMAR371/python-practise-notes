# Type Casting: converting between data types

name = "bro code"
age = 25

gpa = 3.2
is_student = True

# convert float to int
print(int(gpa))  # outputs 3

# convert int to float and string
print(float(age))  # outputs 25.0
print(str(age))    # outputs '25'

print(type(str(age)))  # <class 'str'>

# now the string cannot be incremented as a number
# age += 1  # would raise TypeError

# boolean conversion
print(bool(name))  # True for any non-empty string
print(bool(""))  # False, empty string
