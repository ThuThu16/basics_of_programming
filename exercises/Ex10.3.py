# 10.3.
# Make a program that asks the user for numbers (either an integer or a floating point number) and save the integers in a different file than the floating point numbers.
# The application should be terminated if the user does not enter an integer or a floating point number.
# Use a text editor to check the contents of the files.

try:
    text = eval(input("Enter a number: "))
    if type(text) == int:
        try:
            int_file = open("int_file.txt", "a")
            int_file.write(str(text))
            int_file.close()
            print("File Created")

        except Exception as e:
            print("Failed to read file")
            print("Error", e)

    elif type(text) == float:

        try:
            float_file = open(" float_file.txt", "a")
            float_file.write(str(text))
            float_file.close()
            print("File Created")

        except Exception as eror:
            print("Failed to read file")
            print("Error", eror)

    else:
        print("You should enter either int or float value")
except:
    print("The input  should be a number")