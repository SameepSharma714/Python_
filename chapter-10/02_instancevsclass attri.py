class Employee:
    name="samip"#class attribute
    language="python"
    salary=12000

samip=Employee()
samip.language="js"#instance attribute#instance atribute take preference over class attribute 
print(samip.language,samip.salary,samip.name)

rohan=Employee()
rohan.name="ROHAN"
print(rohan.salary,rohan.language,rohan.name)


class Employee:
    name="samip"#class attribute
    language="python"
    salary=12000

samip=Employee()
samip.name="Sameep"#instance attribute
print(samip.name,samip.language,samip.name)

rohan=Employee()
rohan.name="ROHAN"
print(rohan.salary,rohan.language,rohan.name)
# here name is attribute attribute and salary,language is class attribute because they directly belong to class