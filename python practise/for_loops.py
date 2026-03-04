# For loops

for x in range(1, 11):
    print(x)

for x in reversed(range(1, 11)):
    print(x)

for x in range(1, 11, 3):
    print(x)

credit_card = "1234-5678-3456"
for x in credit_card:
    print(x)

for x in range(1, 21):
    if x == 13:
        continue
    print(x)

for x in range(1, 21):
    if x == 13:
        break
    print(x)
