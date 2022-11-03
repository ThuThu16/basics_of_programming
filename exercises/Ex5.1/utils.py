from utils import *


def show_info(): 
  print("I'm Utils.Info")
show_info()

def subtract():
   number1 = (int(input("Enter a number:")))
   number2 = (int(input("Enter another number:")))
   x = number1 - number2
   print(x)
subtract()

def average():
   value1 = (int(input("Enter a number:")))
   value2 = (int(input("Enter another number:")))
   value3 = (int(input("Enter one more number:")))
   y = value1 + value2 + value3  
   z = y/ 3
   print(round(z,1))
average()