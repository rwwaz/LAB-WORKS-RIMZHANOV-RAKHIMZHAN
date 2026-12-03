import sys

PAIRS = {")": "(", "]": "[", "}": "{"}
OPENING = set(PAIRS.values())


def first_error_index(text):
    """Индекс первой ошибки в скобочной последовательности или None, если все верно.
    Стек: list с append()/pop(). Словарь PAIRS сопоставляет закрывающую скобку открывающей."""
    stack = []  # хранит пары (скобка, позиция)
    for index, char in enumerate(text):
        if char in OPENING:
            stack.append((char, index))
        elif char in PAIRS:
            if not stack or stack.pop()[0] != PAIRS[char]:
                return index  # лишняя или не та закрывающая скобка
    if stack:
        return stack[-1][1]  # незакрытая открывающая скобка
    return None


def is_balanced(text):
    return first_error_index(text) is None


def report(text):
    index = first_error_index(text)
    if index is None:
        return f"'{text}': последовательность правильная"
    return f"'{text}': ошибка в позиции {index}"


def demo():
    for sample in ["()[]{}", "{[()]}", "", "([)]", "((", ")", "a(b)c"]:
        print(report(sample))


def menu():
    while True:
        text = input("Введите строку со скобками (пусто - выход): ")
        if not text:
            break
        print(report(text))


if __name__ == "__main__":
    menu() if "menu" in sys.argv else demo()
