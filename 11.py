# Given a list of tuples like:
# [(4, 7), (1, 3), (5, 1)]
# Write a program to sort them based on the second value of each tuple.
# lt = [(4,7),(1,3),(5,1)]
data = [(4, 7), (1, 3), (5, 1)]

result = sorted(data, key=lambda x: x[1])

print(result)
