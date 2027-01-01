'''
def name(text):
    count = 0
    for i in text:
        if i in 'aeiouAEIOU':
            count += 1
        
    return count
result = name("Achal Shende")
print(result)'''

'''
#reverse
a = "123456789"
reverse = 0
while a >0:
    digit = a % 10
    reverse = reverse *10 + digit
    a = a // 10
print(reverse)'''



#fibonacci series
n = int(input())
num1 = 0
num2 = 1
for i in range(n):
    num3 = num1 +num2
    num1 = num2
    num2 = num3
    
    print(num3, end= " ")
