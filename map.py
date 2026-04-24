
#sqare 
list1 = [2,3,4,5,6,7,8,9]
def sqare(a):
    return a*a

a = map(sqare , list1)
print(list(a))


#factorial 
list2 = [2,3,4,5,6,8,9]
def fact(a):
    j = 1
    for i in range(1,a+1):
      j*=i 
    return j

a = map(fact , list2)
print(list(a))

# recurrsion 

a = int(input("Enter youre number : "))
def fact(b):
    if(b == 1):
      return 1
    return b*fact(b-1)
print(fact(a))