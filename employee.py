class Emp:
    def __init__(self, id, name, address, salary):
        self.id = id
        self.name = name
        self.address = address
        self.salary = salary

    def show(self):
        print(f"Employee ID      : {self.id}")
        print(f"Employee Name    : {self.name}")
        print(f"Employee Address : {self.address}")
        print(f"Employee Salary  : {self.salary}")



s1 = Emp(101, "Satyaprakash", "Kolhapur", 50000)


s1.show()
       