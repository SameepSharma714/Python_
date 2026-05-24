with open("poem.txt") as f:
    data=f.read()
    print(data)

hel1="hello all"
with open("multof11","w") as f:
    f.write(hel1)