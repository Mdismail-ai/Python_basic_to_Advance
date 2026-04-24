# def sqare(a):
#     return a*a 

fun = lambda  a : a* a 

result = fun(3)
print(result)

# def add(a,b):
#     return a+b 

fuctions = lambda a , b : a +b 
reult1 = fuctions(30,70)
print(reult1)

# functuion_name =  lambda parameter : work 



#higer order fucntion 
sqare = lambda  a : a* a 
add = lambda a , b : a +b 

def opration(fucn , value):
    return fucn(value)
result10 =  opration(sqare , 10)
print(result10)

# java code 
# public String hello(){
#     return "hello brother how are you am fine ";
# }