# l=["samip","shivam","aashish"]
# name=input("enter the name")
# if name in l:
#     print("the name is present on the list")
# else:
#     print("the name is not present in the list")

l=[]
for i in range(1,4):
    name=input("enter the name")
    l.append(name)
find_name=input("enter the names to find in list")
if find_name in l:
    print("yes the name is in the list")
else:
    print("the name is not in the list")
    