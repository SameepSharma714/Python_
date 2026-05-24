# f=open("filee.txt")
# out=f.readlines()#gives output on list and readline should be used for every line of text and their type is string
# print(out,type(out))
# f.close()

f=open("filee.txt")
out=f.readline()
while(out!=""):
    print(out)  
    out=f.readline()
f.close()
