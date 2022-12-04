# 2.3.
# Declare a variable which is used to store bank account balance in euro (start balance of 2000 €).
#  Print current balance into the console. Ask from user how many euro will be added to the balance. 
#  Then ask how many cents are added to the balance.
#  Print the balance after user requested changes are made.

number = 5
account_balance = 2000 

print("Type of the variable 'number' is", type(number))
print("Bank account balance:" + " " + str(account_balance) + " " +"€")

euros = int(input("How many euros will be added to the balance? : "))

def my_function(x):
    return x / 100
cents = my_function(int(input("How many cents will be added to the balance? : ")))


total_balance = account_balance + euros + cents
print("Bank account balance: " + " " + str(total_balance) + "€")  