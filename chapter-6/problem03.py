#in statement
#to find the bug comment
p1="harry is person"
p2="bot is a bug"
p3="bot is not a bug"

comment=input("Enter the comment")
if p1 in comment or p2 in comment or p3 in comment:
    print("this is a bug")
else:
    print("there is not bug")