# product_model.py
class Product:
    def __init__(self, product_id, name, price, quantity):
        self.product_id = product_id  # changed name
        self.name = name
        self.price = price
        self.quantity = quantity

    def get_total_value(self):
        return self.price * self.quantity

    def __str__(self):
        return f"{self.product_id:<8} {self.name:<15} {self.price:<10.2f} {self.quantity:<10}"
