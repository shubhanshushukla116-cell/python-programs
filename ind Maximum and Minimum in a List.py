# Program 2: Find max and min
n = int(input("Enter size of list: "))
lst = []
for i in range(n):
    lst.append(int(input("Enter element: ")))
print("Maximum:", max(lst))
print("Minimum:", min(lst))
