
f = open("names.txt", "r")
names = f.readlines()

while "\n" in names:
    names.remove("\n")

names = sorted(names)

print(names)

print("File has", len(names), " names.")

names2 = names.copy()
for name in names2:
    print(name + " appeared in list", names2.count(name), " times")
    names2.remove(name)