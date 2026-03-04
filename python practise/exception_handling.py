# Exception handling

try:
    x = int(input("Enter a number: "))
    print(10/x)
except ValueError:
    print("Not a valid integer")
except ZeroDivisionError:
    print("Cannot divide by zero")
finally:
    print("Done")
