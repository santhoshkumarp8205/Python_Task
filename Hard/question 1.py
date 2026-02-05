"""
 logging system writes user activity to a file and later reads it
"""

def write_log(activity):
    with open("app_log.txt", "a") as file:
        file.writelines(activity)

def read_logs():
    with open("app_log.txt", "r") as file:
        print(file.read())


write_log("User logged in at 10:00 AM")
write_log("User searched for shoes at 10:05 AM")


read_logs()