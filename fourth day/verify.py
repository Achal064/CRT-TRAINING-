x = 10
x = "20"
print(type(x).__name__,x)

print(int(7.9), float(3))

print(True+4,False*9)

x = 9
print(type(x/2).__name__,x/2)

print(8 +12 // 4*2)

print(17//5, -17//5)

print(-17%5, 17%-5)

x = 7
x *= 2+3
print(x)

a = b= 4
a +=3
print(a,b)

x = 5
result = x>10 and (10/0>1)
print(x,result)

x = 7
print(3<x<10)

values = [0,'',[],'0']
print([bool(v) for v in values])

#Bitwise operator 00=0,11=1
print(12 & 10)  #1100 1010 =1000
print(12 | 10)  #1100 1010 =1110
print(12 ^ 10)  #xor opr same values ko 0 and alg values ko 1  //0110

print(~5)  # 2's complement -6

print(20>>2, 6<<2)  #shifting [>> , ][<<,]

print(list(range(2,9,3)))

x = 3
total = 0
while x> 0:
    total += x
    x -= 1
print(total)

for i in range(1,6):
    if i == 4:
        break
    print(i, end=' ')

total = 0
for i in range(1,5):
    if i == 3:
        continue
    total += i
print(total)

a = "code"
a[0]= "C"
print(a)

a = "banana"
print(a.count("a"), a.find("na"))
print(a.count("a"), a.find("b"))  #find for position
print(a.count("na"), a.find("a"))

a = [2,4,6]
a.append(8)
a.pop(1)    #remove krta he
print(a)

a = [1,2]
b = a
b.append(3)
print(a)

a = [1,2]
b = a.copy()
b.append(3)
print(a,b)

a = [10,20,30,40]
b = a[1:3]
b[0] = 99
print(a,b)

row = [0,0]
grid = [row,row]
grid[0][1]= 7
print(grid)

def greet():
    print("hi")
result = greet()
print(result)


count = 0
for i in range(1,4):
    for j in range(1,3):
        count += 1
print(count)

total = 0
for n in [2,5,8,3]:
    if n % 2 == 0:
        total += n  
print(total)

nums = [1,2,3,4,5]
result = [n*n for n in nums if n % 2 == 1]
print(result)

d = {"a":2, "b":3}
d["a"] += d["b"]
d["c"] = len(d)
print(d)

a,b=9,3
print(a>5 and b<2 or a== 9)

nums = [4,1,7,2]
nums.sort()
#nums.sort(reverse=True)
print(nums[-1])

x =5 
def change():
    global x
    x += 2
change()
print(x)

def change():
    x = 5 
    #global x
    x += 2
change()
print(x)

x =5 
def change():
    #global x
    x += 2
change()
print(x)

result = 1
for i in range(1,4):
    result *= i
print(result)