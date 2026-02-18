from decimal import Decimal, ROUND_HALF_UP
from cart.product import Product


class CartItem:
    def __init__(self, product: Product, quantity: int):
        self.product = product
        self.quantity = quantity


class ShoppingCart:
    def __init__(self):
        self.items: list[CartItem] = []

    def add(self, product: Product, quantity: int):
        for item in self.items:
            if item.product.name == product.name:
                item.quantity += quantity
                return
        self.items.append(CartItem(product, quantity))

    def total_price(self) -> float:
        total = sum(
            Decimal(str(item.product.unit_price)) * item.quantity
            for item in self.items
        )
        return float(total.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))
