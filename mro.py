class A :
    def sound():
        print("hello")
class B :
    def sound():
        print("hello")
class C :
    def sound():
        print("hello")
class X(A,B) :
    def sound():
        print("hello")
class Y(B,C) :
    def sound():
        print("hello")
class P(A,B,C) :
    def sound():
        print("hello")
print(X.mro())
print(Y.mro())
print(P.mro())
