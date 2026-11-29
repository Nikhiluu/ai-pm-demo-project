import unittest

from dashboard import build_dashboard


class DashboardTests(unittest.TestCase):
    def test_pending_tasks_are_derived(self):
        result = build_dashboard("Demo", "In Progress", 8, 3)
        self.assertEqual(result["pending_tasks"], 5)

    def test_invalid_task_counts_are_rejected(self):
        with self.assertRaises(ValueError):
            build_dashboard("Demo", "In Progress", 2, 3)


if __name__ == "__main__":
    unittest.main()
