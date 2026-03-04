# 2D Collections demonstration using nested loops

# create a grid of symbols using nested loops
rows = int(input("enter number of rows: "))
cols = int(input("enter number of columns: "))
sym = input("enter a symbol: ")

for i in range(rows):
    for j in range(cols):
        print(sym, end="")
    print()
