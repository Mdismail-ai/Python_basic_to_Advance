# always true or false return 

list1 = [2,3,4,4,23,2,3432,4,2,34,234,32,4,324,23,4]

def filterEvenOrOdd(a):
        return a%2==0
         
       

a = list(filter(filterEvenOrOdd , list1))
print(a)



#iteration in loops 
list = [10,20,30,40,50,60,70,80,90]
for i in range(len(list)):
    print(i,list[i])

