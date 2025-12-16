# Write a program that prints the Fibonacci sequence up to n terms.
# Example for n=7:
# 0 1 1 2 3 5 8
n = int(input("Enter number : "))

a, b = 0, 1

for i in range(n):
    print(a, end=" ")
    a, b = b, a + b
