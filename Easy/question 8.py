"""
game allows the user to keep playing until they type "quit". Describe how this loop would work.
"""
#PROBLEM 8
while True:
    input_values = input("ARE YOU PLAYING GAME OR QUIT THE GAME (PLAYING/QUIT):\n ").upper()
    if input_values == "QUIT":
        print("GAME OVER")
        break
    print("STILL PLAYING GAME")