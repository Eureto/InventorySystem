from Item_Base import Item

class Electronics(Item):
    __slots__ = ('_warranty_months',)

    @property
    def warranty_months(self) -> int:
        return self._warranty_months

    @warranty_months.setter
    def warranty_months(self, value: int) -> None:
        self._warranty_months = value

    def __init__(self, item_id: str, name: str, quantity: int, price: float, warranty_months: int):
        super().__init__(item_id, name, quantity, price)
        self._warranty_months = warranty_months

    def display(self) -> str:
        return f"[{self.category()}] ID: {self.item_id} | Name: {self.name} | Qty: {self.quantity} | Price: {self.price} | Warranty: {self.warranty_months} months"

    def category(self) -> str:
        return "Electronics"
