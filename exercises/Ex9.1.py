# 9.1.
# Make a program where you try to change a value in the list that does not exist. 
# Start with a list of four elements and then try to change the fifth element. 
# Check what kind of exception you get.
# Repair the program so that it does not crash.

Students = []
i = 0

Students.append("Alibaba")
Students.append("Bella")
Students.append("Charlie")
Students.append("Deniel")

print(Students)

try:
    Students[4] = "Elisa"
    print(Students)
except IndexError:
    print("The desired element you want to change is out of the list range.")