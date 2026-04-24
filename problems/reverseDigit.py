a = 12323423421
rev = 0
while a > 0:
    digit = a%10
    rev = rev * 10 + digit
    a = a // 10
print("Reversed number:", rev)



# sum off didits 

a = 120289
sum = 0
while a > 0:
    digit = a % 10
    sum += digit
    a = a//10 
print(sum)
