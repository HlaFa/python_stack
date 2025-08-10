#1
def a():
    return 5
print(a())
# predict the output :5
# after run the code :5
# is prediction equal running :yes
#2
def a():
    return 5
print(a()+a())
# predict the output :10
# after run the code :10
# is prediction equal running :yes
#3
def a():
    return 5
    return 10
print(a())
# predict the output :5
# after run the code :5
# is prediction equal running :yes
#4
def a():
    return 5
    print(10)
print(a())
# predict the output :5
# after run the code :5
# is prediction equal running :yes
#5
def a():
    print(5)
x = a()
print(x)
# predict the output :5 
# after run the code :5 None
# is prediction equal running :no
#6
def a(b,c):
    print(b+c)
print(a(1,2) + a(2,3))
# predict the output :3 5 error
# after run the code :3 5 error
# is prediction equal running :yes
#7
def a(b,c):
    return str(b)+str(c)
print(a(2,5))
# predict the output :25
# after run the code :25
# is prediction equal running :yes
#8
def a():
    b = 100
    print(b)
    if b < 10:
        return 5
    else:
        return 10
    return 7
print(a())
# predict the output :100 10
# after run the code : 100 10
# is prediction equal running :yes
#9
def a(b,c):
    if b<c:
        return 7
    else:
        return 14
    return 3
print(a(2,3))
print(a(5,3))
print(a(2,3) + a(5,3))
# predict the output :7 14 21
# after run the code : 7 14 21
# is prediction equal running :yes
#10
def a(b,c):
    return b+c
    return 10
print(a(3,5))
# predict the output :8
# after run the code : 8
# is prediction equal running :yes
#11
b = 500
print(b)
def a():
    b = 300
    print(b)
print(b)
a()
print(b)
# predict the output :500 500 300 500
# after run the code :500 500 300 500 
# is prediction equal running :yes
#12
b = 500
print(b)
def a():
    b = 300
    print(b)
    return b
print(b)
a()
print(b)
# predict the output :500 500 300 500
# after run the code :500 500 300 500
# is prediction equal running :yes
#13
b = 500
print(b)
def a():
    b = 300
    print(b)
    return b
print(b)
b=a()
print(b)
# predict the output :500 500 300 300
# after run the code :500 500 300 300
# is prediction equal running :yes
#14
def a():
    print(1)
    b()
    print(2)
def b():
    print(3)
a()
# predict the output :1 3 2 
# after run the code :1 3 2
# is prediction equal running :yes
#15
def a():
    print(1)
    x = b()
    print(x)
    return 10
def b():
    print(3)
    return 5
y = a()
print(y)
# predict the output :1 5 5 10
# after run the code : 1 3 5 10
# is prediction equal running :no