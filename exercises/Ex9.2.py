# 9.2

# Make a program to try to read all the files on the root of the hard disk C on a Windows machine (on macOS/Linux/Unix machines try to read the user's root directory). View files on the console.

import os

import pathlib

path = "C://"
for i in os.listdir(path):
    if pathlib.Path(path + i).is_dir() is not True:
        print(i)


# Then try adding the file 'ayho.txt' to the root of C (on macOS/Linux/Unix to the user's root directory).
# What happened? Repair

try:

    completeName = 'C://' + "ayho.txt"
    file1 = open(completeName, "w")
    toFile = input("Write what you want into the file")
    file1.write(toFile)
    file1.close()


except:
    print("Permission denied: Couldn't create ayho file")


# Bonus Question:
# With what permissions could you add files on macOS/Linux/Unix machines to the root directory? Reply as a comment to the source code.

# ANSWER
# We can add or create a file in the root directory with w- write permission.