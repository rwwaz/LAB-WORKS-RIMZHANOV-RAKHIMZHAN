def rectangle_area(a, b):
    """Площадь прямоугольника. Стороны - положительные числа, иначе ValueError."""
    for side in (a, b):
        if isinstance(side, bool) or not isinstance(side, (int, float)):
            raise ValueError("Sides must be numbers")
    if a <= 0 or b <= 0:
        raise ValueError("Sides must be positive")
    return a * b
