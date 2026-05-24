marks={
"samip":34,
"rohan":4
}

poped=marks.pop("samip")
print(poped)
popeditem=marks.popitem()
print(popeditem)
# print(poped)
print(marks.items())
print(marks.keys())
print(marks.values())
marks.update({"rohan":67,"sahil":90})
print(marks)
print(marks.get("samip"))
print(marks.get("rohan"))
print(marks.get("sahil"))
# print(marks.get("samip"))#prints nun if this name is not in dictionary
# print(marks["samip"])#returns error if this name is not in dictionary
print(len(marks))
marks.clear()
print(marks)
print(len(marks))
# print(marks)