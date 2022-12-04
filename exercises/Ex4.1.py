# 4.1.
# Make a program that asks the user for the first and last name. Print the first letter of the user's first name as many times as there are letters in the first name. Then print the user's last name in reverse order.
# For example, if the user gives the first name 'Cherry' and the surname 'Kernell' the output would be:
# Example output:

# Enter first name: Cherry
# Enter last name: Kernell
# CCCCCC llenreK


firstname = input("Enter first name:")

for i in range(0, 1):
    first_char = firstname[i]

def my_function(x):
    return x * len(firstname)
Y = my_function(first_char)

lastname = input("Enter last name:")
fullname = [Y+ " " +lastname[::-1]]
for character in fullname:
    print(character)
    
