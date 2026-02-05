"""
A greeting function prints "Hello, Guest" by default, but prints the user’s name if provided.
"""
#PROBLEM 2
def invites(a="Guest"):
    return f"hello {a}, how are you"

print(invites())

print(invites("santhosh"))