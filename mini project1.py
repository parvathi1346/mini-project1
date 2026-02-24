print("Welcome to Pizza Bill Calculator")
bill = 0
pizza_type = input("Enter pizza type (normal/deluxe): ").lower()
category = input("Enter category (veg/nonveg): ").lower()
if pizza_type == "normal" and category == "veg":
    bill = 300
elif pizza_type == "normal" and category == "nonveg":
    bill = 400
elif pizza_type == "deluxe" and category == "veg":
    bill = 600
elif pizza_type == "deluxe" and category == "nonveg":
    bill = 800
else:
    print("Invalid choice")
    exit()
if input("Add extra cheese? (yes/no): ").lower() == "yes":
    bill += 100
if input("Add extra topping? (yes/no): ").lower() == "yes":
    bill += 100
if input("Take away? (yes/no): ").lower() == "yes":
    bill += 20
if input("Add water bottle? (yes/no): ").lower() == "yes":
    bill += 20
ketchup = int(input("How many ketchup packets? (5 each): "))
bill += ketchup * 5
soft_drinks = int(input("How many soft drinks? (75 each): "))
bill += soft_drinks * 75
print("\n----- Final Bill -----")
print("Total Amount: ₹", bill)
print("Thank You!")