#triangle
def star(n):
    for i in range(n):
        print("*"*i)
star(8)  

#reverse triangle
def star(n):
    for i in range(n,0,-1):
        print("*"*i)
star(8)


#traingle with spaces
def star(n):
    for i in range(n):
        for j in range(i):
            print("*", end=" ")
        print(end="\n")
star(8)


#reverse triangle with spaces
def star(n):
    for i in range(n,0,-1):
        for j in range(i):
            print("*", end=" ")
        print(end="\n")
star(8)

#square
def square(n):
    for i in range(n):
        for j in range(n):
            print("*", end=" ")
        print(end="\n")
square(4)  


#airoplane
def star(n):
    for i in range(n):
        for j in range(i):
            print("*", end=" ")
        print(end="\n")
    for i in range(n,0,-1):
        for j in range(i):
            print("*", end=" ")
        print(end="\n")
star(8)

def star(n):
    for i in range(n):
        for j in range(n-1):
            print(" ", end=" ")
        for k in range(i):
            print("*", end=" ")
        print(end="\n")
star(8)


#mirror image of triange
def star(n):
    for i in range(n):
        for j in range(n-i):
            print(" ", end=" ")
        for k in range(i):
            print("*", end=" ")
        print(end="\n")
star(8)



#mirror image of triangle with numbers
def star(n):
    for i in range(n):
        for j in range(n-i):
            print(" ", end=" ")
        for k in range(i):
            print(i, end=" ")
        print(end="\n")
star(8)

def star(n):
    for i in range(n):
        for j in range(n):
            print(" ", end=" ")
        for k in range(n-1):
            print(i, end=" ")
        print(end="\n")
star(8)


def star(n):
    for i in range(n):
        for j in range(n):
            print(" ", end=" ")
        for k in range(j):
            print(i, end=" ")
        print(end="\n")
star(8)


def star(n):
    for i in range(n):
        for j in range(n):
            print("", end=" ")
        for k in range(n-1):
            print(i, end=" ")
        print(end="\n")
star(8)

#frame
def star(n):
    for i in range(n):
        for j in range(n):
            if i == 0 or i == n-1 or j == 0 or j == n-1:
                print("*", end=" ")
            else:
                print(" ", end=" ")
        print()
star(8)

#parimid
def star(n):
    for i in range(1, n+1):
        print(" "*(n-i)+ "* "*i)
star(5)

#parimid
def star(n):
    for i in range(1, n+1):
        for j in range(n-i):
            print("", end=" ")
        for k in range(i):
            print("*", end=" ")
        print(end="\n")
star(8)

