a=int(input("enter the age"))
if(a>18):
    print("you are eligible for driving")
elif(a==0):
    print("you are enterring the invalid age")
elif(a<0):
    print("age cannot be in negative")
else:
    print("you are not elligible for driving")

print("end of program")