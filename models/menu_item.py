from database.connection import get_connection
from utils.validators import safe_db_query

class MenuItem:
    def __init__(self, name : str, price:float,id : int = None):
        self.id = id
        self.name = name
        self.price = price

    @classmethod
    @safe_db_query
    def get_by_id(cls , target_id):
        """
        :param target_id: Target ID of a menu item instance
        :return: MenuItem instance
        """
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute("SELECT id , name , price FROM menu_items WHERE id = %s", (target_id,))
        row = cursor.fetchone()

        cursor.close()
        connection.close()

        if row :
            return cls(name=row[1], price=row[2], id=row[0])
        return None

    @classmethod
    @safe_db_query
    def get_all(cls):
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute("SELECT id , name , price FROM menu_items")
        rows = cursor.fetchall()

        cursor.close()
        connection.close()

        return [cls(name=r[1],
                    price=r[2],
                    id=r[0])
                for r in rows]

    @safe_db_query
    def save(self):
        """
        Inserts a new menu item into the database
        Or
        Updates the existing menu item instance
        """
        connection = get_connection()
        cursor = connection.cursor()

        if self.id is None:
            cursor.execute(
                "INSERT INTO menu_items (name,price) VALUES (%s, %s) RETURNING id ",
                (self.name, self.price)
            )
            new_id = cursor.fetchone()[0]
            self.id = new_id
        else:
            cursor.execute(
                "UPDATE menu_items SET name = %s, price = %s WHERE id = %s",
                (self.name, self.price, self.id)
            )

        connection.commit()
        cursor.close()
        connection.close()

    @safe_db_query
    def update_price(self,new_price):
        """
        Updates the price of a menu item instance
        """
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute(
            "UPDATE menu_items SET price = %s WHERE id = %s",
            (new_price, self.id)
        )

        connection.commit()
        cursor.close()
        connection.close()

        self.price = new_price

    @safe_db_query
    def delete(self):
        """
        Deletes a menu item instance
        """
        connection = get_connection()
        cursor = connection.cursor()
        cursor.execute(
            "DELETE FROM menu_items WHERE id = %s", (self.id,)
        )
        connection.commit()
        cursor.close()
        connection.close()

    def __str__(self):
        return f"{self.id}\t{self.name}\t{self.price}"

