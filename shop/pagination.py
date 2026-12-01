def paginate(items, page, per_page=5):
    """Return the items for a 1-based page number.

    paginate([0..11], page=1, per_page=5) -> [0, 1, 2, 3, 4]
    [0,1,2,3,4,5,6,7,8,9,10,11]
    """
    start = (page-1) * per_page
    end = start + per_page
    return items[start:end]
