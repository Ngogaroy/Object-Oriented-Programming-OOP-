# Animal Polymorphism
class Animal:
    def move(self):
        print("This animal moves somehow...")

class Dog(Animal):
    def move(self):
        print("Dog runs 🐕💨")

class Bird(Animal):
    def move(self):
        print("Bird flies 🐦✈️")

class Fish(Animal):
    def move(self):
        print("Fish swims 🐟🌊")


# Vehicle Polymorphism
class Vehicle:
    def move(self):
        print("This vehicle moves somehow...")

class Car(Vehicle):
    def move(self):
        print("Car drives 🚗")

class Plane(Vehicle):
    def move(self):
        print("Plane flies ✈️")

class Boat(Vehicle):
    def move(self):
        print("Boat sails 🚤")

# Demonstration
animals = [Dog(), Bird(), Fish()]
vehicles = [Car(), Plane(), Boat()]

print("🐾 Animal movements:")
for a in animals:
    a.move()

print("\n🚘 Vehicle movements:")
for v in vehicles:
    v.move()
