# Duck typing illustration

def quack(animal):
    animal.quack()

class Duck:
    def quack(self):
        print("Quack")

class Person:
    def quack(self):
        print("I'm quacking like a duck")

quack(Duck())
quack(Person())
