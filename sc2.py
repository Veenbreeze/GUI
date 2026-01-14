class Employee:
    def __init__(self, name, position, salary):
        self.name = name
        self.position = position
        self.salary = salary
         
    def update_salary(self, add_salary):
        self.salary = add_salary
        print(f"{self.name} who own the position of {self.position} and his salary is updated to {self.salary}")

    def display(self):
        print(f"{self.name} {self.position} {self.salary}")
a=Employee("Victor", "CEO", 500000)
a.update_salary(50000000)        