class A :
    def __init__(self, name , price ):
        self.name = name 
        self.price = price
    def __add__(self, other):
        return self.price+other.price
s1 = A("NoteBook", 200)
s2 = A("pen",400)
print(s1+s2)
        
# oprator ovverloads 


class B :
    def add(self , *a):
        sum = 0 
        for i in a:
            sum +=i 
        return sum
        
        
s3 = B()
list = [1,21,3,4314,12,5,12,5,14]
print(s3.add(*list))

        
        