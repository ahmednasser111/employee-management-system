from database import get_connection


class Employee:
    employees = []

    def __init__(
        self,
        first_name,
        last_name,
        age,
        department,
        salary
    ):
        self.first_name = first_name
        self.last_name = last_name
        self.age = age
        self.department = department
        self.salary = salary

        Employee.employees.append(self)

        conn = get_connection()
        cursor = conn.cursor()

        query = """
        INSERT INTO employees
        (
            first_name,
            last_name,
            age,
            department,
            salary,
            employee_type
        )
        VALUES (%s, %s, %s, %s, %s, %s)
        """

        values = (
            self.first_name,
            self.last_name,
            self.age,
            self.department,
            self.salary,
            "Employee"
        )

        cursor.execute(query, values)

        conn.commit()

        self.id = cursor.lastrowid

        cursor.close()
        conn.close()

    def transfer(self, new_department):
        self.department = new_department

        conn = get_connection()
        cursor = conn.cursor()

        query = """
        UPDATE employees
        SET department = %s
        WHERE id = %s
        """

        cursor.execute(query, (new_department, self.id))

        conn.commit()

        cursor.close()
        conn.close()

        print("Department updated successfully.")

    def fire(self):
        if self in Employee.employees:
            Employee.employees.remove(self)

        conn = get_connection()
        cursor = conn.cursor()

        query = "DELETE FROM employees WHERE id = %s"

        cursor.execute(query, (self.id,))

        conn.commit()

        cursor.close()
        conn.close()

        print("Employee deleted successfully.")

    def show(self):
        print("\nEmployee Information")
        print("--------------------")
        print(f"ID: {self.id}")
        print(f"First Name: {self.first_name}")
        print(f"Last Name: {self.last_name}")
        print(f"Age: {self.age}")
        print(f"Department: {self.department}")
        print(f"Salary: {self.salary}")

    @classmethod
    def load_employees(cls):
        from manager import Manager
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT id, first_name, last_name, age, department, salary, employee_type, managed_department FROM employees")
        rows = cursor.fetchall()
        cursor.close()
        conn.close()

        for row in rows:
            id_, first_name, last_name, age, department, salary, employee_type, managed_department = row
            if employee_type == "Manager":
                emp = object.__new__(Manager)
                emp.managed_department = managed_department
            else:
                emp = object.__new__(Employee)
            emp.id = id_
            emp.first_name = first_name
            emp.last_name = last_name
            emp.age = age
            emp.department = department
            emp.salary = float(salary)
            Employee.employees.append(emp)

    @classmethod
    def list_employees(cls):
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("SELECT * FROM employees")

        employees = cursor.fetchall()

        print("\nEmployees List")
        print("--------------")

        for employee in employees:
            print(employee)

        cursor.close()
        conn.close()