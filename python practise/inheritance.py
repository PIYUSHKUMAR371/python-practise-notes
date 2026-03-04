# Inheritance

class Vehicle:
    def drive(self):
        print("Driving")

class Car(Vehicle):
    pass

c = Car()
c.drive()
