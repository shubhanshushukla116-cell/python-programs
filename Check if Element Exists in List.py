# Program 6: Check element in list
lst = [10, 20, 30, 40, 50]
x = int(input("Enter element to check: "))
if x in lst:
    print(x, "exists in the list")
else:
    print(x, "does not exist in the list")
