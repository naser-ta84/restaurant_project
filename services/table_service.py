from models.table import Table
from utils.validators import safe_int, safe_service


def show_tables_status():
    """
    Fucntion to show tables status
    """
    table_status = Table.get_all()

    print("========= 🪑 Tables =========")
    for table in table_status:
        print(table)
    print("=============================")

@safe_service
def update_table_status():
    print("Updating table status")

    target_table_id = safe_int("Enter Target Table ID: ",allow_zero=True)
    table = Table.get_by_id(target_table_id)

    if table is not None:
        new_status = input("Enter New Table Status (available/occupied): ")
        if new_status.lower() == "available" or new_status.lower() == "occupied":
            table.update_status(new_status)
            print("Table {} has been updated".format(table.id))
        else:
            print("Invalid input")
    else:
        print("No such table with ID {}".format(target_table_id))

@safe_service
def add_table():
    table_status = input("Enter New Table Status: ")
    tmpTable = Table(table_status)
    tmpTable.save()
    print("Table {} has been added".format(tmpTable.id))

@safe_service
def delete_table():
    id = safe_int("Enter Target Table ID: ", allow_zero=True)
    tmpTable = Table.get_by_id(id)
    if tmpTable is not None:
        tmpTable.delete()
        print("Table {} has been deleted".format(id))
    else:
        print("No such table with ID {}".format(id))