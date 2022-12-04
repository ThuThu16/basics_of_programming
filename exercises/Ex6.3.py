# 6.3.
# Make a program that asks for the names of the students until the user provides a blank input. 
# The program then tells you how many names were given and displays them in a single line separated by commas.
# NOTE: You may need to peek ahead to 'Collections' lesson and check out how to use list to make this work.

name = []
i = 0

name_of_student = input("Enter student name:")
while name_of_student != "":
    name.append(name_of_student)
    name_of_student = input("Enter student name:")
print("Student count:" + str(len(name)))

print(name)
