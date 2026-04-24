class Animals :
    def sound(self):
        return "I am sound "
class Anaimal_1(Animals) :
        pass
s1 = Anaimal_1()
print(s1.sound())



class Animal:
    def sound1(self):
        return "Some generic sound"
    def sound2(self):
        return "Meow"
    def sound3(self):
        return "Bark"

class Dog(Animal):
    pass

class Cat(Animal):
    pass

print(Dog().sound1())
print(Cat().sound2())