f = open("text.txt","w")
f.write("I am mohammed Ismail From hyderabad going to Qedge learning python from few days  ")
f.close()



f = open("text.txt","r")
print(f.read())



# "r" → read
# "w" → write (overwrites file)
# "a" → append
# "x" → create new file
# "b" → binary mode


try:
    f = open("newfile.txt", "w")
    f.write("Hello, this is a new file")
except FileNotFoundError as e :
    print("file Not Found There ...",e)
finally:
    f.close()

f = open("newfile.txt","r")
print(f.read())


f = open("text.txt","r")
print(f.read())