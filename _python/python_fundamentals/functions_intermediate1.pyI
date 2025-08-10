import random
def randInt(min=0, max=100):
    if max<0:
        print("Warning the value of max is negative : return 0")
        return 0
    if min<0:
        print("Warning the value of min is negative : reset min to 0")
        min=0
    if max<min:
        print("Warning the value of min is greater than max : Swaping values")
        min,max=max,min
    num = random.random() * (max-min)+min
    return round(num)
print(randInt())             # should print a random integer between 0 to 100
print(randInt(max=50))         # should print a random integer between 0 to 50
print(randInt(min=50))         # should print a random integer between 50 to 100
print(randInt(min=50, max=500))    # should print a random integer between 50 and 500
print(randInt(max=-100))           # should return 0
print(randInt(min=-10))            # should reset min to 0 
print(randInt(min=200, max=100))   # should swaping values


