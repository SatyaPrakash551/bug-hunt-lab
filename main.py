"""End-to-end demo of the shop. Run it: python main.py"""
from shop.cart import Cart
from shop.data import INVENTORY, SALES
from shop.inventory import check_availability
from shop.orders import create_order
from shop.pagination import paginate
from shop.pricing import price_with_bulk
from shop.reports import top_sellers


def main():
    print("== Catalogue, page 1 ==")
    catalogue = sorted(INVENTORY)
    print(paginate(catalogue, page=1, per_page=2))

    print("\n== Bulk price: 12 mice ==")
    print(price_with_bulk(INVENTORY["MS-200"]["price"], 12))

    print("\n== Alice's cart ==")
    alice = Cart()
    alice.add("Keyboard", 100.00, 1)
    print("Alice total:", alice.total())

    print("\n== Bob's cart (should be empty) ==")
    bob = Cart()
    print("Bob items:", bob.items)

    print("\n== Alice checks out (member) ==")
    order = create_order(alice.items, {"name": "Alice", "member": True})
    print("Order total:", order["total"])
    print("Alice cart total afterwards (should still be 100.0):", alice.total())

    print("\n== Stock check ==")
    lines = [{"sku": "kb-100", "qty": 2}, {"sku": "hd-300", "qty": 1}]
    print("Problems:", check_availability(INVENTORY, lines))

    print("\n== Top sellers ==")
    print(top_sellers(SALES, n=2))


if __name__ == "__main__":
    main()
