import unittest

from authentication import verify_credentials

class TestAuthentication(unittest.TestCase):
    """
    Test the authentication functionality.
    """

    def test_correct_credentials(self):
        """
        Check that the correct username and password are accepted.
        """
        result = verify_credentials("user123", "Givemetheykey123")

        self.assertTrue(result)

    def test_incorrect_credentials(self):
        """
        Check that incorrect login details are rejected.
        """
        result = verify_credentials("wronguser", "wrongpassword")

        self.assertFalse(result)