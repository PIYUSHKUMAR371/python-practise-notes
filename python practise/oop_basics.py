# Object-oriented programming basics

class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        print(f"{self.name} makes a sound")

cat = Animal("Whiskers")
cat.speak()
