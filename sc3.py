class Car:
    def __init__(self, make, model, year, is_rented):
        self.make = make
        self.model = model
        self.year = year
        self.is_rented = is_rented

    def display(self):
        status = "rented" if self.is_rented else "available"
        print(f"The car {self.make} of model {self.model}
              made of {self.year} is {self.is_rented}")
        
        