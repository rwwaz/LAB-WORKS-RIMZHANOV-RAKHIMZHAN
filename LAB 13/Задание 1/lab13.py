import json
import sys


class ShoppingList:
    """Список покупок. Структура данных: list (важен порядок добавления)."""

    def __init__(self):
        self.items = []

    @staticmethod
    def _norm(name):
        return name.strip().lower()

    def add(self, name):
        """Добавить товар. Пустое название -> ValueError, дубликат -> False."""
        if not name or not name.strip():
            raise ValueError("Название товара не может быть пустым")
        if self._norm(name) in [self._norm(i) for i in self.items]:
            return False
        self.items.append(name.strip())
        return True

    def remove(self, name):
        """Удалить товар по названию. Нет такого товара -> False."""
        for item in self.items:
            if self._norm(item) == self._norm(name):
                self.items.remove(item)
                return True
        return False

    def show(self):
        """Копия списка товаров (пустой список, если товаров нет)."""
        return list(self.items)

    # Творческое задание: сохранение и загрузка JSON
    def save_json(self, path):
        with open(path, "w", encoding="utf-8") as f:
            json.dump(self.items, f, ensure_ascii=False, indent=2)

    def load_json(self, path):
        with open(path, encoding="utf-8") as f:
            data = json.load(f)
        if not isinstance(data, list):
            raise ValueError("Файл должен содержать список")
        self.items = [str(x) for x in data]


def print_items(shop):
    items = shop.show()
    if not items:
        print("Список покупок пуст")
    for number, item in enumerate(items, 1):
        print(f"{number}. {item}")


def demo():
    shop = ShoppingList()
    print_items(shop)
    for name in ("Молоко", "Хлеб", "Яйца", "молоко"):
        print(f"Добавить '{name}':", "добавлено" if shop.add(name) else "уже есть в списке")
    print_items(shop)
    print("Удалить 'Хлеб':", shop.remove("Хлеб"))
    print("Удалить 'Сыр':", shop.remove("Сыр"), "(товара нет)")
    print_items(shop)
    shop.save_json("shopping.json")
    other = ShoppingList()
    other.load_json("shopping.json")
    print("Загружено из JSON:", other.show())


def menu():
    shop = ShoppingList()
    while True:
        print("\n1 - добавить  2 - удалить  3 - показать  0 - выход")
        choice = input("Выбор: ").strip()
        if choice == "1":
            try:
                print("Добавлено" if shop.add(input("Товар: ")) else "Уже есть в списке")
            except ValueError as error:
                print("Ошибка:", error)
        elif choice == "2":
            print("Удалено" if shop.remove(input("Товар: ")) else "Такого товара нет")
        elif choice == "3":
            print_items(shop)
        elif choice == "0":
            break


if __name__ == "__main__":
    menu() if "menu" in sys.argv else demo()
