# 7.3.
# You have three cars in your garage. Declare a class Car. 
# Car has three properties; brand, model and price. 
# Create at least three different car objects. 
# Set the properties like this:

# brand="Skoda" model="Octavia" price=3000
# brand="Audi" model="A4" price=4000
# brand="Volvo" model="V70" price=5000

# Print information of all cars into the console. In addition, calculate the combined price of all cars and print that into the console.

class Car:
    number = ""
    brand = ""
    model = ""
    price = 0

class Car:
    def __init__(self, number = "", brand = "", model = "",price = 0):
        self.number = number
        self.brand = brand
        self.model = model
        self.price = price

    def __str__(self):
      return self.number +" "+ self.brand + " " + self.model + " " + str(self.price)
number = ""
brand = ""
model = ""
price = 0

car1 = Car("car1:","Skoda","Octavia",3000)
car2 = Car("car2:","Audi","A4",4000)
car3 = Car("car3:", "Volvo", "V470", 5000)

total = car1.price + car2.price + car3.price

print(car1)
print(car2)
print(car3)
print("Total price of the cars is " + str(total))

# Next, create at least five random car objects from these brands: 'Audi', 'BMW', 'Ford', 'Opel', 'Skoda', 'Volvo' ja 'VW'. 
# Cars model property can be left empty if you wish. 
# Generate a random price for each car in range 1000-10000. 
# Add created cars into a list-collection.

Cars = []
i = 0
import random
car4 = Car("car1", "Audi","-",str(random.randint(1000,10000)))
car5 = Car("car2", "BMW","-",str(random.randint(1000,10000)))
car6 = Car("car3", "Ford","-",str(random.randint(1000,10000)))
car7 = Car("car4", "Opel","-",str(random.randint(1000,10000)))
car8 = Car("car5", "Skoda","-",str(random.randint(1000,10000)))


carlist = [car4, car5, car6, car7, car8]
print(carlist)


for car in carlist:
    print(car)


