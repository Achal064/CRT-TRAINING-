class Doom:
    height = 156
    weight = 56.5
    colour = "green"

    def display(self):
        print("doom ki height: ", self.height)
        print("doom ka weight: ", self.weight)
        print("doom ka colour: ", self.colour)

d1 = Doom()
d2 = Doom()
print(d1.colour)
d2.colour = "red"
d2.weight = 60
d2.height = 160
print(d2.display())
print(d1.display()) 