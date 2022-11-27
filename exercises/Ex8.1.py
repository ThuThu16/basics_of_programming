# 8.1.
# Implement a program that stores the playing cards in a standard 52-card deck. 
# The suits are: clubs, diamonds, hearts and spades; card values range from 1-13. 
# Use the collection of your choice to store the cards and print a deck of cards to the console.


cardlist = ["Clubs", "Diamonds", "Hearts", "Spades"]
print(cardlist)


for i in range(1,14):
    for card in cardlist:  
       cards = card + " - " +str(i)
       print(cards)
    



