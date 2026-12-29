


class animal :
    def drawcircle(self):
        print("it an lion")


    def drawsquar(self):
        print("it is dog")



class bird(animal):

    def drawcirle(self):
        print("it's a parrot")
    def drawsquar(self):
        print("it's owl")

class human(bird):
    def drawcirle(self):
        print("bivin")

    def drawsquar(self):
        print("ramu")


class seaanimal(human):
    def drawcirle(self):
        print("shark")

    def drawsquar(self):
        print("jellyfish")
        



a1=animal()
b1=bird()
h1=human()
s1=seaanimal()



a1.drawcircle()
a1.drawsquar()
b1.drawcircle()
b1.drawsquar()
h1.drawcircle()
h1.drawsquar()
s1.drawcircle()
s1.drawsquar()



