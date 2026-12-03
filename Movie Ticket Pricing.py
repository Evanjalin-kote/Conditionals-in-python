age = int(input("Enter your age to get Ticket: "))
day = "Wednesday"

if age < 18:
    price = 12
    print(f"Your ticket price is ${price}")
else:
    price = 8
    print(f"Your ticket price is ${price}")

    if day == "Wednesday":
        price -= 2
        print(f"Discount on Wednesday, Your ticket price is now ${price}")


