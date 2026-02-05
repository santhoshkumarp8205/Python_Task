""" weather app stores temperature as an integer, city name as a string,
 and whether it is raining as a boolean. Write a scenario explaining
 how these values would be stored and printed."""
#PROBLEM 2
TEMPERATURE = int(input("ENTER YOUR TEMPERATURE: "))
CITY = input("ENTER YOUR CITY: ")
RAINING = bool(input("is raining (True/False): "))


if RAINING == True :
    print(f"THE CITY {CITY} HAVE AN TEMPERATURE {TEMPERATURE}C AND ITS RAINING")
else:
    print(f"THE CITY {CITY} HAVE AN TEMPERATURE {TEMPERATURE}C AND ITS NOT RAINING")
#check