# *args and **kwargs

def mul(*nums):
    result = 1
    for n in nums:
        result *= n
    return result

print(mul(1, 2, 3, 4))

def info(**data):
    for key, value in data.items():
        print(key, value)

info(name="Bob", age=25)
