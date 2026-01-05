# Program 8: Split list into even and odd
a = [1,2,3,4,5,6,7,8]
evens = [x for x in a if x % 2 == 0]
odds = [x for x in a if x % 2 != 0]
print("Even numbers:", evens)
print("Odd numbers:", odds)
