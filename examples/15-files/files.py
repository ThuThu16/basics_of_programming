filename = "files-example.txt"
file = open(filename, "w")
file.write("Creating a file with Python!")
file.close()

# trying to write a file directly to drive root will cause a PermissionError
filename = "files-example.txt"
try:
    file = open("C:\\" + filename, "w")
    # in Linux / Mac, try
    # file = open("/" + filename, "w")
    file.write("trying to write to drive root, its not going to work :(")
    file.close()
except:
    print("Failed to create file to drive root")

import os.path

# get the user home folder, create a new folder and write the file there
path = os.path.expanduser("~/files-example")
if not os.path.exists(path): os.makedirs(path)
path += "/"

file = open(path + filename, "w")
file.write("Files example, writing file to users home folder")
file.close()

#Writing lines of text in a file
filename = "multiline-text.txt"
lines = ["First line\n", "Second line\n", "Third line\n"]
try:
    file = open(path + filename, "w")
    file.writelines(lines)
except Exception as e:
    print("Failed to write file: " + filename)
    print("Exception:" + e)
finally:
    file.close()

#Reading the lines of text in a file
lines = [""]
try:
    file = open(path + filename, "r")
    lines = file.readlines()
except:
    print("Failed to read file: " + filename)
finally:
    file.close()

print(lines)

