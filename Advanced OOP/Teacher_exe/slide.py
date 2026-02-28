class Person:

    def __init__(self, name, age, status):
        self.name = name
        self.age = age
        self.status= status

    def __str__(self):
        return f"{self.name}: {self.age}years old ({self.status})"
    
    def get_status(self):
        return self.status

class Employee(Person):
    def __init__(self, name, age, employee_id):
        super().__init__(name, age, "Employee")
        self.employee_id = employee_id

    def __str__(self):
        return f"Employee ID: {self.employee_id}: {self.name}: {self.age}years old"

class Customer(Person):
    def __init__(self, name, age, customer_id):
        super().__init__(name, age, "Customer")
        self.customer_id = customer_id
    
    def __str__(self):
        return f"Customer ID: {self.customer_id}: {self.name}: {self.age}years old"
    
def print_info(instance1):
    print( f"{instance1} ({instance1.get_status()})")

Emp1 = Employee("Emie Grace", 21, "H00001")
Cust1 = Customer("Oum Ashley", 20, "H02111104")
Cust2 = Customer("Mr.Nguh Prince", 27, "G0245404")

print_info(Emp1)
print_info(Cust1)
print_info(Cust2)