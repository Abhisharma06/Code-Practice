# Write a Python program to reverse a given string without using slicing ([::-1]).
# Use loops or other string operations.
# Example:
# Input: "python" → Output: "nohtyp"

a = "python"
for i in range(len(a)-1, -1, -1):
    print(a[i],end = '')
    
