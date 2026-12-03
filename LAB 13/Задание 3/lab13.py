import sys
from collections import deque


class TaskScheduler:
    """Планировщик задач. Структура данных: две очереди deque (срочная и обычная).
    Срочные обслуживаются первыми, внутри каждой очереди порядок FIFO."""

    def __init__(self):
        self.urgent = deque()
        self.normal = deque()
        self.log = []  # творческое задание: журнал операций

    def add(self, task, urgent=False):
        if not task or not task.strip():
            raise ValueError("Название задачи не может быть пустым")
        (self.urgent if urgent else self.normal).append(task)
        self.log.append(("add", task, "urgent" if urgent else "normal"))

    def next_task(self):
        """Следующая задача или None, если очереди пусты."""
        if self.urgent:
            task = self.urgent.popleft()
            self.log.append(("done", task, "urgent"))
            return task
        if self.normal:
            task = self.normal.popleft()
            self.log.append(("done", task, "normal"))
            return task
        return None

    def size(self):
        return len(self.urgent) + len(self.normal)

    def pending(self):
        """Очередь в порядке обслуживания (без изменения очередей)."""
        return list(self.urgent) + list(self.normal)

    def done_count(self):
        return sum(1 for entry in self.log if entry[0] == "done")


def demo():
    scheduler = TaskScheduler()
    print("Пустой планировщик, следующая задача:", scheduler.next_task())
    scheduler.add("Написать отчет")
    scheduler.add("Починить сервер", urgent=True)
    scheduler.add("Отправить письмо")
    scheduler.add("Восстановить базу", urgent=True)
    print("Очередь на обслуживание:", scheduler.pending())
    while scheduler.size():
        print("Обслужена:", scheduler.next_task())
    print("Выполнено задач:", scheduler.done_count())
    print("Журнал операций:")
    for entry in scheduler.log:
        print("  ", entry)


def menu():
    scheduler = TaskScheduler()
    while True:
        print("\n1 - обычная задача  2 - срочная задача  3 - обслужить  4 - показать  0 - выход")
        choice = input("Выбор: ").strip()
        if choice in ("1", "2"):
            try:
                scheduler.add(input("Задача: "), urgent=(choice == "2"))
            except ValueError as error:
                print("Ошибка:", error)
        elif choice == "3":
            task = scheduler.next_task()
            print("Задач нет" if task is None else f"Обслужена: {task}")
        elif choice == "4":
            print(scheduler.pending() or "Очереди пусты")
        elif choice == "0":
            break


if __name__ == "__main__":
    menu() if "menu" in sys.argv else demo()
