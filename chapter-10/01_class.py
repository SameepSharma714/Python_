class Employee:
      name="samip"
      address="bhw"
      def getinfo(self):
            print(f"the name is{self.name} and the salary is {self.address}")
      @staticmethod 
      def greet():
            print(f"namaste")
      def __init__(self,name,salary,language):#dunder method which is automatically called
            self.name=name
            self.salary=salary
            self.language=language
            print("samip sharma")
samip=Employee("santosh",12000,"js")#here samip is object due to usement of object we print the data member in class using dot operator
samip.name="nischal"
samip.address
print(samip.name,samip.address)
samip.getinfo()
samip.greet()
