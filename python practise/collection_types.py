# Collections: lists, sets, and tuples

# list example
fruit = ["apple", "orange", "grapes", "guava", "banana"]
print(len(fruit))
print("apple" in fruit)

fruit[0] = "pineapple"
fruit.append("dragon fruit")
fruit.remove("apple")
fruit.sort()
fruit.reverse()
fruit.insert(0, "pineapple")
print(fruit[0])
print(fruit[0:3])
print(fruit[::3])
print(fruit.index("apple"))
print(fruit.count("banana"))

for x in fruit:
    print(x)

# set example
unique = {1, 2, 3}
unique.add(4)
unique.remove(2)
print(unique)

# tuple example (immutable)
coords = (10, 20)
print(coords)
