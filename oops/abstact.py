#abstarcte methode 

from abc import ABC , abstractmethod

class car(ABC):
    @abstractmethod
    def sound(self):
        pass
class bike(car):
    def sound(self):
        print("I am Abstarct Methode brother .......")
s1 = bike()
s1.sound()



#constactor 
class Animal:
    def __init__(self , name , age ):
        self.name = name
        self.age = age

s2 = Animal("Ismail", 21)
print(s2.name,s2.age, sep="  ")

s3 = Animal("Abedh", 20)
print(s3.name,s3.age, sep="  ")


