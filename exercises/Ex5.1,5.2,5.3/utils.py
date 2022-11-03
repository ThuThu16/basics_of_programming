#from operator import length_hint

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

length = int(input("Enter trip length in km:"))
fuel_price = input("Enter fuel price/liter:")
consumption = input("Enter fuel consumption/100km:")

def calc_consumption(): 
   fuel_consumed = length/ 100 * float(consumption)
   print("Fuel consumed: " + str(round(fuel_consumed,2)) + " liter")
   cost = fuel_consumed * float(fuel_price)
   print("Cost: " + str(round(cost,2)) + " €")
calc_consumption()
