# Program 2: Restaurant Order System

item1 = float(input("Enter price of first item: "))
item2 = float(input("Enter price of second item: "))
item3 = float(input("Enter price of third item: "))

total = item1 + item2 + item3
gst = total * 0.05
bill = total + gst

print("Total Bill (with 5% GST) =", bill)
