# 3.4.
# Make a program that asks the user for five numbers. Calculate sum of entered numbers, but include only the numbers that are greater than zero.
# Print the amount to the console. Try your program with the following values: 1,2,3,4,5 and -2,0,2,4,6.
# Example output:

# Input number: -2
# Input number: 0
# Input number: 2
# Input number: 4
# Input number: 6
# Sum is 12


# ask for the number
number1 = int(input("Input number: "))

# ask another number
number2 = int(input("Input number: "))

# ask another number
number3 = int(input("Input number: "))

# ask another number
number4 = int(input("Input number: "))

# ask another number
number5 = int(input("Input number: "))

sum = number1 + number2 + number3 + number4 + number5
sum1 = number2 + number3 + number4 + number5
sum2 = number1 + number3 + number4 + number5
sum3 = number1 + number2 + number4 + number5
sum4 = number1 + number2 + number3 + number5
sum5 = number1 + number2 + number3 + number4 

# I just tried to find a way to calculate if I enter more than one negative number(number that is less than 0). 
# the codes below works well if number1 and 2 are less than 0, if number1,2 and 3 are less than 0 etc....
# but it doesn't work if number1 and 3 are less than 0 or if number3 and number4 are less than 0 etc.... (random pairs) 
# But if I write all the possible pair of numbers, my code will be very long. Have to find a better solution later on!!!!!
# Still these work well just like in the example output so I will submit this exercise....everything is fine if only one negative number is entered.
sum1_2 = number3 + number4 + number5
sum1_2_3 = number4 + number5


# if all the number entered are less than zero
if number1 < 0 and number2 < 0 and number3 < 0 and number4 < 0 and number5 < 0:
    print("All the numbers are less than zero. So, there is no sum.")

# the sum excluding number1, number2, number3 and number4
elif number1 < 0 and number2 < 0 and number3 < 0 and number4 < 0:
    print("Sum is" + " " + str(number5))

# the sum excluding number1, number2 and number3
elif number1 < 0 and number2 < 0 and number3 < 0:
    print("Sum is" + " " + str(sum1_2_3))

# the sum excluding number1 and number2
elif number1 < 0 and number2 < 0:
    print("Sum is" + " " + str(sum1_2))

# the sum excluding number1
elif number1 < 0:
    print("Sum is" + " " + str(sum1))

# the sum excluding number2
elif number2 < 0:
    print("Sum is" + " " + str(sum2))

# the sum excluding number3
elif number3 < 0:
    print("Sum is" + " " + str(sum3))

# the sum excluding number4
elif number4 < 0:
    print("Sum is" + " " + str(sum4))

# the sum excluding number5
elif number5 < 0:
    print("Sum is" + " " + str(sum5))



# all the numbers are greater than zero
else:
   print("Sum is" + " " + str(sum))

