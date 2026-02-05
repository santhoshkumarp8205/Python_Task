"""
A shopping app receives quantity and price as strings from user input.
Calculate the total cost.
"""
#PROBLEM 3
QUANTITY = "30kG".upper()
PRICE = "100"
print("TOTAL COST IS:",int(PRICE) * int(QUANTITY.replace("KG","")))


