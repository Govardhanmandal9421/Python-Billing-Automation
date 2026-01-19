"""
Restaurant Billing System
A simple python script to calculate restaurant bills.
"""

print("*************** welcome to our restaurant ***************")
print("1. burger    - Rs.100")
print("2. fries     - Rs.50")
print("3. coke      - Rs.20")
print("4. pizza     - Rs.200")
print("5. ice cream - Rs.50")

customer_want_to_order = "Yes"
bill = []
total_amount = 0  # Replaces 'sum'

choice = input("enter your choice: ")
quantity = input("enter the quantity: ")

while customer_want_to_order == "Yes":
    if choice == "1":
        print("you ordered a burger")
        bill.append(f"burger - Rs.100  , Quantity = {quantity}")
        total_amount += 100 * int(quantity)
    elif choice == "2":
        print("you ordered fries")
        bill.append(f"fries - Rs.50  , Quantity = {quantity}")
        total_amount += 50 * int(quantity)
    elif choice == "3":
        print("you ordered a coke")
        bill.append(f"coke - Rs.20  , Quantity = {quantity}")
        total_amount += 20 * int(quantity)
    elif choice == "4":
        print("you ordered a pizza")
        bill.append(f"pizza - Rs.200  , Quantity = {quantity}")
        total_amount += 200 * int(quantity)
    elif choice == "5":
        print("you ordered an ice cream")
        bill.append(f"ice cream - Rs.50  , Quantity = {quantity}")
        total_amount += 50 * int(quantity)
    else:
        print("invalid choice")
        choice = input("enter your choice: ")
        # If choice was invalid, we loop back with the new choice (or same if invalid again)
        # Note: We didn't ask for quantity here because the top of the loop assumes choice/quantity are set.
        # But wait, we need 'quantity' for the calculation. If we just ask for choice, the loop continues and uses OLD quantity?
        # Actually my refactor below handles successful orders.
        # For invalid choice, we need to ask for choice AND maybe quantity if we want to be consistent?
        # The original code asked for 'choice' only. 
        # I'll stick to a cleaner pattern:
        continue

    # Logic for ordering more (only runs if choice was valid 1-5)
    while True:
        more = input("do you want to order more? (Yes/No): ")
        if more == "Yes":
            choice = input("enter your choice: ")
            quantity = input("enter the quantity: ")
            break
        elif more == "No":
            customer_want_to_order = "No"
            break
        else:
            print("invalid input, please say Yes or No")

print("thank you for visiting our restaurant")
print("************************* Total Bill *************************")
for i in bill:
    print(i)
print("Total price: ", total_amount)
print("************************* Thank You , Visit Again *************************")
