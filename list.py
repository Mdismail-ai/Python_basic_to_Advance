#list are used to reprasent collection values as a single entity 
#no hashing 
#duplicates are allowed order is maintained 
#we can acesse using index values 
#mutable



a = [1,2,33,"Ismail",50.5, True]



#insert
print(type(a))
a.append("Mohameed")
a.insert(0,40)
a.extend([1,2,2,32])



#remove 
a.remove(33) # value 
a.pop(6)     #index
a[7]=50000
aa = [37,45,4,6,4,6,45,6,456,546]
aa.sort()
print(aa)
print(a)

#list inside a list 
aaaa = [[1,2,23,3,4,4,2,1,1,3],("A","B","C","D","E","F","G"),{True,False}]
print(aaaa)


