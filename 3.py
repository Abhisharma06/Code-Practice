# Given a list that may contain duplicate values, write a program to remove the duplicates while keeping the original order unchanged.
# Do not use set() directly because it changes order.
lst = [1,2,3,2,4,1,5,3]
result = []

for x in lst:
    if x not in result:
        result.append(x)

print(result)

    