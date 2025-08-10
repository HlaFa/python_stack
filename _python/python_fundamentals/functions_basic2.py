#Countdown
def countdown(num):
    result=[]
    for i in range(num,-1,-1):
        result.append(i)
    return result
print(countdown(5))    
#Print and Return 
def print_and_return(list):
   print(list[0])
   return list[1]
print(print_and_return([4,2]))
#First Plus Length 
def first_plus_length(list):
    result=list[0]+len(list)
    return result
print(first_plus_length([1,2,3,4,5]))    
#Values Greater than Second
def values_greater_than_second(list):
    if len(list) <2:
        return False
    secondValue=list[1]
    newList=[]
    for value in list:
        if value > secondValue:
            newList.append(value)
    print(len(newList))        
    return newList                
print(values_greater_than_second([5,2,3,2,1,4]))
print(values_greater_than_second([3]))
#his Length, That Value
def length_and_value(size,value):
    list=[]
    for i in range(size):
        list.append(value)
    return list    
print(length_and_value(4,7)) 
print(length_and_value(6,2)) 
