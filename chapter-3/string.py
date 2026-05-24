name="samip"#string are immutable
#postive indexing from first of the array ie 0 and onwards
namesort=name[1:4]#0 is included but 3 is not included so output=sam
print(namesort)
#negative indexing starts from last of the array that -1 and onwards
print(name[-4:-1])
print(name[1:4])
print(name[-4:-1])

a="samipsharma"
print(a[1:8:2])
print(a[2:7:2])

a="abcdefghijklmnopqrstuvwxyz"
print(a[1:11:5])#here at 11 l is there so doing 1:5 it only prints b and j not l 
a="samip, sharma"
print(len(a))