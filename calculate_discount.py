def calculate_discount(price, discount_percent):
    if discount_percent >= 20:
        return price - (price * discount_percent / 100)
    return price

price_input = input("Original price: ")
discount_input = input("Discount percentage: ")

try:
    price = float(price_input)
    discount = float(discount_input)

    final_price = calculate_discount(price, discount)

    if discount >= 20:
        print(f"Discount applied. Final price: ${final_price:.2f}")
    else:
        print(f"No discount applied. Price: ${final_price:.2f}")

except ValueError:
    print("Invalid input. Please enter numbers only.")
