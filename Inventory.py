import csv
import functools
from datetime import datetime
from typing import Dict, Iterator
from Item_Base import Item
from Exceptions import ItemNotFoundException, DuplicateItemException, InventoryException
from Electronics import Electronics
from Grocery import Grocery

def log_operation(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start_time = datetime.now()
        print(f"[{start_time.strftime('%Y-%m-%d %H:%M:%S')}] Calling {func.__name__}...")
        result = func(*args, **kwargs)
        duration = (datetime.now() - start_time).total_seconds()
        print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] {func.__name__} completed in {duration:.4f}s")
        return result
    return wrapper

class Inventory:
    def __init__(self) -> None:
        self._items: Dict[str, Item] = {}

    @log_operation
    def add_item(self, item: Item) -> None:
        if item.item_id in self._items:
            raise DuplicateItemException(f"ID '{item.item_id}' already exists.", item.item_id)
        self._items[item.item_id] = item

    @log_operation
    def remove_item(self, item_id: str) -> None:
        try:
            del self._items[item_id]
        except KeyError as e:
            raise ItemNotFoundException(f"ID: '{item_id}' not found.", item_id) from e

    @log_operation
    def update_quantity(self, item_id: str, quantity: int) -> None:
        if item_id not in self._items:
            raise ItemNotFoundException(f"ID: '{item_id}' not found.", item_id)
        self._items[item_id].quantity = quantity

    def display_inventory(self) -> None:
        display_list = [item.display() for item in self._items.values()]
        for line in display_list:
            print(line)

    def __len__(self) -> int:
        return len(self._items)

    def __contains__(self, item_id: str) -> bool:
        return item_id in self._items

    def __iter__(self) -> Iterator[Item]:
        return iter(self._items.values())

    def items_by_category(self, category: str):
        """Yields items matching the given category."""
        for item in self._items.values():
            if item.category() == category:
                yield item

    @classmethod
    def from_list(cls, items: list[Item]) -> "Inventory":
        inventory = cls()
        for item in items:
            inventory.add_item(item)
        return inventory

    @staticmethod
    def is_valid_id(item_id: str) -> bool:
        return isinstance(item_id, str) and len(item_id) > 0


    def read_from_file(self, filename: str) -> None:
        """Populates the inventory from a CSV file."""
        try:
            with open(filename, mode='r', encoding='utf-8', newline='') as file:
                reader = csv.DictReader(file)
                for row in reader:
                    category = row['category']
                    item_id = row['item_id']
                    name = row['name']
                    quantity = int(row['quantity'])
                    price = float(row['price'])
                    extra = row['extra'] #In our cases extra means warianty_months or expiration_date

                    if category == "Electronics":
                        item = Electronics(item_id, name, quantity, price, int(extra))#extra = warianty_months
                    elif category == "Grocery":
                        item = Grocery(item_id, name, quantity, price, extra)#extra = expiration_date
                    else:
                        continue
                    
                    self.add_item(item)
        except OSError as e:
            raise InventoryException(f"Failed to open file '{filename}': {e}")

    def write_to_file(self, filename: str) -> None:
        """Saves the inventory to a CSV file."""
        fieldnames = ['item_id', 'category', 'name', 'quantity', 'price', 'extra']
        try:
            with open(filename, mode='w', encoding='utf-8', newline='') as file:
                writer = csv.DictWriter(file, fieldnames=fieldnames)
                writer.writeheader()
                for item in self._items.values():
                    # Determine the 'extra' field based on specific item attributes
                    extra = ""
                    if isinstance(item, Electronics):
                        extra = item.warranty_months
                    elif isinstance(item, Grocery):
                        extra = item.expiration_date

                    writer.writerow({
                        'item_id': item.item_id,
                        'category': item.category(),
                        'name': item.name,
                        'quantity': item.quantity,
                        'price': item.price,
                        'extra': extra
                    })
        except OSError as e:
            raise InventoryException(f"Failed to write file '{filename}': {e}")