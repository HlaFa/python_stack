# Biggie Size 
def  biggie_size(list):
    for i in range(len(list)):
        if(list[i]>0):
            list[i]="big"
    return list            
lst=biggie_size([-1, 3, 5, -5])
print(lst)
# Count Positives
def  count_positives(list):
    count=0
    for i in range(len(list)):
        if(list[i]>0):
            count+=1
    list[-1]= count
    return list
lst=count_positives([-1,1,1,1])
print(lst)
lst2=count_positives([1,6,-4,-2,-7,-2]) 
print(lst2)
# Sum Total
def sum_total(list):
    sum=0
    for i in range(len(list)):
        sum+=list[i]
    return sum
lst=sum_total([1,2,3,4])
print(lst)
lst2=sum_total([6,3,-2]) 
print(lst2)
# Average 
def average(list):
    sum=0
    for i in range(len(list)):
        sum+=list[i]
    average=sum/len(list)   
    return average
lst=average([1,2,3,4])
print(lst)
# Length 
def length(list):
    lenList=0
    for i in range(len(list)):
        lenList+=1
    return lenList
lst=length([37,2,1,-9])
print(lst)
lst2=length([])
print(lst2)
# Minimum
def  minimum(list):
    if(len(list)==0):
        return False
    min=list[0]
    for i in list:
        if(min>i):
            min=i
    return min        
lst =minimum([37,2,1,-9]) 
print(lst)
lst2 =minimum([]) 
print(lst2)
# Maximum 
def maximum(list):
    if(len(list)==0):
        return False
    max=list[0]
    for i in list:
        if(i>max):
            max=i
    return max  
lst =maximum([37,2,1,-9]) 
print(lst)
lst2 =maximum([]) 
print(lst2)    
# Ultimate Analysis
def ultimate_analysis(list):
    if(len(list)==0):
        return False
    dict={
        "sumtotal":sum_total(list),
        "average":average(list),
        "minimum":minimum(list),
        "maximum":maximum(list),
        "length":length(list)
    }
    return dict
lst =ultimate_analysis([37,2,1,-9]) 
print(lst)
lst2 =ultimate_analysis([]) 
print(lst2) 
# Reverse List
def  reverse_list(list):
    left=0
    right=len(list)-1
    while(left<right):
        list[left],list[right]=list[right],list[left]
        left +=1
        right -=1
    return list
lst=reverse_list([37,2,1,-9]) 
print(lst)