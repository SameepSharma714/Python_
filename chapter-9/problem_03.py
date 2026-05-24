def mult():
    number=int(input("enter the number whose muliplication table is to be printed"))
    with open(f"multof{number}","w") as f:
            for i in range(1,11):
               mult=number*i
               print(mult)
               f.write(str(mult))

      
mult()


