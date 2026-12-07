# price_utility.py

tax_rate = 0.0875

def sales_tax(price: float) -> float:
    return price * tax_rate

def total_cost(price: float) -> float:
    return price + sales_tax(price)
