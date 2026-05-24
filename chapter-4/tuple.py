#tuple are immutable and cannot be changed like the string
#methods in tuple
a=("samip",4,4,23,43,21,11,1,1)
number=a.count(1)#count how many 1 is there in the tuple
print(number)
print(a.index(43))#gives the indexing of the first 43 number while searching

#concatenation
a=(1,2,4)
b=(3,2,5)
c=a+b
print(c)
print(a*4)
print(2 in a)#checking the array which is present in the tuple or not