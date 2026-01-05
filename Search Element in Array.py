# Program 7: Search for an element
arr = [2, 4, 6, 8, 10]
x = int(input("Enter element to search: "))
if x in arr:
    print("Element found at index", arr.index(x))
else:
    print("Element not found")
