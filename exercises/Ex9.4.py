# 9.4.
# Make a collection with 5 strings.
# Ask the user index where in the table the user wants to enter new text.
# Ask the user for the new text and put it in a table in the index provided by the user.
# Print the contents of the table.
# Repair the program so that it does not crash if the user enters an index that is outside the table.
# Tell the user if the index is not valid and ask to enter it again.

list = [None] * 5

i = 0
for i in range(5):

    try:
        question1 = int(
            input("Enter the index number where you want to add the text: "))

        if question1 > 5:
            print("The index number should be less than 5")
        else:
            question2 = (input("Enter the text you want to add: "))
            list[question1] = question2
    except ValueError as e:
        print("The index should be a number")
i += 1

for i in range(len(list)):
    print(list[i])
i += 1