from shop.reports import top_sellers

SALES = [
    {"sku": "MS-200", "qty": 12},
    {"sku": "KB-100", "qty": 7},
    {"sku": "MS-200", "qty": 18},
    {"sku": "HD-300", "qty": 5},
    {"sku": "KB-100", "qty": 5},
]


def test_top_two_sellers():
    assert top_sellers(SALES, n=2) == [("MS-200", 30), ("KB-100", 12)]


def test_top_one_seller():
    assert top_sellers(SALES, n=1) == [("MS-200", 30)]
