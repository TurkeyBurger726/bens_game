# CLASS EXAMPLE
class Car:
    # Function (method) with arguments
    def __init__(self, brand, color, speed):
        # Arguments: brand, color, speed
        self.brand = brand
        self.color = color
        self.speed = speed
    
    # Another function with arguments
    def drive(self, distance, time):
        # Arguments: distance, time
        print(f"The {self.color} {self.brand} drove {distance} miles in {time} hours")


# Using the class and passing arguments
my_car = Car("Toyota", "red", 60)  # Arguments: "Toyota", "red", 60
my_car.drive(100, 2)  # Arguments: 100, 2


# FUNCTION EXAMPLE with arguments
def greet(name, age):
    # Arguments: name, age
    print(f"Hello {name}, you are {age} years old")


greet("Ben", 20)  # Arguments: "Ben", 20
