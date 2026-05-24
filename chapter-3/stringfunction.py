name="  samip sharma "
print(name.endswith("ma"))
print(name.startswith("s"))
print(name.startswith("S"))
print(name.capitalize())
print(name.upper())
print(name.lower())
print(name.title())
print(name.title().strip())

a="saip"
for i in a:
    print(a.split(","))


a="samip sharma"
b=a.replace("samip","python")
print(b)


#escape sequence
Name="heloo\nmy name is samip sharma \"hello\""
print(Name)