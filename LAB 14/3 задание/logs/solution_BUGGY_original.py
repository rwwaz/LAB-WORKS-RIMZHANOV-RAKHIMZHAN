def cart_total(items):
    total = 0
    for price, qty in items:
        if price < 0 or not isinstance(qty, int) or qty <= 0:
            raise ValueError("Invalid item")
        total = price * qty  # дефект: присваивание вместо накопления (+=)
    return total
