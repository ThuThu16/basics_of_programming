# 10.1.
# Make a program that asks the user for the last names of the people and write the names given by the user to a file (you can decide the termination condition yourself).
# Then open the file for reading and print the contents of the file line by line to the console.
# Be aware of any exceptions that may be caused by handling the file.


try:
    enter_last_name_quantity = int(input(
        "How many last names do you want to enter: "))

    names = []
    for i in range(enter_last_name_quantity):
        enter_last_name = input("Enter the last name: ")
        names.append(enter_last_name + " ")
    i += 1

    try:
        filename = "hi_name.txt"
        file = open(filename, "w")
        file.writelines(names)
    except Exception as e:
        print("Failed to write file: " + filename)
        print("Exception:" + e)

    finally:
        file.close()

    with open('hi_name.txt') as f:
        lines = f.readlines()
    for names in lines:
     print(lines)

except ValueError as e:
    print("The input  should be a number")