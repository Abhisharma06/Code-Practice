# Find the Second Largest Number (without using sort())
# Given a list of integers, write a Python program to find the second largest number.
# Do NOT use the sort() or sorted() functions.
nums = [10, 5, 20, 8, 7]

largest = max(nums)

second = float('-inf')
for x in nums:
    if x != largest and x > second:
        second = x

print("Second Largest:", second)
