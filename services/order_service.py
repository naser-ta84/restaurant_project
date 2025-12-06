from functools import total_ordering

from models.menu_item import MenuItem
from models.order import Order
from models.order_detail import OrderDetail
from models.table import Table
from datetime import datetime
from database.connection import get_connection
from utils.validators import safe_int, safe_service, safe_db_query


@safe_service
def add_order():
    """
    CLI for adding an order
    :return:
    """
    print("========= Adding Order =========")
    while True:
        table_id = safe_int("Enter table number for the new order(or 0 to exit): ):",allow_zero=True)
        if table_id == 0:
            return
        else:
            tmpTable = Table.get_by_id(table_id)
            if tmpTable is None:
                print("Table {} does not exist".format(table_id))
            else:
                if tmpTable.status == "available":
                    new_order = Order(tmpTable.id, datetime.now())
                    new_order.save()
                    break
                else:
                    print("Table {} is not available".format(table_id))
                    print("Enter a new table id")
    while True:
        item_id = safe_int("Enter item id for the new order(or 0 to exit): ",allow_zero=True)
        if item_id == 0:
            return
        else:
            tmp_menu_item = MenuItem.get_by_id(item_id)
            if tmp_menu_item is None:
                print("Item {} does not exist".format(item_id))
            else:
                quantity = safe_int(f"Enter quantity for {tmp_menu_item.name}: ")
                print(f"Added : {tmp_menu_item.name} x {quantity}")
                new_order_detail = OrderDetail(new_order.id, item_id, quantity)
                new_order_detail.save()

        print(f"New Order : {new_order.id} for Table {new_order.table_id}")

def update_order_status():
    order_id = safe_int("Enter order ID: ",allow_zero=True)
    tmp_order = Order.get_by_id(order_id)
    if tmp_order is None:
        print("Order {} does not exist".format(order_id))
    else:
        print("Current status of Order {} is {}".format(order_id, tmp_order.status))
        flag = False
        tmp_order_status = ""
        while True:
            tmpChoice = safe_int("Enter new status(or 0 to exit): ):"
                              "\n1)received"
                              "\n2)preparing"
                              "\n3)ready"
                              "\n4)paid",
                                 allow_zero=True)
            if tmpChoice == "0":
                print("EXITING...")
                return
            elif tmpChoice == "1":
                tmp_order_status = "received"
                flag = True
            elif tmpChoice == "2":
                tmp_order_status = "preparing"
                flag = True
            elif tmpChoice == "3":
                tmp_order_status = "ready"
                flag = True
            elif tmpChoice == "4":
                tmp_order_status = "paid"
                flag = True
            else:
                print("Invalid choice")
                continue
        if flag:
            tmp_order.update_status(tmp_order_status)
            print(f"Updated : {tmp_order_status} BY {tmp_order.id}")
            if tmp_order_status == "paid":
                tmp_table = Table.get_by_id(tmp_order.table_id)
                tmp_table.update_status("available")
                print(f"Table {tmp_table.id} is available ")


def show_active_orders():
    print("========= 🧾 Active Orders =========")
    order_list = Order.get_all()
    for order in order_list:
        if order.status != "paid":
            print(order)
    print("=====================================")

@safe_db_query
def show_order_detail():
    order_id = int(input("Enter order ID: "))
    order = Order.get_by_id(order_id)
    if order is None:
        print(f"Order {order_id} does not exist")
        return

    print(f"========= 🧾 Order {order.id} =========")
    print("Item\tQuantity\tPrice\tTotal")

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT
            mi.name,
            od.quantity,
            mi.price,
            (mi.price * od.quantity) AS total
        FROM order_details od
        JOIN menu_items mi ON od.item_id = mi.id
        JOIN orders o ON od.order_id = o.id
        WHERE o.id = %s;
    """, (order_id,))

    rows = cursor.fetchall()

    total_order_price = 0
    for row in rows:
        name, quantity, price, total = row
        print(f"{name}\t{quantity}\t{price}\t{total}")
        total_order_price += total

    cursor.close()
    connection.close()
    print(f"Total: {total_order_price}")
    print(f"Status: {order.status}")
    print(f"Table: {order.table_id}")
    print("======================================")


@safe_db_query
def show_daily_sales_report():
    print("========= 📊 Daily Sales =========")

    today = datetime.now().strftime('%Y-%m-%d')
    print(f"Date: {today}")

    connection = get_connection()
    cursor = connection.cursor()

    # Query for today's sales
    cursor.execute("""
        SELECT 
            o.status,
            mi.price * od.quantity AS total
        FROM order_details od
        JOIN menu_items mi ON od.item_id = mi.id
        JOIN orders o ON od.order_id = o.id
        WHERE DATE(o.order_time) = %s;
    """, (today,))

    rows = cursor.fetchall()

    connection.close()

    total_orders = 0
    paid_orders = 0
    total_sales = 0

    for row in rows:
        status = row[0]
        order_total = float(row[1])  # price * quantity

        total_orders += 1
        total_sales += order_total

        if status == "paid":
            paid_orders += 1

    print(f"Total Orders: {total_orders}")
    print(f"Paid Orders: {paid_orders}")
    print(f"Unpaid Orders: {total_orders - paid_orders}")
    print(f"\nTotal Sales: {total_sales:.2f}")
    print("=================================")