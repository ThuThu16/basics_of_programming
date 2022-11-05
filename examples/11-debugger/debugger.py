# use some random numbers to observe in debugger
from random import *

def step():
    print("Inside the 'step' function")
    print("All done here, exiting step function")

def step_with_params(param1, param2):
    if param1 > param2:
        print("param1 is larger than param2")
    else:
        print("param1 is smaller or equal to param2")

    #observe now param1 and param2 values change
    param1 += param2
    param2 += param1

    print("All done here, exiting step_with_params function")

#declare couple of int variables
#observe the number2 in the debugger to see what number is assigned to it
number1 = 10
number2 = randint(0,100)

# print the values ​​of our variables
print("value of number1 is", number1)
print("value of number2 is", number2)

# task: swap values of number1 and number2,
# ie: number1 gets the value if number2 and vice versa

temp = number1
number1 = number2
number2 = temp

print("value of number1 is", number1)
print("value of number2 is", number2)


step()

step_with_params(number1, number2)

print("debugger.py, all done, exiting")

