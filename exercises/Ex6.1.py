# 6.1.
# Make a function time that converts seconds (sent as parameter) into text form of hours:minutes:seconds.
# For example, for the number 10000, the following text is returned: "02:46:40"
# Test the functionality of your program with at least five different values.

def time(x):
 hours =  int(x / 3600)
 a = x % 3600
 minutes = int(a / 60)
 seconds = a % 60

 print(str(hours)+ ":" + str(minutes) + ":" + str(seconds))
 
time(20000)

 #print(hours + ":"+ minutes + ":"+ seconds)

