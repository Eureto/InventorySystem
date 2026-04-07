class InventoryException(Exception):
    """Base exception for all inventory operations."""
    def __init__(self, message: str):
        super().__init__(message)

class ItemNotFoundException(InventoryException):
    """Raised when an item ID cannot be located."""
    def __init__(self, message: str, item_id: str):
        super().__init__(message)
        self.item_id = item_id
    
class DuplicateItemException(InventoryException):
    """Raised when attempting to add an item with an existing ID."""
    def __init__(self, message: str, item_id: str):
        super().__init__(message)
        self.item_id = item_id
    
class InvalidValueException(InventoryException):
    """Raised when price or quantity is set to a negative value."""
    def __init__(self, message: str, item_id: str):
        super().__init__(message)
        self.item_id = item_id


    
