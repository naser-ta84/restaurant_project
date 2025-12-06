import datetime
from database.connection import get_connection
from utils.validators import safe_db_query


class Order:
    def __init__(self, table_id : int, order_time : datetime.datetime,status:str="received",id : int=None):
        self.id = id
        self.table_id = table_id
        self.order_time = order_time
        self.status = status

    @classmethod
    @safe_db_query
    def get_by_id(cls, target_id):
        """
        :param target_id: Target ID of order instance
        :return: Order instance
        """
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute("SELECT id , table_id ,order_time , status FROM orders WHERE id = %s",
                       (target_id,))
        row = cursor.fetchone()

        cursor.close()
        connection.close()

        if row :
            return cls(table_id=row[1],order_time= row[2],status= row[3], id=row[0])
        return None

    @classmethod
    @safe_db_query
    def get_all(cls):
        """
        :return: All Order instances
        """
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute("SELECT id , table_id , order_time , status FROM orders")
        rows = cursor.fetchall()

        cursor.close()
        connection.close()

        return [
            cls(table_id=r[1],
                order_time=r[2],
                status=r[3],
                id=r[0])
            for r in rows]

    @safe_db_query
    def save(self):
        """
        Insert Order instance into database
        Or
        Update Order instance
        """
        connection = get_connection()
        cursor = connection.cursor()

        if self.id is None:
            cursor.execute("INSERT INTO orders (table_id, order_time, status) VALUES (%s, %s, %s) RETURNING id",
                           (self.table_id, self.order_time, self.status))
            new_order_id = cursor.fetchone()[0]
            self.id = new_order_id
        else:
            cursor.execute("UPDATE orders SET table_id = %s, order_time = %s, status = %s WHERE id = %s",
                           (self.table_id, self.order_time, self.status, self.id))

        connection.commit()
        cursor.close()
        connection.close()

    @safe_db_query
    def update_status(self, new_status):
        """
        Updates Order instance status
        :param new_status: New status of order
        """

        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute("UPDATE orders SET status = %s WHERE id = %s",
                       (new_status, self.id)
                       )
        connection.commit()
        cursor.close()
        connection.close()

        self.status = new_status

    def __str__(self):
        return f"{self.id}\t{self.table_id}\t{self.order_time}\t{self.status}"