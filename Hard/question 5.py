"""
Build a small program that:
 *)Takes user input
 *)Stores data in a dictionary
 *)Uses a function to process it
 *)Handles possible errors
"""
#PROBLEM 5
class InsufficientbalanceError(Exception):
    pass

balance_dict = {
    "kumar":1000,
    "ravi":500,
}

def withdraw(user,amount):
    if user not in balance_dict:
        raise ValueError("User not found")
    if amount > balance_dict[user]:
        raise InsufficentbalanceError("not enough of balance")
    balance_dict[user] = balance_dict[user] - amount
    return balance_dict[user]

try:
    user = input("enter user name: ")
    amount = float(input("enter withdrawal amount"))
    new_balance = withdraw(user,amount)
    print(f"withdrawal successful. new balance for {user}: rs{new_balance}")
except ValueError as ve:
    print("error",ve)
except InsufficentbalanceError as isb:
    print("error",isb)
