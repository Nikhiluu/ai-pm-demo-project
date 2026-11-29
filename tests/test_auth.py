import unittest

from auth import authenticate_user


class AuthenticationTests(unittest.TestCase):
    def setUp(self):
        self.verify = lambda username, password: username == "demo" and password == "correct-password"

    def test_successful_authentication(self):
        result = authenticate_user("demo", "correct-password", self.verify)
        self.assertTrue(result.authenticated)
        self.assertEqual(result.status_code, 200)

    def test_missing_values_are_reported(self):
        self.assertEqual(authenticate_user(None, "secret", self.verify).status_code, 400)
        self.assertEqual(authenticate_user("demo", None, self.verify).status_code, 400)

    def test_invalid_credentials_are_rejected(self):
        result = authenticate_user("demo", "incorrect", self.verify)
        self.assertFalse(result.authenticated)
        self.assertEqual(result.status_code, 401)


if __name__ == "__main__":
    unittest.main()
