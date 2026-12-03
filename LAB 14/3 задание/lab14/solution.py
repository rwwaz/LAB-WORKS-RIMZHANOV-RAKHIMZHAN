def cart_total(items, discount=0):
    """Сумма корзины: сумма price * qty, затем скидка discount (0-100 %).
    price >= 0, qty - положительное целое, иначе ValueError."""
    if not 0 <= discount <= 100:
        raise ValueError("Invalid discount")
    total = 0
    for price, qty in items:
        if price < 0 or not isinstance(qty, int) or qty <= 0:
            raise ValueError("Invalid item")
        total += price * qty
    return total * (100 - discount) / 100
