#multiple function and variable ko ek sath organize krne ke liye class ka use krte h CLASS
#CLASS he to OBJECT bnega  class->Blue print

class sipna:
    #jha sare Variables rhte he==>data/feilds/attributes/Properties//State
    course ="python"
    fees = 3500
    class_id = 1001
    status = True

    #jaha sare functions rhte he==>methods->member fun/behaviour/Actions
    def sipna():      #constructor== special member fun,,object create kr//bydefault rhta he
        pass
    def button(self):
        #status = ~status
        self.status = not self.status
        print(self.status)
    
    
#object me pura class ayega,, multiple object bna skte he
c1 = sipna()    #class ke nam ka method/constuctor
c2 = sipna() 
print(c1.course)
#print(c1.button())
print(c2.status)


class student:
    name ="Achal"
    roolN = 67
    course = "python"
    def roll(self):
        roolN = roolN +1
        print(roolN)

    def sub(self):
        print(self.course)

s1 = student()
s2 = student()
print(s1)
print(s2)
print(s1.name)
print(s1.roolN)
print(s1.name , s1.roolN, s1.course)
del s2
print(s1.sub())