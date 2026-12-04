import unittest

from app import response_for


class EndpointTests(unittest.TestCase):
    def test_health_endpoint(self):
        self.assertEqual(response_for("/health"), (200, {"status": "ok"}))

    def test_home_endpoint(self):
        self.assertEqual(
            response_for("/"),
            (200, {"message": "Hello from the local service"}),
        )


if __name__ == "__main__":
    unittest.main()
