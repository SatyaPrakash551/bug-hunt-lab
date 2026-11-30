def check_availability(inventory, lines):
    """Return a list of problems (empty list means everything is in stock)."""
    problems = []
    for line in lines:
        stock = inventory[line["sku"]]["stock"]
        if line["qty"] > stock:
            problems.append(f"{line['sku']}: wanted {line['qty']}, only {stock} left")
    return problems
