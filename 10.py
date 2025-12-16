# Write a Python program to print the following pyramid pattern based on user input n:
# 1
# 1 2
# 1 2 3
# 1 2 3 4

n = int(input("Enter n: "))

for i in range(1, n + 1):
    for j in range(1, i + 1):
        print(j, end=" ")
    print()
