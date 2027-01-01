#fibonacci series
n = int(input())    
num1 = 0             
num2 = 1
for i in range(n):    
    num3 = num1 +num2
    num1 = num2
    num2 = num3
                         
    print(num3, end= " ")

print("-----------------------------------------------------")

#fibonacci series
def fibonacci(n):
    num1, num2 = 0, 1
    for i in range(n):
        num3 = num1 + num2
        num1 = num2
        num2 = num3
fibonacci(10)


#recursion
def fibo(n):
    #a,b=0,1
    if n < 2:
        return n
   
    return fibo(n-1) + fibo(n-2)
n = 10
for i in range(n):
    print(fibo(i), end= " ")