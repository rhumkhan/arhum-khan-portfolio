"""Basic tests for the portfolio and the Azure deployment health endpoint."""

import unittest
from urllib import response

from app import app


class PortfolioAppTests(unittest.TestCase):
    def setUp(self):
        app.config.update(TESTING=True)
        self.client = app.test_client()

    def test_homepage_returns_success(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Muhammad Arhum Khan", response.data)
        self.assertIn(b"Data Scientist", response.data)

    def test_resume_sections_are_present(self):
        response = self.client.get("/")
        page = response.data.lower()

        for section in (
            b"experience",
            b"certifications",
            b"selected work",
            b"education"
        ):
            self.assertIn(section, page)

    def test_projects_and_credentials_are_present(self):
        response = self.client.get("/")
        self.assertIn(b"Sentinel", response.data)
        self.assertIn(b"ScentHunt AI", response.data)
        self.assertIn(b"Applied Machine Learning", response.data)

    def test_health_endpoint_returns_ok(self):
        response = self.client.get("/health")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json()["status"], "ok")
        self.assertEqual(response.get_json()["application"], "muhammad-arhum-khan-portfolio")


if __name__ == "__main__":
    unittest.main()
