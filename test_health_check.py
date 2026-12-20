import unittest

from health_check import classify_http_status, first_checks, latency_band


class HealthCheckTests(unittest.TestCase):
    def test_http_classification(self):
        self.assertEqual(classify_http_status(200), "healthy")
        self.assertEqual(classify_http_status(403), "auth-or-permission")
        self.assertEqual(classify_http_status(429), "rate-limit")
        self.assertEqual(classify_http_status(503), "server-or-dependency-failure")

    def test_latency_bands(self):
        self.assertEqual(latency_band(120), "normal")
        self.assertEqual(latency_band(850), "watch")
        self.assertEqual(latency_band(2500), "slow")
        self.assertEqual(latency_band(5000), "incident-candidate")

    def test_first_checks_database(self):
        checks = first_checks("database")
        self.assertIn("verify security group source", checks)


if __name__ == "__main__":
    unittest.main()
