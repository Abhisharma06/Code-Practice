
# 18. Staircase Pattern (Right-Aligned )
# For a given number n, print a right-aligned staircase like this:
    
n = int(input("Enter n: "))

for i in range(1, n + 1):
    print(" " * (n - i) + "#" * i)

 