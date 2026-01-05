# Program 12: Sum of positive numbers
s = 0
for i in range(10):
    n = int(input("Enter number: "))
    if n > 0:
        s += n
print("Sum of positive numbers =", s)
