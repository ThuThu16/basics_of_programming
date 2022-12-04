# number1 = 100
# number2 = 0
# result = number1 / number2
# print("Result is ", result)
try:
    number1 = 100
    number2 = 0
    result = number1 / number2
    print("Result is ", result)
except ZeroDivisionError:
    print("Can't divide by zero!")

# number = int(input("Give a number: "))
# print("you entered: ", number)
try:
    number = int(input("Give a number: "))
    print("you entered: ", number)
except ValueError:
    print("Unable to convert to number")
except:
    print("Something else went wrong :(")

# numbers = [1, 2, 3, 4, 5]
# print("Last number is ", numbers[5])
try:
    numbers = [1, 2, 3, 4, 5]
    print("Last number is ", numbers[5])
except IndexError:
    print("Wrong index used in accessing list")


#Raising an exception
def safe_division(x, y):
    if y == 0:
        raise Exception("Exception from safe_division")
    return x / y

try:
    result = safe_division(100, 0)
except:
    print("safe_division raised an exception")

#If you are declaring a function but do not want to implement for now...
def someday_something_here():
    raise NotImplementedError("This function is not currently implemented")

someday_something_here()





