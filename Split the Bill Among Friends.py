# Program 4: Split the Bill Among Friends

total_bill = float(input("Enter total bill amount: "))
friends = int(input("Enter number of friends: "))

amount_each = total_bill // friends
remaining = total_bill % friends

print("Each friend pays =", amount_each)
print("Remaining amount =", remaining)
