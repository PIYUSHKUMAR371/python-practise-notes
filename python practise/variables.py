# Variables and Data Types
# Examples demonstrating strings, integers, floats, and booleans.

# strings
first_name = "bro"  # this string can be in '' or in ""
food = "momos"
email = "brocode123@gmail.com"

# integers
age = 13
quantity = 3
amount_of_people = 30

# floats
price = 10.99
decimal_no = 23.33
distance = 1232.44

# booleans
is_student = True  # True or False (capital T/F)
for_sale = True

print(first_name)  # variable holds the value, without quotes
print(f"hello {first_name}")
print(f"hello {food}")
print(f"yo my guys {email}")
print(f"you are years {age}")
print(f"you are buying {quantity}")
print(f"your class has {amount_of_people}")
print(f"your price is {price}")
print(f"you are testing {decimal_no}")
print(f"you are testing {distance}")
print(f"you testing the boolean {is_student}")

# boolean usage in a conditional
if is_student:
    print("you are a student")
else:
    print("you are not a student")

if for_sale:
    print("that item is for sale")
else:
    print("this is not for sale")
