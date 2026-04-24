# used to reprasent the data as a single unit 
# no duplicates 
# hashing happend 
# order not maintained 
# mutable
a = {2,3,34,2,3,23,2,4,34,3,34,3,43,4,3,34,34,3,423,2,34,3,325,2,453,25}
b = {3,53,245,45,2435,2,53,3,5,4,63,6,546,46,63,2,5,34,5,234}
print(a)
print(b)
a.add("a")
a.remove(2)
a.discard(34)
print(a)
print(a.union(b))
print(a.intersection(b))
print(a.difference(b))