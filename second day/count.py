
from re import match


def gootu(a):
    count = 0
    while a > 0:
        #a = a % 10
        count += 1
        a = a // 10
    return count
print(gootu(2364545))

##MATCH CASE  
def bijlivibhag(otp):
    match otp:
        case 1:
            vibhag = "apatkalin"
        case 2:
            vibhag = "chori-chapari"
        case 3:
            vibhag = "takrar"
        case 4:
            vibhag = "bijli"
        case _:
            vibhag = "fir se correct otp do"
    return vibhag
print(bijlivibhag(3))


#MATCH CASE WITH NO PARAMETER AND INPUT FUNCTION
def bijlivibhag():  
    otp = int(input("kya samasya he: "))  
    match otp:
        case 1:
            vibhag = "apatkalin"
            choksi = input("agr individual issue he to 'A' press kro vrna mohalle ke liye 'B':")
            #vibhag = "individual issue" if choksi == "A" else "mohalle ka issue"
            vibhag = "individual issue" if choksi.upper()=='A' else "mohalle ka issue"
            if choksi.upper() == 'A':
                vibhag = "individual issue"
            elif choksi.upper() == 'B':
                vibhag = "mohalle ka issue"
            else:
                vibhag = "fir se correct otp do-3"
                bijlivibhag()

        case 2:
            vibhag = "chori-chapari"
        case 3:
            vibhag = "takrar"
        case 4:
            vibhag = "bijli"
        case _:
            print("fir se correct otp do-1")
            #vibhag = "fir se correct otp do-2"
            bijlivibhag()
    return vibhag
print(bijlivibhag())


'''#KHUDSE KIYA 
def collge(student):
    match student:
        case 1:
            name = "Achal"
        case 2:
            name = "Tanvi"
        case 3:
            name = "Sojwal"
        case 4:
            name = "parinika"
        case _:
            name = "nhi he ye yaha pe"
    return name
print(collge(7))
'''

'''#MATCH CASE WITH PARAMETER AND RETURN FUNCTION
def bijlivibhag(otp):
    vibhag = "invalide issue" if otp == "a" else "pure mohalle ka problem"
    return vibhag
print(bijlivibhag("b"))'''