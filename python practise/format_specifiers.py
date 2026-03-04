# Format specifiers in f-strings

price1 = 30000.1459
price2 = -900087.23
price3 = 10002.24

print(f"price 1 is {price1:.2f}")
print(f"price 2 is {price2:.2f}")
print(f"price 3 is {price3:.2f}")

print(f"price 1 is {price1:10}")
print(f"price 2 is {price2:10}")
print(f"price 3 is {price3:10}")

print(f"price 1 is {price1:010}")
print(f"price 2 is {price2:010}")
print(f"price 3 is {price3:010}")

print(f"price 1 is {price1:<10}")
print(f"price 2 is {price2:<10}")
print(f"price 3 is {price3:<10}")

print(f"price 1 is {price1:>10}")
print(f"price 2 is {price2:>10}")
print(f"price 3 is {price3:>10}")

print(f"price 1 is {price1:^10}")
print(f"price 2 is {price2:^10}")
print(f"price 3 is {price3:^10}")

print(f"price 1 is {price1:+}")
print(f"price 2 is {price2:+}")
print(f"price 3 is {price3:+}")

print(f"price 1 is {price1:,}")
print(f"price 2 is {price2:,}")
print(f"price 3 is {price3:,}")

print(f"price 1 is {price1:+,.2f}")
print(f"price 2 is {price2:+,.2f}")
print(f"price 3 is {price3:+,.2f}")
