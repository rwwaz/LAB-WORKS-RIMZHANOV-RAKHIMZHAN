def find_price(catalog, code):
    """Цена товара по коду или None, если кода нет.
    Код ищется без учета регистра и лишних пробелов."""
    if code in catalog:
        return catalog[code]
    wanted = str(code).strip().upper()
    for key, price in catalog.items():
        if str(key).strip().upper() == wanted:
            return price
    return None
