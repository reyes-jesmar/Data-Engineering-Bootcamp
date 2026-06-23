def calculate_total(price, quantity, discount):
    subtotal = price * quantity
    discount_amount = subtotal * (discount / 100)
    total = subtotal - discount_amount
    return total

print("Shopping Cart Total Calculator")

product = input("Enter the product name: ")
price = float(input(f"Enter the price of {product}: "))
quantity = int(input(f"Enter the quantity of {product}: "))
discount = float(input("Enter the discount percentage (if any): "))

total = calculate_total(price, quantity, discount)

print("The total cost for", quantity, product + "(s) is: $", round(total, 2))
