# Program 11: Library Fine Calculator
days = int(input("Enter number of days late: "))
if days <= 5:
    fine = days * 5
    print("Fine = ₹", fine)
elif days <= 10:
    fine = days * 10
    print("Fine = ₹", fine)
elif days <= 30:
    fine = days * 20
    print("Fine = ₹", fine)
else:
    print("Membership cancelled")
