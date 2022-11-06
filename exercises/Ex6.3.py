name = []
i = 0

name_of_student = input("Enter student name:")
while name_of_student != "":
    name.append(name_of_student)
    name_of_student = input("Enter student name:")
print("Student count:" + str(len(name)))

print(name)
