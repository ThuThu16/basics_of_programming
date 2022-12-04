# 7.2.
# Declare a class Cat. Implement two properties, name and color, and a function meow. Declare two Cat objects with following information:

# name: Kit, color: black  
# name: Kat, color: white


# When Cat meows, it sais Meoooooow! (print that to the console in meow function).
# Print Cat objects info to the console and make them meow:
# Example output:

# Kit, Color: black
# Kat, Color: white
# Kit says: Meoooooow!
# Kat says: Meoooooow!

class Cat:
    name = ""
    color = ""

class Cat:
   def __init__(meow, name = "", color = ""):
        meow.name = name
        meow.color = color

   def __str__(meow):
      return "name: " + meow.name + "," + " scolor: " + meow.color
name = ""
color = ""

cat1 = Cat("Kit", "black")
cat2 = Cat("Kat", "white")
print(cat1)
print(cat2)
print("Kit says: Meoooooow!")
print("Kit says: Meoooooow!")
