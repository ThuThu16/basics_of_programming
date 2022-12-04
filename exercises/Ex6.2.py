# 

def celToFah (x):
#The formula for the conversion of Celsius to Fahrenheit is
# F = (C x 9/5)+32
    a = x * (9/5)
    Fah = a + 32
    print("In Fahrenheit:" + str(round(Fah,1)))
celToFah(int(input("Enter the temperature in Celsius:")))

def fahToCel (y):
#The formula for the conversion of Fahrenheit to Celsius is 
# C = (F-32) x 5/9
    b = y - 32
    Cel = b * (5/9)
    print("In Celsius:" + str(round(Cel,1)))
fahToCel(int(input("Enter the temperature in Fahrenheit:")))