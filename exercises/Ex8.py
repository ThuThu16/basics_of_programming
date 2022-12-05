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

class Car:
    def __init__(self, number = "", brand = ""):
        self.number = number
        self.brand = brand
       

    def __str__(self):
      return self.number +" "+ self.brand 
number = ""
brand = ""

Cars = []
i = 0
car1 = Car("ABC-123", "Audi")
car2 = Car("CDE-678", "BMW")
car3 = Car("HGS-234", "Ford")
car4 = Car("KBS-728", "Opel")
car5 = Car("JKS-259", "Skoda")
car6 = Car("IHD-594", "Audi")
car7 = Car("KOS-953", "BMW")
car8 = Car("LHS-402", "Ford")
car9 = Car("KSH-356", "Opel")
car10 = Car("NBI-483", "Skoda")

carlist = [car1, car2, car3, car4, car5, car6, car7, car8, car9, car10]
print(carlist)

sorted_by_reg_number = sorted(carlist, key=lambda car: car.number)
for car in sorted_by_reg_number:
    print(car)

sorted_by_model = sorted(carlist, key=lambda car: car.brand)
for car in sorted_by_model:
    print (car)




       




