from abc import ABC, abstractmethod
from Exceptions import InvalidValueException
 
class Item(ABC):
    __slots__ = ('_item_id', '_name', '_quantity', '_price')

    def __init__(self, item_id: str, name: str, quantity: int, price: float):
        self._item_id = item_id
        self._name = name
        self._quantity = quantity
        self._price = price

    @property
    def item_id(self) -> str:
        return self._item_id

    @item_id.setter
    def item_id(self, value: str) -> None:
        self._item_id = value 

    @property
    def name(self) -> str:
        return self._name

    @name.setter
    def name(self, value: str) -> None:
        self._name = value

    @property
    def quantity(self) -> int:
        return self._quantity

    @quantity.setter
    def quantity(self, value: int) -> None:
        if value < 0:
            raise InvalidValueException(f"Quantity cannot be negative: {value}", self._item_id)
        self._quantity = value

    @property
    def price(self) -> float:
        return self._price

    @price.setter
    def price(self, value: float) -> None:
        if value < 0:
            raise InvalidValueException(f"Price cannot be negative: {value}", self._item_id)
        self._price = value
    
    
    def __repr__(self) -> str:
        return f"{self.__class__.__name__}(item_id='{self._item_id}', name='{self._name}', quantity={self._quantity}, price={self._price})"

    def __str__(self) -> str:
        return f"[{self.category()}] {self._name} (ID: {self._item_id})"

    @abstractmethod
    def display(self) -> str:
        pass

    @abstractmethod
    def category(self) -> str:
        pass
