Number = int(input("How many sets of lottery numbers to generate: "))

import random

def lottery():
        x = random.sample(range(1,40),7)
        print(x)
for i in range(Number):
       lottery()