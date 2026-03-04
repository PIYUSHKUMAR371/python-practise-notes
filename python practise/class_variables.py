# Class variables example

class Person:
    species = "Homo sapiens"  # class variable

    def __init__(self, name):
        self.name = name

print(Person.species)
p = Person("Alice")
print(p.species)
