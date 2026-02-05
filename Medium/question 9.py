"""
A banking app divides total money among users. Handle division by zero.
"""

#PROBLEM 9
amount = 0
user = 10
try:
    user/amount
except ZeroDivisionError:
    print("there are no balance in the bank")
else:
    print("sucessfully seprated by the amount")
finally:
    print("our work will done")
