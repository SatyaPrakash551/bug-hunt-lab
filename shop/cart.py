class Cart:
    """A very small shopping cart."""

    def __init__(self, items= None):
        self.items = items if items is not None else []

    def add(self, name, price, qty=1):
        self.items.append({"name": name, "price": price, "qty": qty})

    def total(self):
        return round(sum(i["price"] * i["qty"] for i in self.items), 2)
