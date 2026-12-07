def sales_tax(cost: float) -> float:
    tax = cost * 0.0875
    return tax

def total_cost(subtotal: float) -> float:
    total = subtotal + sales_tax(subtotal)
    return total

price = total_cost(2.00)
price = price + total_cost(2.00)
print(price)

print(round(1.23456789, 2))