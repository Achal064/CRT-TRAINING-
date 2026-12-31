a = 10
b = 30
a ,b = b,a
print(a,b)
temp = a
a = b
b = temp
print(a, b)

a = a+b
b = a-b
a = a-b
print(a , b)

#function //argument== define nhi kiya ho,, parameter== define kiya ho
#TYPE 1: NO PARAMETER no RETURN
def greet():
    #pass # hold
    #a = "achal"
    #b = "tanvi"
    print("hello", a, end=" ")
    print("hello", b, end=" ")
#for i in range(5):
greet()

#TYPE 2  WITH PARAMETER AND ARGUMENT NO RETURN
def groot(name):   #parameter
    print("hello", name)
groot("achal")  #argument
groot("tanvi")

#TYPE 3 WITH PARAMETER AND RETURN
def sum(a, b):   #parameter
    total = a +b
    return total   #return value
result = sum(10,30)    #argument
print(result)

#TYPE4 WITH NO PARAMEter BUT RETURN
def sum():
    mangoe = 5
    return mangoe
value = sum()
print(value + 2)