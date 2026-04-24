pos = 0
neg = 0
zero = 0
a =  int(input("Enter a Number : "))
if a>0:
    pos+=1
elif a<0:
    neg+=1
else:
    zero+=1
print("The number of positives : " , pos)
print("The number of negatives : " , neg)
print("The number of zeros : " , zero)
