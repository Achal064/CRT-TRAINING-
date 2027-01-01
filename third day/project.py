def largest(a,b,c):
    if a >=b and a >=c:
        return a
    elif b>=c and b>=a:
        return b
    else:
        return c
   # pass
   # return largest
result = largest(1000, 313, 65)
print("bada number konsa he", result)

def goolu(num):
    total = 0
    while (num>0):
        digit = num % 10   #-> 5,4,3,2,1
        total = total + digit  #-> 5,9,12,14,15
        num = num // 10 #-> 1234, 123,12,1,0  
    return total

print(goolu(123450))


def goolu(num):
    total = 0
    for i in str(num):  # str() integer madhe convert krte
        total = total + int(i)
    return total
print(goolu(12345))


#factorial
def factorial(num):
    fact = 1
    while num > 0:
        fact = fact * num  #5,20,60,120,120
        num = num -1   #4,3,2,1,
    return fact
print(factorial(5))

def factorial(num):
    fact = 1
    for i in range(1, num):
    #for _ in range(0,num,1):
    #for i in range(1, num+1, 1):    
        fact= fact*num
        num = num-1
    return fact
print(factorial(5))


#without loop //recursion ==khudko call krta he
def victoor(unoo):
    fact=1
    if unoo > 1:
        fact =unoo * victoor(unoo-1)
    return fact
print(victoor(5))

def victoor(unoo):
    if unoo == 1 or unoo == 0:
        return 1
    return unoo * victoor(unoo-1) 

print(victoor(0))
