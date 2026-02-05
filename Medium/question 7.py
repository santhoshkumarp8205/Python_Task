"""
From a list of numbers, generate a new list containing only even numbers.
"""
#PROBLEM 7
LIST_OF_NUMBERS = [1,2,3,4,5,6,7,8,9]
NUM = [n for n in LIST_OF_NUMBERS if n%2==0]
print(NUM)


#or


#this is for my understanding purpose
LIST_OF_NUMBERS = [1,2,3,4,5,6,7,8,9]
NUM = [n if n%2==0 else 0 for n in LIST_OF_NUMBERS ]
print(NUM)