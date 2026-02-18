from decimal import Decimal, ROUND_HALF_UP
from cart.product import Product


class CartItem:
    def __init__(self, product: Product, quantity: int):
        self.product = product
        self.quantity = quantity


class ShoppingCart:
    def __init__(self, tax_rate: float = 0):
        self.items: list[CartItem] = []
        self.tax_rate = Decimal(str(tax_rate))

    def add(self, product: Product, quantity: int):
        for item in self.items:
            if item.product.name == product.name:
                item.quantity += quantity
                return
        self.items.append(CartItem(product, quantity))

    def _subtotal(self) -> Decimal:
        return sum(
            Decimal(str(item.product.unit_price)) * item.quantity
            for item in self.items
        )

    def total_tax(self) -> float:
        tax = self._subtotal() * self.tax_rate / Decimal("100")
        return float(tax.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))

    def total_price(self) -> float:
        total = self._subtotal() + self._subtotal() * self.tax_rate / Decimal("100")
        return float(total.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))
