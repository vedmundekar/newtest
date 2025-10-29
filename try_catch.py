try:
    num = int(input("Enter a number: "))
    if num < 0:
        raise ValueError("Negative number")
    print("You entered a positive number:", num)

except ValueError:
    print("You entered a negative number!")
