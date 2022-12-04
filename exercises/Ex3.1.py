# 3.1.
# Make a program that asks the user his/her age.

# if the age is less than 13 years, print "child"
# if the age is 13-19 years, print "teen"
# if it is 20-65 years old, print "adult"
# otherwise print "senior".


age = int(input("Enter your age: "))

if age < 13:
    print("child")
elif age >= 13 and age <= 19:
    print("teen")
elif age >= 20 and age <= 65:
    print("adult")
else:
    print("senior")