# Write a program that takes a string as input and counts how many vowels (a, e, i, o, u) are present.
# The program should work for both uppercase and lowercase characters
a = input("Enter a sentence :- ")
count = 0
vowel = ['a','e','i','o','u']
for i in a:
    if i in vowel:
        count +=1
print("Vowels are present",count)