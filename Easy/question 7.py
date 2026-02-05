"""
A fitness app wants to display step counts recorded for each day of the week.
"""
#PROBLEM 7
daily_steps = {
    "Monday": 5000,
    "Tuesday": 7200,
    "Wednesday": 4500,
    "Thursday": 8100,
    "Friday": 6000,
    "Saturday": 10500,
    "Sunday": 3000
}

print("Daily Step Count")
for day in daily_steps.keys():
    steps = daily_steps[day]
    print(f"{day}: {steps} steps")