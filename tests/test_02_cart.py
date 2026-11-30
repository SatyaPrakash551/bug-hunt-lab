from shop.cart import Cart


def test_new_cart_is_empty():
    assert Cart().items == []


def test_carts_are_independent():
    a = Cart()
    a.add("Keyboard", 50, 1)
    b = Cart()
    assert b.items == []
    assert b.total() == 0
