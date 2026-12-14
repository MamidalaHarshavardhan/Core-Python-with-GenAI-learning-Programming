class employee:

    def __init__(self, emp_id, emp_name, emp_designation, emp_salary):
        self.emp_id = emp_id
        self.emp_name = emp_name
        self.emp_designation = emp_designation
        self.emp_salary = emp_salary

    def display(self):
        print("Employee ID:", self.emp_id)
        print("Employee Name:", self.emp_name)
        print("Employee Designation:", self.emp_designation)
        print("Employee Salary:", self.emp_salary)

employee1= employee(101, "John Doe", "Software Engineer", 50000)
employee1.display()
print("-"*20)
employee2=employee(102, "Jane Smith", "Data Analyst", 60000)
employee2.display()
print("-"*20)
print(employee.__name__)

print("-"*20)

class Emp(employee):
    cname = "C Corp"
    Jloc = "New York"

obj1=Emp(103, "Alice Johnson", "Project Manager", 70000)
obj1.display()
print("-"*20)
print(Emp.__name__)
print("-"*20)
print("Company Name:", obj1.cname)
print("Job Location:", obj1.Jloc)
print(Emp.cname)



print(Emp.__init__.__name__)
print(employee.__init__.__name__)