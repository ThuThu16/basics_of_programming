# 4.2.
# Make a function lottery(), which draws the 7 random numbers of the lottery line in range 1-40. Verify that one lottery line does not include same number multiple times. Ask user how many lottery number sets to generate and print them to the console.
# To generate random numbers, use Pythons random module, see more: https://www.w3schools.com/python/gloss_python_random_number.asp
# Example output:

#  How many sets of lottery numbers to generate: 3
#  2,7,12,19,27,33,38
#  3,8,13,29,28,35,39
#  4,9,14,21,29,37,40

Number = int(input("How many sets of lottery numbers to generate: "))

import random

def lottery():
        x = random.sample(range(1,40),7)
        print(x)
for i in range(Number):
       lottery()