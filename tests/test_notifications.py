import unittest

from notifications import send_notification


class NotificationTests(unittest.TestCase):
    def test_successful_send_reports_recipient_and_status(self):
        result = send_notification("team@example.test", "Build is ready.", lambda recipient, message: True)
        self.assertEqual(result.status, "sent")
        self.assertEqual(result.recipient, "team@example.test")

    def test_transport_failure_is_reported(self):
        def unavailable(recipient, message):
            raise TimeoutError

        result = send_notification("team@example.test", "Build is ready.", unavailable)
        self.assertEqual(result.status, "failed")
        self.assertIsNotNone(result.error)


if __name__ == "__main__":
    unittest.main()
