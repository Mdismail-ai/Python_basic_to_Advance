def rec(a):
    if a == 1:
        return 1
    return a*rec(a-1)
print(rec(5))





#factorial 
list2 = [2,3,4,5,6,8,9]
def fact(a):
    j = 1
    for i in range(1,a+1):
      j*=i 
    return j

a = map(fact , list2)
print(list(a))