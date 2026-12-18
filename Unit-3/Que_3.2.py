# University Employee & Payroll System

# Base Class
class Employee:

    def __init__(self, name, department, base_salary):

        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self):

        return self.base_salary


# Full Time Employee
class FullTimeEmployee(Employee):

    def __init__(self, name, department, base_salary,
                 hra, da, bonus):

        super().__init__(name, department, base_salary)

        self.hra = hra
        self.da = da
        self.bonus = bonus

    # Method Overriding
    def calculate_salary(self):

        return self.base_salary + self.hra + self.da + self.bonus


# Part Time Employee
class PartTimeEmployee(Employee):

    def __init__(self, name, department, hourly_rate, hours_worked):

        super().__init__(name, department, 0)

        self.hourly_rate = hourly_rate
        self.hours_worked = hours_worked

    # Method Overriding
    def calculate_salary(self):

        return self.hourly_rate * self.hours_worked


# Intern Employee
class Intern(Employee):

    def __init__(self, name, department, stipend, attendance_factor):

        super().__init__(name, department, 0)

        self.stipend = stipend
        self.attendance_factor = attendance_factor

    # Method Overriding
    def calculate_salary(self):

        return self.stipend * self.attendance_factor


# Employee List
employees = []


# Main Menu
while True:

    print("\n====================================")
    print("   UNIVERSITY EMPLOYEE PAYROLL")
    print("====================================")

    print("1. Add Full Time Employee")
    print("2. Add Part Time Employee")
    print("3. Add Intern")
    print("4. View Payroll Report")
    print("5. Exit")

    try:
        choice = int(input("Enter your choice: "))

    except ValueError:
        print("Invalid input! Enter a number.")
        continue

    # Full Time Employee
    if choice == 1:

        try:
            name = input("Enter employee name: ")
            department = input("Enter department: ")

            salary = float(input("Enter base salary: "))
            hra = float(input("Enter HRA: "))
            da = float(input("Enter DA: "))
            bonus = float(input("Enter Bonus: "))

            if min(salary, hra, da, bonus) < 0:
                print("Salary components cannot be negative!")
                continue

            emp = FullTimeEmployee(
                name, department, salary, hra, da, bonus
            )

            employees.append(emp)

            print("Full Time Employee Added Successfully!")

        except ValueError:
            print("Please enter valid salary values!")

    # Part Time Employee
    elif choice == 2:

        try:
            name = input("Enter employee name: ")
            department = input("Enter department: ")

            rate = float(input("Enter hourly rate: "))
            hours = float(input("Enter hours worked: "))

            if rate < 0 or hours < 0:
                print("Rate and hours cannot be negative!")
                continue

            emp = PartTimeEmployee(
                name, department, rate, hours
            )

            employees.append(emp)

            print("Part Time Employee Added Successfully!")

        except ValueError:
            print("Please enter valid values!")

    # Intern
    elif choice == 3:

        try:
            name = input("Enter intern name: ")
            department = input("Enter department: ")

            stipend = float(input("Enter fixed stipend: "))
            attendance = float(input("Enter attendance factor (0 to 1): "))

            if stipend < 0 or not 0 <= attendance <= 1:
                print("Invalid stipend or attendance factor!")
                continue

            emp = Intern(
                name, department, stipend, attendance
            )

            employees.append(emp)

            print("Intern Added Successfully!")

        except ValueError:
            print("Please enter valid values!")

    # Payroll Report
    elif choice == 4:

        print("\n========== MONTHLY PAYROLL REPORT ==========")

        if not employees:

            print("No Employee Records Found!")

        else:

            total_expenditure = 0

            print("\nName\t\tDepartment\tSalary")

            print("--------------------------------------------")

            for emp in employees:

                salary = emp.calculate_salary()

                total_expenditure += salary

                print(
                    emp.name,
                    "\t\t",
                    emp.department,
                    "\t",
                    round(salary, 2)
                )

            print("--------------------------------------------")

            print(
                "Total Employees:",
                len(employees)
            )

            print(
                "Total Monthly Expenditure: Rs.",
                round(total_expenditure, 2)
            )

            print("============================================")

    # Exit
    elif choice == 5:

        print("Thank you for using Payroll System!")
        break

    else:

        print("Invalid Choice! Please select 1 to 5.")