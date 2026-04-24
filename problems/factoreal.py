
# factorieal 
a = int(input("Enter number : "))
fact = 1
for i in range(1, a+1 ):
    fact*=i
print(fact)


# factoreal using functions 
def fact(a):
    if a == 1:
        return 1 
    return a*fact(a-1)
b=int(input("Enter The num : "))
print(fact(b))
