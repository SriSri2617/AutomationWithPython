from src.vanerns_vanner.item import Item

class Inventory:
    def __init__(self):
        self.items = {}

    def add_item(self, name, rent_price, amount):
        item_obj = Item(name, rent_price, amount)   #creating a item_obj
        self.items[name] = item_obj                 #Store the obj

    def rent_item(self, item_name):
        if item_name not in self.items:             #Checks the item in inventory
            raise ValueError("Item not found")

        item_obj = self.items[item_name]
        if item_obj.amount <= 0:
            raise ValueError("Item out of stock")

        item_obj.amount -= 1

    def get_amount(self, item_name):
        if item_name not in self.items:
            return 0
        return self.items[item_name].amount



