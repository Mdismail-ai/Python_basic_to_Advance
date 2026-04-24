#insatantn funtions  refer to current object 
class Anaimal:
    def greet(self):
        return "Hello World 1"
s1 = Anaimal()
print(s1.greet())


# class function refersto class
class Anaimal1: 
    @classmethod
    def greet(cls):
        return "Hello World 2 " 

print(Anaimal1.greet())


#static fucntions utility function we as  the helper fucntion
class Anaimal2: 
    @staticmethod
    def greet():
        return "Hello World 3 " 

print(Anaimal2.greet())




