
food_charge = float(input("Please enter the charge for the food: "))

tip = food_charge * 0.18
sales_tax = food_charge * 0.07
total = food_charge + tip + sales_tax

print("Tip (18%):", round(tip, 2))
print("Sales Tax (7%):", round(sales_tax, 2))
print("Total Meal Cost:", round(total, 2))
