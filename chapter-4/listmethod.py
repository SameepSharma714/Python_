#using method in list will change the whole array of the list but in string it only give the output from the existing string  
#strings are immutable and list are mutable

arr=["apple","banana",2,34]
arr.append("sharma")#append the string at last index of the array
print(arr)
number=[34,2,4,5,1,34,5,3]
# number.sort()
number.insert(0,"sa")#insert sa at index 0
print(number)
# number.sort()
# number.reverse()
a=number.pop(0)
print(a)
print(number.count(34))
number.remove(34)


print(number)
