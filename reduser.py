from functools import reduce

list1 = [2,23,]
def sqare(a ,b):
    return a*b
a = reduce( sqare, list1 )
print(a)
# alwas use the two arguments one is function another is value 
