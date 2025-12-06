from database.connection import get_connection
from utils.validators import safe_db_query


class Table:
    def __init__(self, status: str = "available",id : int = None):
        self.id = id
        self.status = status

    @classmethod
    @safe_db_query
    def get_by_id(cls, target_id: int):
        """
        :param target_id: Target ID of a table instance
        :return: Table instance
        """
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute(f"SELECT id , status FROM tables WHERE id=%s",
                       (target_id,)
                       )
        row = cursor.fetchone()
        cursor.close()
        connection.close()

        if row :
            return cls(status=row[1], id=row[0])
        else:
            return None

    @classmethod
    @safe_db_query
    def get_all(cls):
        """
        Function that returns all tables
        """
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute(f"SELECT id , status FROM tables")
        rows = cursor.fetchall()

        cursor.close()
        connection.close()

        return [cls(status=r[1],
                    id=r[0])
                for r in rows]
    @safe_db_query
    def save(self):
        """
        Function that saves a table instance
        """
        connection = get_connection()
        cursor = connection.cursor()

        if self.id is None:
            cursor.execute(""
                           "INSERT INTO tables (status) VALUES (%s) RETURNING id",
                           (self.status,))
            new_id = cursor.fetchone()[0]
            self.id = new_id
        else:
            cursor.execute(""
                           "UPDATE tables SET status=%s WHERE id=%s",
                           (self.status, self.id))
        connection.commit()
        cursor.close()
        connection.close()

    @safe_db_query
    def update_status(self, new_status: str):
        """
        Function that updates table status
        :param new_status: new status
        """
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute(f"UPDATE tables SET status=%s WHERE id=%s",
                       (new_status, self.id))

        connection.commit()
        cursor.close()
        connection.close()

    @safe_db_query
    def delete(self):
        """
        Function that deletes a table instance
        """
        connection = get_connection()
        cursor = connection.cursor()
        cursor.execute(f"DELETE FROM tables WHERE id=%s",
                       (self.id,)
                       )

        connection.commit()
        cursor.close()
        connection.close()

    def __str__(self):
        return f"{self.id} \t {self.status}"