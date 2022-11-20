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
