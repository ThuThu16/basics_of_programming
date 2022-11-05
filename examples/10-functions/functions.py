from helper import *
# or we can just recall a part of helper file...."from helper import sub"
# where the helper file will have 
# number = sub(5, 11)
# print("sub returned ", number)
# this is how we can recall a function from another file but still under the same folder


def print_and_return_number():
    print("Info - returning 123")
    return 123

number = print_and_return_number()
print("print_and_return_number returned ", number)

def sum(number1, number2):
    return number1 + number2

number = sum(5, 11)
print("sum returned ", number)
