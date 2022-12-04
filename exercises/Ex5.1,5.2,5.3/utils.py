# 5.1.
# Create new source file 'utils.py'.
# Implement function show_info, which prints into the console "I'm Utils.Info"
# Create another new source file 'tester.py', where you call function show_info. 
# Verify that output of the show_info is printed to the console.


#from operator import length_hint

def show_info(): 
  print("I'm Utils.Info")
show_info()

# 5.2.
# Add function subtract into the 'utils.py' file. subtract function takes two parameters and should return a subtraction of the given two parameters.
# Add another function average into the 'utils.py' file. average function takes three parametes and should return average of the given parameters in precision of one decimal place.
# Test these new functions with varying parameters and verify that they return correct values.
  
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

# 5.3.
# Add function calc_consumption into the 'utils.py' file. calc_consumption takes parameters:

# Vehicle fuel consumption as liters per 100km
# Cost of fuel per liter
# Traveled distance in kilometres.

# The calc_consumption function prints to the console how many liters of fuel have been used on the way, as well as the amount of money spent on fuel.
# Create a file 'consumption.py' asking the user: consumption, fuel price and distance traveled. Then call the calc_consumption function from the program.
#  Check that the function calculates consumption and fuel price correctly.

length = int(input("Enter trip length in km:"))
fuel_price = input("Enter fuel price/liter:")
consumption = input("Enter fuel consumption/100km:")

def calc_consumption(): 
   fuel_consumed = length/ 100 * float(consumption)
   print("Fuel consumed: " + str(round(fuel_consumed,2)) + " liter")
   cost = fuel_consumed * float(fuel_price)
   print("Cost: " + str(round(cost,2)) + " €")
calc_consumption()
