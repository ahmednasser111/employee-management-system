from database import create_table
from employee import Employee
from manager import Manager

create_table()
Employee.load_employees()

while True:

    print("""
========== MENU ==========
add       -> Add Employee
list      -> List Employees
show      -> Show Employee
transfer  -> Transfer Employee
fire      -> Fire Employee
q         -> Quit
==========================
""")

    choice = input("Enter choice: ").lower()

    if choice == "add":

        emp_type = input(
            "Employee (e) or Manager (m): "
        ).lower()

        first_name = input("First Name: ")
        last_name = input("Last Name: ")
        age = int(input("Age: "))
        department = input("Department: ")
        salary = float(input("Salary: "))

        if emp_type == "m":

            managed_department = input(
                "Managed Department: "
            )

            Manager(
                first_name,
                last_name,
                age,
                department,
                salary,
                managed_department
            )

            print("Manager added successfully.")

        else:

            Employee(
                first_name,
                last_name,
                age,
                department,
                salary
            )

            print("Employee added successfully.")

    elif choice == "list":

        Employee.list_employees()

    elif choice == "show":

        if not Employee.employees:
            print("No employees available.")
            continue

        for index, employee in enumerate(Employee.employees):
            print(
                f"{index} - {employee.first_name} {employee.last_name}"
            )

        index = int(input("Choose employee index: "))

        Employee.employees[index].show()

    elif choice == "transfer":

        if not Employee.employees:
            print("No employees available.")
            continue

        for index, employee in enumerate(Employee.employees):
            print(
                f"{index} - {employee.first_name} {employee.last_name}"
            )

        index = int(input("Choose employee index: "))

        new_department = input(
            "New Department: "
        )

        Employee.employees[index].transfer(
            new_department
        )

    elif choice == "fire":

        if not Employee.employees:
            print("No employees available.")
            continue

        for index, employee in enumerate(Employee.employees):
            print(
                f"{index} - {employee.first_name} {employee.last_name}"
            )

        try:
            index = int(input("Choose employee index: "))
        except ValueError:
            print("Please enter a valid number.")
            continue

        Employee.employees[index].fire()

    elif choice == "q":
        print("Good Bye!")
        break

    else:
        print("Invalid choice.")