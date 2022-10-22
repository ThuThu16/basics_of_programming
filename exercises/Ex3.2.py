# ask for the first integer
integer = int(input("Input integer: "))

# ask another integer
integer2 = int(input("Input another integer: "))

# ask one more integer
integer3 = int(input("One more: "))

# conditional for integer
if integer > integer2 and integer > integer2:
    print("Max value: " + " " + str(integer))

# conditional for integer2
elif integer2 > integer and integer2 > integer3:
    print("Max value: " + " " + str(integer2))

# conditional for integer3
elif integer3 > integer and integer3 > integer2:
    print("Max value: " + " " + str(integer3))   