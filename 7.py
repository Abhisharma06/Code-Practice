
# 7. Sum of All Even Numbers Using List Comprehension
# Write a Python one-liner using list comprehension to calculate the sum of all even numbers in a given list.
lt = [1,2,3,6,8]
sum = 0
for i in lt:
    if i % 2 == 0:
        sum +=i
print(sum)
        