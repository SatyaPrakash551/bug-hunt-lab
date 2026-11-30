from shop.pricing import bulk_discount_percent, price_with_bulk


def test_no_discount_under_five():
    assert bulk_discount_percent(4) == 0


def test_five_percent_tier():
    assert bulk_discount_percent(7) == 5


def test_ten_percent_tier():
    assert bulk_discount_percent(12) == 10


def test_price_with_bulk():
    assert price_with_bulk(10.0, 12) == 108.0
