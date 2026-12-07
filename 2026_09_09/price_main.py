# price_main.py

import price_utility
from price_utility import tax_rate

price = float(input("Enter item price: "))

print("Tax Rate:   ", tax_rate)
print("Subtotal:   ", price)
print("Total Cost: ", price_utility.total_cost(price))
