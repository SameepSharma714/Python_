def game():
   print("highest peak of world")
   ans=int(input("enter the ans"))
   if(ans==8848):
     with open("file.txt","w") as f:
      f.write("100")
   else:
     with open("file.txt","w") as f:
      f.write("0")
game()




