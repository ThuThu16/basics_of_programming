# 3.3.
# Make a program that gives the student a grade according to the table below.
# Ask for a points on the console and print the grade.


# ask for the points
points = int(input("Insert your points: "))

# conditional to return grade 0
if points == 0 or points == 1:
    print("Grade: 0")

# conditional to return grade 1 
elif points == 2 or points == 3:
    print("Grade: 1")

# conditional to return grade 2
elif points == 4 or points == 5:
    print("Grade: 2")

# conditional to return grade 3
elif points == 6 or points == 7:
    print("Grade: 3")

# conditional to return grade 4
elif points == 8 or points == 9:
    print("Grade: 4")

# conditional to return grade 5
elif points >= 10 or points <= 12:
    print("Grade: 5")

