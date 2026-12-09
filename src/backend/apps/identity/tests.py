from django.db import connection
from django.test import SimpleTestCase, TestCase


class HealthTests(SimpleTestCase):
    def test_health_returns_ok_without_internal_details(self):
        response = self.client.get("/health")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"status": "ok"})


class DatabaseTests(TestCase):
    def test_uses_postgresql(self):
        self.assertEqual(connection.vendor, "postgresql")
