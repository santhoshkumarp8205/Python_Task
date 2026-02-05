"""
 company has an Employee class and a Manager class that extends it.
"""
# 1. Main Class (Base)
class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary


class Manager(Employee):
    def __init__(self, name, salary, dept):
        super().__init__(name, salary)
        self.dept = dept

    def show(self):
        print(f"{self.name} is a Manager in {self.dept} department.")

m1 = Manager("Suresh", 80000, "Sales")

m1.show()