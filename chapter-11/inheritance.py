class Coder:
    language="python"

    def showCoder(self):
        print(f"The language of coder is{Coder.language}")

class Programmer:
    language="c"
    def showProgrammer(self):# #Inside any method called on s1, self always refers to s1, the Analyst object.

# So self.language looks for language in Analyst first, then parents (if not found).so self is not used here because it only search for the parent class if found then print if not it goes to derived class
        print(f"The language of Programmer is{Programmer.language}")

class Analyst(Coder,Programmer):
    language="SQL"
    def showA(self):
        print(f"The language of Analyst is{Coder.language}")

s1=Analyst()
s1.showCoder()
s1.showProgrammer()
s1.showA()

