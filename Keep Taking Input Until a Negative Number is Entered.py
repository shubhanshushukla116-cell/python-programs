# Program 13: Stop when negative number is entered
while True:
    n = int(input("Enter a number: "))
    if n < 0:
        print("Negative number entered. Stopping.")
        break
