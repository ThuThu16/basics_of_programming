# 9.3.
# Check out the TypeError exception in this document:
# https://docs.python.org/3/library/exceptions.html
# Implement the function isthiszero(num). 
# The function accepts one parameter. The function returns true if the parameter value is zero. The function returns false if the parameter is a number but not zero. The function raises the TypeError exception if the parameter is not a number. Try calling functions with different values from the program. For the calling program, use try-except. What do you notice? Answers to the beginning of the task as comments.


def isthiszero(number):

    if number == 0:
        print("True")
    else:
        print("False")


try:
    number = int(input("Checking if a number is zero or not:"))
    if type(number) == int:

        isthiszero(number)
except ValueError as e:
    print("You should enter a number")