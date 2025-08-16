def calculator_discount(price, discount_percent):
  if discount_percent >= 20:
    discounted_amount = price * (discount_percent / 100)
    final_price = price - discounted_amount
    return final_price
    
  else:
    return price
  
  # Prompt user input
  
price = float(input("Enter the price of the item:"))
discount_percent = float(input("Enter the discount percentage:"))
final_price = calculator_discount(price, discount_percent)
  
final_price = calculator_discount(price, discount_percent)
  
# Result output
if discount_percent >= 20:
   print(f"Final price after {discount_percent}% discount: {final_price}")
else:
   print(f"No discount applied. Original price: {final_price}")