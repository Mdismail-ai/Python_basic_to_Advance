#even numbers 
for i in range(0,100):
    if i%2==0:
        print(i,sep=" ",end=" ")
print()

#odd numbers 
for i in range(0,100):
    if i%2==1:
        print(i,sep=" ",end=" ")

# eve number sum
sum = 0
for i in range(0,100):
    if i%2==0:
        sum+=i 
print(sum)


#sum off odd numbers
sum = 0
for i in range(0,100):
    if i%2==1:
        sum+=i 
print(sum)
