# 13. Read a File & Count Total Words
# Write a Python program to read a text file and count the total number of words.
# (If file handling is not allowed, give instructions to assume the file exists.)
filename = "abc.txt"   

with open(filename, "r") as f:
    content = f.read()

words = content.split()
print("Total words:", len(words))
