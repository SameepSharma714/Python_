# class Programmer:
#     name=""
#     age=0
#     salary=0
#     def __init__(self,name,age,salary):
#         self.name=name
#         self.age=age
#         self.salary=salary

# samip=Programmer("samip",12,200000)
# print(samip.name,samip.age,samip.salary)

# class Programmer:
#     name=""
#     age=0 
#     salary=0

#     def __init__(self,name,age,salary):
#        self.name=name
#        self.age=age
#        self.salary=salary

#     def display(self):
#         print(f"the name is{self.name}")
#         print(f"the age is{self.age}")  #Inside any method called on s1, self always refers to s1, the Analyst object.

# # So self.language looks for language in Analyst first, then parents (if not found).
#         print(f"the salary is{self.salary}")

# name=input("enter the name")
# age=int(input("enter the age"))
# salary=int(input("enter the salary"))
# samip=Programmer(name,age,salary)
# samip.display()


class Programmer:
    name=""
    age=0
    address=""

    def __init__(self,name,age,address):
        self.name=name
        self.age=age
        self.address=address

    def show(self):
        print(f"The name is {self.name}")
        print(f"The age is {self.age}")
        print(f"The address is {self.address}")

name=input("enter the name")
age=int(input("enter the age"))
address=input("enter the address")
samip=Programmer(name,age,address)
samip.show()


        