"""
A food delivery app calculates the final bill using price, tax percentage, and delivery charge.
"""
# PROBLEM 1
def delivery_app(price=0,tax_percentage=0,delivery_charges=0):
    calculate = price + float(tax_percentage) + delivery_charges
    return calculate

result = delivery_app(100,0.8,4)
print(result)