# Program 10: Stop at number divisible by 13
for i in range(1, 101):
    if i % 13 == 0:
        print(i, "is divisible by 13. Stopping.")
        break
    print(i)
