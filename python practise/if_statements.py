# If statements

age = int(input("enter your age: "))

if age >= 100:
    print("you are too old to sign up")
elif age >= 18:
    print("you are now signed up")
elif age < 0:
    print("you are not born yet")
else:
    print("enter correctly")

response = input("would you like some food (Y/N)? ")
if response == "Y":
    print("have some food")
else:
    print("no food")

name = input("enter the name: ")
if name == "":
    print("you did not type in your name")
else:
    print(f"hello {name}")
