from shop.inventory import check_availability

INV = {"KB-100": {"stock": 10}, "HD-300": {"stock": 3}}


def test_in_stock():
    assert check_availability(INV, [{"sku": "KB-100", "qty": 2}]) == []


def test_not_enough_stock():
    problems = check_availability(INV, [{"sku": "HD-300", "qty": 9}])
    assert len(problems) == 1


def test_sku_is_case_and_space_insensitive():
    lines = [{"sku": " kb-100 ", "qty": 2}]
    assert check_availability(INV, lines) == []
