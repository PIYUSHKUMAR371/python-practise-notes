# Scope resolution (local vs global)

x = 10  # global

def func():
    x = 5  # local
    print("inside", x)

func()
print("outside", x)
