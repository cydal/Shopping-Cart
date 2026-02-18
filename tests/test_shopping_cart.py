from cart.product import Product
from cart.shopping_cart import ShoppingCart


class TestStep1AddProductsToCart:
    def test_cart_contains_five_dove_soaps(self):
        cart = ShoppingCart()
        dove_soap = Product(name="Dove Soap", unit_price=39.99)

        cart.add(dove_soap, quantity=5)

        assert cart.items[0].product.name == "Dove Soap"
        assert cart.items[0].product.unit_price == 39.99
        assert cart.items[0].quantity == 5

    def test_cart_total_equals_199_95(self):
        cart = ShoppingCart()
        dove_soap = Product(name="Dove Soap", unit_price=39.99)

        cart.add(dove_soap, quantity=5)

        assert cart.total_price() == 199.95


class TestStep2AddSameProductAgain:
    def test_cart_contains_eight_dove_soaps_after_two_additions(self):
        cart = ShoppingCart()
        dove_soap = Product(name="Dove Soap", unit_price=39.99)

        cart.add(dove_soap, quantity=5)
        cart.add(dove_soap, quantity=3)

        assert len(cart.items) == 1
        assert cart.items[0].product.name == "Dove Soap"
        assert cart.items[0].product.unit_price == 39.99
        assert cart.items[0].quantity == 8

    def test_cart_total_equals_319_92_after_two_additions(self):
        cart = ShoppingCart()
        dove_soap = Product(name="Dove Soap", unit_price=39.99)

        cart.add(dove_soap, quantity=5)
        cart.add(dove_soap, quantity=3)

        assert cart.total_price() == 319.92
