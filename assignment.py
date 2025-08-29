# Activity 1: Class representing a Smartphone

class Smartphone:
    def __init__(self, brand, model, battery):
        self.brand = brand
        self.model = model
        self.battery = battery  # percentage

    def call(self, number):
        if self.battery > 0:
            print(f"Calling {number} from {self.brand} {self.model}...")
            self.battery -= 5
        else:
            print("Battery too low to make a call.")

    def charge(self):
        self.battery = 100
        print("Phone fully charged!")

# Inheritance: Smartwatch inherits from Smartphone
class Smartwatch(Smartphone):
    def __init__(self, brand, model, battery, heart_rate=70):
        super().__init__(brand, model, battery)
        self.heart_rate = heart_rate

    def track_heart_rate(self):
        print(f"Current heart rate: {self.heart_rate} bpm")

    # Polymorphism: override charge method
    def charge(self):
        self.battery = 80
        print("Smartwatch charged to 80%!")

# Example usage
phone = Smartphone("Samsung", "Galaxy S21", 50)
watch = Smartwatch("Apple", "Watch Series 7", 30, heart_rate=65)

phone.call("08012345678")


# Activity 2: Vehicles with polymorphic move() method
class Vehicle:
    def move(self):
        print("Vehicle is moving.")

class Car(Vehicle):
    def move(self):
        print("Driving 🚗")

class Plane(Vehicle):
    def move(self):
        print("Flying ✈️")

class Boat(Vehicle):
    def move(self):
        print("Sailing 🚤")

# Example usage
vehicles = [Car(), Plane(), Boat()]
for v in vehicles:
    v.move()