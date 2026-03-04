# Conditional expressions (ternary operator)

num = 8
a = 6
b = 7
age = 25
temp = 20
user = "admin"

print("positive" if num > 0 else "negative")
result = "EVEN" if num % 2 == 0 else "ODD"
max_num = a if a > b else b
min_num = a if a < b else b
status = "Adult" if age >= 18 else "Child"
weather = "Hot" if temp > 20 else "cold"
access = "Full Access" if user == "admin" else "limited access"

print(access)
