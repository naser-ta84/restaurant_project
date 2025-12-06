import services.table_service as table_service
import services.menu_service as menu_service
import services.order_service as order_service
from utils.validators import safe_int, safe_service


@safe_service
def manage_tables_menu():
    while True:
        print("========= Table Management Menu ==========")
        print("0)Exit"
              "\n1)Add Table"
              "\n2)Update Table"
              "\n3)Delete Table"
              "\n4)Show Tables")
        option = safe_int("Enter your choice: ",allow_zero=True)
        if option == 0:
            print("EXITING...")
            return
        elif option == 1:
            table_service.add_table()
        elif option == 2:
            table_service.update_table_status()
        elif option == 3:
            table_service.delete_table()
        elif option == 4:
            table_service.show_tables_status()

@safe_service
def manage_menu_service():
    while True:
        print("========= Menu Service ==========")
        print("0)Exit"
              "\n1)Add Menu Item"
              "\n2)Update Menu Item Price"
              "\n3)Delete Menu Item"
              "\n4)Show Menu Items")
        option = safe_int("Enter your choice: ")
        if option == 0:
            print("EXITING...")
            return
        elif option == 1:
            menu_service.add_menu_item()
        elif option == 2:
            menu_service.edit_menu_item_price()
        elif option == 3:
            menu_service.delete_menu_item()
        elif option == 4:
            menu_service.show()
        else:
            print("Invalid choice")

@safe_service
def main_menu():
    while True:
        print("========= Main Menu ==========")
        print("0)Exit"
              "\n1)Show Menu Items"
              "\n2)Show Table Status"
              "\n3)Add new Order"
              "\n4)Update Order Status"
              "\n5)View Order Details & Total Price"
              "\n6)Show Daily Sales Report"
              "\n7)Manage Table"
              "\n8)Manage Menu Items")
        option = safe_int("Enter your choice: ",allow_zero=True)
        if option == 0:
            print("EXITING...")
            return
        elif option == 1:
            menu_service.show()
        elif option == 2:
            table_service.show_tables_status()
        elif option == 3:
            order_service.add_order()
        elif option == 4:
            order_service.update_order_status()
        elif option == 5:
            order_service.show_order_detail()
        elif option == 6:
            order_service.show_daily_sales_report()
        elif option == 7:
            manage_tables_menu()
        elif option == 8:
            manage_menu_service()
        else:
            print("Invalid choice")


if __name__ == "__main__":
    main_menu()


