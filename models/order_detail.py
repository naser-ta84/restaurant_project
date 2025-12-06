from database.connection import get_connection
from models.order import Order
from utils.validators import safe_db_query


class OrderDetail:
    def __init__(self, order_id: int, item_id: int ,quantity: int,id: int = None):
        self.id = id
        self.order_id = order_id
        self.item_id = item_id
        self.quantity = quantity

    @classmethod
    @safe_db_query
    def get_by_id(cls, target_id):
        """
        :param target_id: Target ID of OrderDetail instance
        :return: OrderDetail instance
        """

        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute("SELECT id , order_id, item_id , quantity  FROM order_details WHERE id = %s",
                       (target_id,))
        row = cursor.fetchone()

        cursor.close()
        connection.close()

        if row:
            return cls(order_id=row[1],
                       item_id=row[2],
                       quantity=row[3],
                       id=row[0])
        return None

    @safe_db_query
    def save(self):
        """
        Insert OrderDetail instance into database
        Or
        Update OrderDetail instance
        """
        connection = get_connection()
        cursor = connection.cursor()

        if self.id is None:
            cursor.execute(""
                           "INSERT INTO order_details (order_id, item_id, quantity) "
                           "VALUES (%s, %s, %s) RETURNING id",
                           (self.order_id, self.item_id, self.quantity))
            new_id = cursor.fetchone()[0]
            self.id = new_id
        else:
            cursor.execute(""
                           "UPDATE order_details "
                           "SET order_id = %s, item_id = %s, quantity = %s "
                           "WHERE id = %s",
                           (self.order_id, self.item_id, self.quantity, self.id))
        connection.commit()
        cursor.close()
        connection.close()

    @safe_db_query
    def delete(self):
        """
        delete OrderDetail instance from database
        """
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute("DELETE FROM order_details WHERE id = %s",
                       (self.id,))

        connection.commit()
        cursor.close()
        connection.close()

    def __str__(self):
        return f"{self.id}\t{self.order_id}\t{self.item_id}\t{self.quantity}"