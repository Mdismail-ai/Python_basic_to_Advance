#for loops 
a = int(input("Enter Youre number  : "))
for b in range(10):
   print(a*b) 



#while loop
i = 1 
while i<10 :
   print("Ismail")
   i+=1


#iteration in loops 
list = [10,20,30,40,50,60,70,80,90]
for i in range(len(list)):
    print(i,list[i])


#nested loops
for b in range(10):
   print(a*b)
   for b in range(10):
      print(a*b) 

a = [23,34,4,4]
b = [23,34,4,4]
print(id(a))
print(id(b))
print(a is b)


tup = (23,34,5,45,5,76534,323)

for a in range(len(tup)):
   print(tup[a] , end = " ")


