# Student: Min Thu Kha | Student ID: 6705140031
import pytest

from cart import ShoppingCart


class TestShoppingCart:
    def test_new_cart_has_no_items(self):
        cart = ShoppingCart()
        assert cart.count() == 0

    def test_new_cart_total_is_zero(self):
        cart = ShoppingCart()
        assert cart.total() == 0

    def test_adding_item_increases_count(self):
        cart = ShoppingCart()
        cart.add("Notebook", 45)
        assert cart.count() == 1

    def test_total_adds_item_prices(self):
        cart = ShoppingCart()
        cart.add("Notebook", 45)
        cart.add("Pen", 12.5)
        assert cart.total() == pytest.approx(57.5)

    def test_negative_price_is_rejected(self):
        cart = ShoppingCart()
        with pytest.raises(ValueError, match="negative"):
            cart.add("Notebook", -1)
