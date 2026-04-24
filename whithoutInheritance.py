class A :
    def greet(self):
        print("Hello From A .......")
class B : 
    def callAFunction(self ,obj ):
        obj.greet()
s1 = A()
s2 = B()
s2.callAFunction(s1)
