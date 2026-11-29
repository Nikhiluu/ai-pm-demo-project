import unittest

from login import login


class LoginTests(unittest.TestCase):
    def setUp(self):
        self.verify = lambda username, password: username == "demo" and password == "correct-password"

    def test_valid_credentials_return_success(self):
        result = login(" demo ", "correct-password", self.verify)
        self.assertEqual(result["status_code"], 200)

    def test_invalid_credentials_return_unauthorized(self):
        result = login("demo", "wrong-password", self.verify)
        self.assertEqual(result["status_code"], 401)

    def test_missing_username_or_password_is_rejected(self):
        self.assertEqual(login("", "password", self.verify)["status_code"], 400)
        self.assertEqual(login("demo", "", self.verify)["status_code"], 400)

    def test_verifier_failure_returns_service_unavailable(self):
        def unavailable(username, password):
            raise TimeoutError

        self.assertEqual(login("demo", "password", unavailable)["status_code"], 503)


if __name__ == "__main__":
    unittest.main()
