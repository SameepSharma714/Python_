class Employee:
    name="samip"#class attribute
    language="python"
    salary=12000
    def getinfo(self):
        print(f"the language is {self.language}")
    def greet(self):
        print(f"good morning and salary is{self.salary}")
       
samip=Employee()
samip.getinfo()
samip.greet()
samip.language="js"#instance attribute#instance atribute take preference over class attribute
print(samip.language,samip.salary,samip.name)

rohan=Employee()
rohan.name="ROHAN"
print(rohan.salary,rohan.language,rohan.name)
