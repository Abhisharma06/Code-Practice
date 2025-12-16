
# Write a program to check whether two input strings are anagrams (contain the exact same characters in any order).
# Ignore spaces and case sensitivity.

s1 = "Listen"
s2 = "Silent"

s1 = s1.replace(" ", "").lower()
s2 = s2.replace(" ", "").lower()

if sorted(s1) == sorted(s2):
    print("Anagram")
else:
    print("Not Anagram")
