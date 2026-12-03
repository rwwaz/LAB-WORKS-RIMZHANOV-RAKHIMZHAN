def find_price(catalog, code):
    return catalog.get(code, 0)  # дефект: при отсутствии кода возвращается 0, а не None
