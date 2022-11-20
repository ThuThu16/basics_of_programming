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