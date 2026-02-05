"""
Design a Car class with attributes and a method to display details
"""
class Car:
    def __init__(self, brand, model, year, color):
        self.brand = brand
        self.model = model
        self.year = year
        self.color = color

    def display_details(self):
        print(f"Brand : {self.brand}")
        print(f"Model : {self.model}")
        print(f"Year  : {self.year}")
        print(f"Color : {self.color}")


car1 = Car("Tata", "Safari", 2024, "Black")
car2 = Car("Mahindra", "Thar", 2023, "Red")


car1.display_details()
car2.display_details()