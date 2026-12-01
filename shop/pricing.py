def bulk_discount_percent(qty):
    """5+ items -> 5% off, 10+ items -> 10% off."""
    if qty >= 10:
        return 10
    elif qty >= 5:
        return 5
    return 0


def price_with_bulk(unit_price, qty):
    percent = bulk_discount_percent(qty)
    return round(unit_price * qty * (1 - percent / 100), 2)

print(price_with_bulk(10.0, 12))
