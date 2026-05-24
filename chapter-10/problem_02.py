class calculator:
    num=0

    def __init__(self,num):
        self.num=num

    def sqaure(self):
         print(f"the square is {self.num**2}")
    def cube(self):
        print(f"the cube is {self.num**3}")
    @staticmethod
    def greet():#due to this method no use of self cause due to usement of self
        #whole members of class is copied to it
        print(f"namaste")

num=int(input("enter the number"))
samip=calculator(num)
samip.sqaure()
samip.cube()
samip.greet()
