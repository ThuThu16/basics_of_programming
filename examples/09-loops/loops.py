 
 # declare a variable named number and initialize it to value 10
number = 10

# a while runs as long as the condition is True.
while number >= 0:
    print(number)
    number -=1


# the i can be given as any name I like.
# this will return 0 to 9.
for i in range(10):
        print("Looping in range(10):",i)

# this will return 5 to 9.
for i in range(5, 10):
        print("Looping in range(5, 10):",i)

# this will return from 0 with difference of 2 until 8
for i in range(0, 10, 2):
        print("Looping in range(0, 10, 2):",i)       

# this will print the characters one by one.
for character in "Basics of Programming Rules":
    print(character)

# declare a list of names and iterate thru with for loop
# this prints the names in line by line.
names = ["John", "Cherry", "Jack"]
for name in names:
    print(name)

# use of break(immediately jump out of loop) and continue(immediately jump in)
print("Running a while loop with break and continue")
number = 0
while True:
    number = int(input("Enter a number(0 to exit, 100 is ignored)"))
    if number == 0:
        break
    elif number == 100:
        print("Ignored")
        continue
    
    print("You entered:", number)


print("All done!")