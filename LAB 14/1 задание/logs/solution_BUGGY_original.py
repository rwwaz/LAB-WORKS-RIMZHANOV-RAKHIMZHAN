def rectangle_area(a, b):
    if a <= 0 or b <= 0:
        raise ValueError("Sides must be positive")
    return a + b  # дефект: сложение вместо умножения
