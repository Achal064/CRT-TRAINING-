'''for i in range(1,6):
    print(i, end=" ")

i = 1
while i<=4:
    print(i, end="")
    i+=1
else:
    print("completed")

for i in range(1,4):
    for j in range(1,3):
        print("*",end="")
        print()

for i in range(1,5):
    if i == 3:
        break
    else:
        print("completed")
 print("end")

choice = 2
match choicw:
    case 1:
        print("java")
    case 2:
        print("python")
    case 3:
        print("c++")
    case _:
        print("invalide choice")'''

a = ("ac", "cse", 90)
name, branch, year= a
print(branch, year)

a = {10 ,2, 30,40}
b = {30,40,50,60}
print(a.intersection(b))

a = {"an": "acg", "branch":"csf","cfgo":52}
print(a.get("age",20))

a = 7
b= 2
reul= a+b*3**2//4
print(reul)