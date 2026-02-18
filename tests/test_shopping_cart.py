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


class TestStep3TaxCalculation:
    def test_cart_contains_correct_items(self):
        cart = ShoppingCart(tax_rate=12.5)
        dove_soap = Product(name="Dove Soap", unit_price=39.99)
        axe_deo = Product(name="Axe Deo", unit_price=99.99)

        cart.add(dove_soap, quantity=2)
        cart.add(axe_deo, quantity=2)

        assert cart.items[0].product.name == "Dove Soap"
        assert cart.items[0].quantity == 2
        assert cart.items[1].product.name == "Axe Deo"
        assert cart.items[1].quantity == 2

    def test_total_tax_amount_equals_35_00(self):
        cart = ShoppingCart(tax_rate=12.5)
        dove_soap = Product(name="Dove Soap", unit_price=39.99)
        axe_deo = Product(name="Axe Deo", unit_price=99.99)

        cart.add(dove_soap, quantity=2)
        cart.add(axe_deo, quantity=2)

        assert cart.total_tax() == 35.00

    def test_total_price_with_tax_equals_314_96(self):
        cart = ShoppingCart(tax_rate=12.5)
        dove_soap = Product(name="Dove Soap", unit_price=39.99)
        axe_deo = Product(name="Axe Deo", unit_price=99.99)

        cart.add(dove_soap, quantity=2)
        cart.add(axe_deo, quantity=2)

        assert cart.total_price() == 314.96
