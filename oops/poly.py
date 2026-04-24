# not supported by pythone only in java 

# class cal:
#       def add(self,a,b):
#           return a+b 
#       def add(self,a,b,c):
#           return a+b+c


# s1 = cal()


# print(s1.add(2,5))




class Animal1: 
    def sound(self):
        return " Am at Parent"
class Animal2(Animal1): 
    def sound(self):
        return " Am at 1 Child "
class Animal3(Animal1): 
    def sound(self):
        return " Am at 2 Child "

print(Animal3().sound())
print(Animal2().sound())
print(Animal1().sound())

# def add(a,b):
#     return a+b 
# def add(a,b,c):
#     return a+b+c