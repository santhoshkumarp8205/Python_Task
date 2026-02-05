"""
A withdrawal system raises an error when balance is insufficient.
"""
#PROBLEM 1
class InsufficentbalanceError(Exception):
    """ there is no money in your account """
    pass

amount_credit = 1000
balance = 100
try:
    if  balance < amount_credit:
        raise InsufficentbalanceError("not enough balance in your account")
except InsufficentbalanceError as e:
    print("Error : ",e)
else:
    print("successfully credited")