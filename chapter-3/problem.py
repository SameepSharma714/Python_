# 

#to count vowel
alphabet = input("Enter a word: ")
alpsplit = list(alphabet)  # optional, you can also loop directly on the string

vowels = "aeiouAEIOU"
count = 0

for ch in alpsplit:
    if ch in vowels:
        count += 1

print("Number of vowels:", count)


#find the number in array which is divisble by 2
arr = input("Enter numbers separated by space: ").split()  # splits input into list of strings
arr = [int(num) for num in arr]  # convert each element to integer

count = 0
for num in arr:
    if num % 2 == 0:
        count += 1

print("Numbers divisible by 2:", count)
