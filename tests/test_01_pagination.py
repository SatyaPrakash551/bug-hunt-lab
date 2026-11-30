from shop.pagination import paginate

ITEMS = list(range(12))


def test_first_page():
    assert paginate(ITEMS, page=1, per_page=5) == [0, 1, 2, 3, 4]


def test_last_partial_page():
    assert paginate(ITEMS, page=3, per_page=5) == [10, 11]
