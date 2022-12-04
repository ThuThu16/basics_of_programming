# 7.1.
# Declare a class Human. Class has two properties, name and age. Implement Human-class:
# Constructor initializes Human-object name and age thru its parameters.
# Override Human class str function to print object information.
# Declare two Human class objects. Initialize them with data that produces the example output:
# Example output:

# Name: Adam, Age: 18  
# Name: Eva, Age: 18  

class Human:
    name = ""
    age = 0

    def __str__(self):
        return "Name: " + self.name + "," + " " + "Age: " + str(self.age)
    name = ""
    age = 0

adam = Human()
adam.name = "Adam"
adam.age = 18

eva = Human()
eva.name = "Eva"
eva.age = "18"

print(adam)
print(eva)