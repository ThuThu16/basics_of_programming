# 8.1.
# Implement a program that stores the playing cards in a standard 52-card deck. 
# The suits are: clubs, diamonds, hearts and spades; card values range from 1-13. 
# Use the collection of your choice to store the cards and print a deck of cards to the console.

import itertools, random


decks = list(itertools.product(['K','Q','J','1','2','3','4','5','6','7','8','9','10'],['Spade','Heart','Diamond','Club']))
for card in decks:
 print(card)


# 8.2.
# Shuffle the deck of cards. 
# Implement a shuffle function that shuffles a deck of cards in random order.
# Call the shuffle function and print a deck of cards to the console.

random.shuffle(decks)
for shuffle_card in decks:
 print(shuffle_card)


# 8.3.
# Implement a program that can store data for ten different cars. 
# Car should have at least registration number (eg ABC-123) and car make (eg Skoda). 
# Invent various registration numbers and car brands by yourself.
# Save the data of ten cars to the collection of your choice. 
# Then print the car information first in alphabetical order by car brand, and then in alphabetical order by registration number.  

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

Cars = []
i = 0
import random
car4 = Car("car1", "Audi")
car5 = Car("car2", "BMW")
car6 = Car("car3", "Ford")
car7 = Car("car4", "Opel")
car8 = Car("car5", "Skoda","-",str(random.randint(1000,10000)))


carlist = [car4, car5, car6, car7, car8]
print(carlist)


for car in carlist:
    print(car)




       




