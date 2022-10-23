
firstname = input("Enter first name:")
first_char = ""

len(firstname)
for i in range(0, 1, len(firstname)):
    first_char = first_char + firstname[i]
for i in range(len(firstname)):
    first_char = first_char[i]
lastname = input("Enter last name:")


fullname = [first_char+ " " +lastname[::-1]]
for character in fullname:
    print(character)
    
