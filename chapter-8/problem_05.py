def remo(l,word):
  for item in l:
     return l.remove(word)


l=["banana","apple","horse","tail","harley"]
word=input("Enter the word")
a=remo(l,word)
print(l)


# #
# def remo():
#     l = []

#     number = int(input("Enter how many words you want to write: "))
#     for i in range(number):
#         word = input("Enter the word: ")
#         l.append(word)

#     print("List after adding:", l)

#     number1 = int(input("Enter how many words you want to delete: "))
#     for i in range(number1):
#         worddel = input("Enter the word to delete: ")
#         if worddel in l:
#             l.remove(worddel)
#         else:
#             print("The word is not found in the list")

#     print("Final list:", l)

# remo()
