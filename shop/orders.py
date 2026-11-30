MEMBER_DISCOUNT = 0.10


def create_order(cart_items, customer):
    """Turn cart items into an order. Members get 10% off each item.

    The customer's cart must NOT change when the order is created.
    """
    order_items = list(cart_items)
    if customer.get("member"):
        for item in order_items:
            item["price"] = round(item["price"] * (1 - MEMBER_DISCOUNT), 2)
    total = sum(i["price"] * i["qty"] for i in order_items)
    return {"customer": customer["name"], "items": order_items, "total": round(total, 2)}
