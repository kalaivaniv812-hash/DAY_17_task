from abc import ABC,abstractmethod

class union(ABC):
    

    @abstractmethod
    def deposite(self):
        pass
    @abstractmethod
    def withdraw(self):
        pass

class sbi(union):

    def deposite(self):
        print("min 200")

    def withdraw(self):
        print("mix 500")

class iob(sbi):

    def deposite(self):
        print("min 5000")

    def withdraw(self):
        print("mix 1000")

class xbank(iob):

    def deposite(self):
        print("min 0")

    def withdraw(self):
        print("100")



s1=sbi()
i1=iob()
x1=xbank()



s1.deposite()
s1.withdraw()

i1.deposite()
i1.withdraw()

x1.deposite()
x1.withdraw()

