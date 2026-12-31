
#danial khalili 403234478 group 6

class Employee:

    def __init__(self, name, employee_id, salary):
        self.name = name
        self.employee_id = employee_id
        self.salary = salary
        self.overtime_hours = []


    def add_overtime(self, hours):
        if hours > 0:
            self.overtime_hours.append(hours)
            print(f"{hours} overtime hours added for {self.name}")
        else:
            print("Overtime hours must be positive!")


    def calculate_total_pay(self):
        overtime_rate = 500000

        total_overtime = sum(self.overtime_hours)

        total_pay = self.salary + (total_overtime * overtime_rate)

        return total_pay


    def __str__(self):
        return (
            f"Employee Name: {self.name}\n"
            f"Employee ID: {self.employee_id}\n"
            f"Final Salary: {self.calculate_total_pay()} Toman"
        )


    def __gt__(self, other):
        return self.calculate_total_pay() > other.calculate_total_pay()



employee1 = Employee("Ali", 101, 10000000)
employee2 = Employee("Reza", 102, 12000000)


employee1.add_overtime(3)
employee1.add_overtime(2)

employee2.add_overtime(4)
employee2.add_overtime(1)


print("\nEmployee 1:")
print(employee1)

print("\nEmployee 2:")
print(employee2)


print("\nSalary Comparison:")

if employee1 > employee2:
    print("Ali has a higher salary.")
elif employee2 > employee1:
    print("Reza has a higher salary.")
else:
    print("Both employees have equal salaries.")
