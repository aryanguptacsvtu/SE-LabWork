class ItemNotFoundError(Exception):
    """Custom exception raised when an item is not in the cart."""
    pass

class ShoppingCart:
    def __init__(self):
        self.items = {}  # Dictionary to hold item names and quantities

    def add_item(self, item_name, quantity=1):
        if item_name in self.items:
            self.items[item_name] += quantity
        else:
            self.items[item_name] = quantity

    def remove_item(self, item_name):
        if item_name not in self.items:
            raise ItemNotFoundError(f"Cannot remove '{item_name}': not found in cart.")
        del self.items[item_name]

    def get_total_items(self):
        return sum(self.items.values())