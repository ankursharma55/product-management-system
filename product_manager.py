"""
Product Manager
---------------
product_manager.py
Handles adding, updating, removing, and listing products.
"""

from exceptions import DuplicateProductIDError, ProductNotFoundError

class ProductManager:
    def __init__(self):
        # store products in a dict like {product_id: Product}
        self.products = {}

    def add_product(self, product):
        # don't allow same id twice
        if product.id in self.products:
            # pass the actual id into the exception (so message is clear)
            raise DuplicateProductIDError(product.id)
        self.products[product.id] = product

    def update_product(self, product_id, name=None, price=None, category=None):
        # make sure the product exists first
        if product_id not in self.products:
            raise ProductNotFoundError(product_id)

        p = self.products[product_id]

        # update only if new values are provided
        if name is not None:
            p.name = name
        if price is not None:
            p.price = price
        if category is not None:
            p.category = category

    def remove_product(self, product_id):
        # check before deleting
        if product_id not in self.products:
            raise ProductNotFoundError(product_id)
        del self.products[product_id]

    def list_products(self):
        # return list so caller can print or loop
        return list(self.products.values())
