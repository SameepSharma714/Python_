l=[]
number=int(input("enter the no which multplication is needed to you"))
for i in range(1,11):
    mult=number*i
    l.append(mult)
l.reverse()
print(l)