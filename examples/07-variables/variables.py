
number = 5
account_balance = 110.54

print(number)
print(account_balance)

number = 55
number2 = number + 2

# shorter way to write number2 = number2 + 100
number2 += 100
#value of number2 is now 57
print("number2 is", number2)

print("Type of the variable 'number' is", type(number))
print("Type of the variable 'account_balance' is", type(account_balance))

# strings
first_name = "Thin Thu Thu"
last_name = "Thaw"

full_name = first_name + " " + last_name
print(full_name)

age = 18
full_name = "First name: {}. Last name: {}. Age: {}".format(first_name,last_name,age)
print(full_name)

text = "ABC"
a = text[0]
b = text[1]
c = text[2]
print("Second character is " + b)


print("Text length is "+ str(len(text)) + " characters.")

text2 = "ABD"

if text == text2:
    print("Texts are identical.")
else:
    print("Texts are not identical.")

# read text from the console
line = input("Enter a line of text: ")
print("You entered " + line)

# read a number from user
number = int(input("Enter a number: "))
print("Number is", number)

