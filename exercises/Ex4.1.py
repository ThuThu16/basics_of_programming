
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
    
