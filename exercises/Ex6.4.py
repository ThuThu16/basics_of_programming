# 6.4.
# Five judges are used in the ski jumping.
# Write a program that asks for rating points for one jump and prints the sum of the style points with the minimum and maximum style points deducted from the sum.

points = []

judge1 = int(input("Give points from judge 1: "))
points.append(judge1)
judge2 = int(input("Give points from judge 2: "))
points.append(judge2)
judge3 = int(input("Give points from judge 3: "))
points.append(judge3)
judge4 = int(input("Give points from judge 4: "))
points.append(judge4)
judge5 = int(input("Give points from judge 5: "))
points.append(judge5)

a = max(points) + min(points)
b = sum(points) - a
print("Total points are:" + str(b))

