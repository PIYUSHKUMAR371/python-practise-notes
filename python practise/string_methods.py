# String methods examples

name = input("enter your full name: ")
phone_number = input("enter your phone: ")

result = len(name)  # count characters including spaces
result = name.find("")  # position of first occurrence
result = name.rfind("")  # position of last occurrence

name = name.capitalize()  # first letter uppercase
name = name.upper()       # whole string upper
name = name.lower()       # whole string lower

result = name.isdigit()   # True if all digits
result = name.isalpha()   # True if all letters

result = phone_number.count("-")
result = phone_number.replace("-", " ")

print(result)
