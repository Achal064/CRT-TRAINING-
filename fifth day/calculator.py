#Attributes, Incapsulation
class calculator:
    def sum(self,a,b):
        return a+b
    def mul(self,a,b):
        return a*b
    def sub(self,a,b):
        return a-b
    def div(self,a,b):     #exception handling
        if b !=0:
            return a/b
        return "Error: Division by zero is not allowed."
cal=calculator()

print("Addition: ",cal.sum(10,20))
print("Multiplication: ",cal.mul(10,20))
print("Subtraction: ",cal.sub(20,10))
print("Division: ",cal.div(20,10))