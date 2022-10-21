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