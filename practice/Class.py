class myclass:
    x = 5 # Class variable
    
p1 = myclass() # Instance of myclass
print(p1.x) # Accessing class variable through instance

class car :
        def __init__(self, model, year):
            self.model = model
            self.year = year
p1 = car("Toyota", 2020) # Instance of car
print(p1.model)  # Accessing instance variable
print(p1.year)   # Accessing instance variable
    