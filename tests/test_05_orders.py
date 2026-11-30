from shop.cart import Cart
from shop.orders import create_order


def test_member_gets_discount():
    cart = Cart()
    cart.add("Keyboard", 100.0, 1)
    order = create_order(cart.items, {"name": "Alice", "member": True})
    assert order["total"] == 90.0


def test_non_member_pays_full_price():
    cart = Cart()
    cart.add("Keyboard", 100.0, 1)
    order = create_order(cart.items, {"name": "Bob", "member": False})
    assert order["total"] == 100.0


def test_creating_order_does_not_change_cart():
    cart = Cart()
    cart.add("Keyboard", 100.0, 1)
    create_order(cart.items, {"name": "Alice", "member": True})
    assert cart.total() == 100.0
