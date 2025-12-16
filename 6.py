# 6. Frequency Count of Elements in a List
# Write a program to count how many times each element appears in a list.
# Output should be in the form of a dictionary like:
# {element: frequency}

s = 'hello world'
count = {}
for ch in s:
    if ch in count:
        count[ch] += 1
    else:
        count[ch] =1

print(count)

