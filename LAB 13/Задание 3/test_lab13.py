import unittest

from lab13 import TaskScheduler


class TaskSchedulerTests(unittest.TestCase):
    def setUp(self):
        self.scheduler = TaskScheduler()

    def test_fifo_in_normal_queue(self):
        self.scheduler.add("A")
        self.scheduler.add("B")
        self.assertEqual(self.scheduler.next_task(), "A")
        self.assertEqual(self.scheduler.next_task(), "B")

    def test_urgent_first(self):
        self.scheduler.add("обычная")
        self.scheduler.add("срочная", urgent=True)
        self.assertEqual(self.scheduler.next_task(), "срочная")
        self.assertEqual(self.scheduler.next_task(), "обычная")

    def test_fifo_in_urgent_queue(self):
        self.scheduler.add("U1", urgent=True)
        self.scheduler.add("U2", urgent=True)
        self.assertEqual(self.scheduler.pending(), ["U1", "U2"])

    def test_empty_scheduler(self):
        self.assertIsNone(self.scheduler.next_task())
        self.assertEqual(self.scheduler.size(), 0)

    def test_duplicate_tasks_kept(self):
        self.scheduler.add("A")
        self.scheduler.add("A")
        self.assertEqual(self.scheduler.size(), 2)
        self.assertEqual(self.scheduler.next_task(), "A")
        self.assertEqual(self.scheduler.next_task(), "A")

    def test_normal_served_after_urgent_empty(self):
        self.scheduler.add("N")
        self.scheduler.add("U", urgent=True)
        self.scheduler.next_task()
        self.scheduler.add("U2", urgent=True)
        self.assertEqual(self.scheduler.next_task(), "U2")
        self.assertEqual(self.scheduler.next_task(), "N")

    def test_empty_task_rejected(self):
        with self.assertRaises(ValueError):
            self.scheduler.add("")

    def test_log(self):
        self.scheduler.add("A")
        self.scheduler.next_task()
        self.scheduler.next_task()  # пустая очередь, в журнал не пишется
        self.assertEqual(self.scheduler.log, [("add", "A", "normal"), ("done", "A", "normal")])
        self.assertEqual(self.scheduler.done_count(), 1)


if __name__ == "__main__":
    unittest.main()
