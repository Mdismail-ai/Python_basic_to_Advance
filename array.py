from array import array

a = array('i',[1,2,344,5,3])
print(type(a))

b = array('i',[324,435324,5,645,64,657,65])
print(type(b))
for i in range(len(b)):
    print(i,b[i])