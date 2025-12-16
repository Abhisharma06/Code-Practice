# 9. Find Words Starting with a Vowel
# Given a sentence, write a program to extract and print all the words that start with a vowel (a, e, i, o, u).
# Ignore case.

sentence = "A man saw an owl "

vowels = "aeiou"
words = sentence.split()

for w in words:
    if w[0].lower() in vowels:
        print(w)


