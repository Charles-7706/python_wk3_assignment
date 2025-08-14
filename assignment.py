def calculate_discount(price, discount_percent):
    final_price = price - (price * int(discount_percent) / 100)
    return final_price

price = int(input("Enter the original price: "))
discount_percent = input("Enter the discount percentage: ")

if discount_percent:
    if int(discount_percent) >= 20:
        print("You are eligible for a discount!")
        print(f"The final price after discount is: {calculate_discount(price, discount_percent)}")
    else:
        print("Discount percentage is less than 20%, no discount applied.")
        print(f"The final price remains: {price}")
else:
    discount_percent = 0 
    print(f"No discount applied, final price is the same as original price. {price}")
