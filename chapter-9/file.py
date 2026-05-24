# #text file ie in vs code
# #binary file jpg,mp3,mp4(video files)
# f= open("filee.txt")
# data= f.read()
# print(data)
# f.close()

#with statement using this statement we donot need to close the file
with open("filee.txt") as f:
 print(f.read())

with open("multof2.txt") as f:
 print(f.read())