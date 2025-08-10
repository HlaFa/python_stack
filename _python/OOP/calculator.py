class Calculator:
    def add(self, a, b):
        self.checkNumber(a,b)
        return a+b
    def subtract(self, a, b):
        self.checkNumber(a,b)
        return a-b 
    def multiply(self, a, b):
        self.checkNumber(a,b)
        return a*b
    def divide(self, a, b):
        self.checkNumber(a,b)
        if b == 0 :
            raise ZeroDivisionError("cant division by 0")
        return a/b
    def checkNumber(self,a,b):
        for value in (a,b):
            if not isinstance(value, (int, float)):
                raise TypeError("only number values allowed")    
            
c1=Calculator()    
print(c1.add(2,4))
print(c1.subtract(2,4))
print(c1.multiply(2,4))
print(c1.divide(2,1))
print(c1.multiply(2.5,4))
# print(c1.add(2,"5"))
# print(c1.divide(2,0))


