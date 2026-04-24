#higher order funtion 
def greet():
    return "hello I am fine Whats about you "
def fuctions(fun):
    return fun()
print(fuctions(greet))


#FUNCTION AND VALUES 
def sqare(a):
    return a*a

def cube(a):
    return a*a*a
def opration(opration , value):
    return opration(value)

print(opration(sqare,4))


# decroe fucnctions 

def decore(fucn):
    def wrap():
        print("before the fucntion ")
        result = fucn()
        print(result)
        print("After the fucntion ")
        return result
    return wrap
@decore   
def  greet():
    '''This is for greet '''
    return "Hello Bro I am Mohammed "

greet()
print(greet.__doc__)

# file: test.py

print(__name__)



   