

def time(x):
 hours =  int(x / 3600)
 a = x % 3600
 minutes = int(a / 60)
 seconds = a % 60

 print(str(hours)+ ":" + str(minutes) + ":" + str(seconds))
 
time(20000)

 #print(hours + ":"+ minutes + ":"+ seconds)

