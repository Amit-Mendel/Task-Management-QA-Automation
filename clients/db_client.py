import pymssql


class DbClient:
    def __init__(self, password):
        self.password = password

    def get_employee(self, id_number):
        with pymssql.connect(server="localhost", user="sa",
                             password=self.password, database="TaskDB") as conn:
            with conn.cursor(as_dict=True) as cursor:
                cursor.execute("SELECT * FROM employees WHERE id_number = %s", (id_number,))
                return cursor.fetchone()

    def get_task(self, task):
        with pymssql.connect(server="localhost", user="sa",
                             password=self.password, database="TaskDB") as conn:
            with conn.cursor(as_dict=True) as cursor:
                cursor.execute("SELECT * FROM tasks WHERE task_id = %s", (task,))
                return cursor.fetchone()
