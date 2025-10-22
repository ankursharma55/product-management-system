"""
Custom Exceptions
-----------------
exceptions.py
Defines custom exceptions for product management system.
"""

class DuplicateProductIDError(Exception):
    """Raised when trying to add a product with an existing ID."""
    def __init__(self, product_id):
        super().__init__(f"Product with ID {product_id} already exists.")


class ProductNotFoundError(Exception):
    """Raised when trying to access a product that doesn’t exist."""
    def __init__(self, product_id):
        super().__init__(f"Product with ID {product_id} was not found.")
