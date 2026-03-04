# Logical Operators: or, and, not

temp = 36
is_raining = False

if temp > 35 or temp < 0 or is_raining:
    print("the outdoor event is cancelled")
else:
    print("the outdoor event is still scheduled")

# another example
temp = -5
is_sunny = False

if temp >= 28 and is_sunny:
    print("it's not outside")
    print("it is sunny")
elif temp <= 0 and is_sunny:
    print("it is cold outside")
    print("it is sunny")
elif temp < 28 and temp > 0 and is_sunny:
    print("it is warm outside")
    print("it is sunny")
elif temp >= 28 and not is_sunny:
    print("it's hot outside")
    print("it is not sunny")
elif temp <= 0 and not is_sunny:
    print("it is cold and not sunny")
elif temp < 28 and temp > 0 and not is_sunny:
    print("it is warm but not sunny")
