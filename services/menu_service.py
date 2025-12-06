from models.menu_item import MenuItem
from utils.validators import *


@safe_service
def add_menu_item():
    """
    Function that adds a new menu item
    """
    print("Adding menu item")

    name = input("Enter name of menu item: ")
    price = safe_int("Enter price of menu item: ")

    menu_item = MenuItem(name, price)
    menu_item.save()

    print("Menu item {} has been added".format(menu_item.id))


@safe_service
def edit_menu_item_price():
    """
    Function that updates the price of a menu item
    """
    print("Editing menu item price")
    id =  safe_int("Enter id of menu item: ",allow_zero=True)
    menu_item = MenuItem.get_by_id(id)

    if menu_item is not None:
        new_price = safe_float("Enter new price of menu item: ")
        menu_item.update_price(new_price)
        print("Menu item {} price has been updated".format(id))
    else:
        print("No such menu item with id {}".format(id))

@safe_service
def delete_menu_item():
    """
    Function that deletes a menu item
    """
    print("Deleting menu item")
    id = safe_int("Enter id of menu item: ")
    menu_item = MenuItem.get_by_id(id)
    if menu_item is not None:
        menu_item.delete()
        print("Menu item {} has been deleted".format(id))
    else:
        print("No such menu item with id {}".format(id))

def show():
    """
    Function that shows the menu items
    """
    print("Showing menu items")
    menu_items = MenuItem.get_all()

    print("\n========= 📋 MENU =========")
    for menu_item in menu_items:
        print(menu_item)
    print("=============================")

