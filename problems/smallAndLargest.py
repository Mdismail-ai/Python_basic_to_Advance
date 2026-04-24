nums = []
a = int(input("Enter a Number : "))
for  i in range(1 , a):
    nums.append(i)

print("The Big NUmber " , max(nums) , sep = " ", end = " | ")
print("The Small Numbr " , min(nums))


# small numbers and big numbers 
nums = []
b = int(input("How Many NUmbers : "))

for  i in range(0, b):
    a = int(input("Enter a Number : "))
    nums.append(a)

print("The Big Number " , max(nums),sep=" ",end = "  | ")
print("The Small Numbr " , min(nums),sep=" ",end = "  | ")


