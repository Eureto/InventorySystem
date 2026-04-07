from Item_Base import Item

class Grocery(Item):
    __slots__ = ('_expiration_date',)

    def __init__(self, item_id: str, name: str, quantity: int, price: float, expiration_date: str):
        super().__init__(item_id, name, quantity, price)
        self._expiration_date = expiration_date

    @property
    def expiration_date(self) -> str:
        return self._expiration_date

    @expiration_date.setter
    def expiration_date(self, value: str) -> None:
        self._expiration_date = value

    def display(self) -> str:
        return f"[{self.category()}] ID: {self.item_id} | Name: {self.name} | Qty: {self.quantity} | Price: {self.price} | Expires: {self.expiration_date}"

    def category(self) -> str:
        return "Grocery"
