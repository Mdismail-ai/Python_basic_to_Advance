def add(a,b):
    return a+b
print(add(2,4))



def greet(name="Guest"):
    print("Hello", name)

greet()
greet("Ismail")




#decore functions to handle the things 

def decration2(fucn):
    def inner(a,b):
        print("*"*50)
        fucn(a,b)
        print("*"*50)
    return inner

def decration1(fucn):
    def inner(a,b):
        print("*"*50)
        print(fucn(a,b))
        print("*"*50)
    return inner
@decration2
@decration1
def add(a,b):
    return a+b
add(70,b=90)




# callin inner function smart way 
def hello():
    def helloo():
        return "hello brother I am mohammed "
    return helloo


result = hello()()     # call hello()
print(result)


#1
def outer():
    def inner():
        return "Hello from inner function"
    
    return inner   # returning function (not calling)

func = outer()   # func = inner function
print(func())    # calling inner function

#2
def outer():
    def inner():
        return "Hello from inner function"
    
    return inner   # returning function (not calling)

func = outer()   # func = inner function
print(func())    # calling inner function
