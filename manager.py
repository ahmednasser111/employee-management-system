from employee import Employee
from database import get_connection


class Manager(Employee):

    def __init__(
        self,
        first_name,
        last_name,
        age,
        department,
        salary,
        managed_department
    ):
        super().__init__(
            first_name,
            last_name,
            age,
            department,
            salary
        )

        self.managed_department = managed_department

        conn = get_connection()
        cursor = conn.cursor()

        query = """
        UPDATE employees
        SET employee_type = %s,
            managed_department = %s
        WHERE id = %s
        """

        cursor.execute(
            query,
            (
                "Manager",
                self.managed_department,
                self.id
            )
        )

        conn.commit()

        cursor.close()
        conn.close()

    def show(self):
        print("\nManager Information")
        print("-------------------")
        print(f"ID: {self.id}")
        print(f"First Name: {self.first_name}")
        print(f"Last Name: {self.last_name}")
        print(f"Age: {self.age}")
        print(f"Department: {self.department}")
        print("Salary: Confidential")
        print(f"Managed Department: {self.managed_department}")