import unittest
import tempfile
from pathlib import Path
from unittest.mock import patch
import app as tracker


class JobApplicationTests(unittest.TestCase):

    # Prepare a temporary file for testing
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.test_file = Path(self.temp_dir.name) / "applications.json"

        self.patcher = patch.object(tracker, "DATA_FILE", self.test_file)
        self.patcher.start()

        self.client = tracker.app.test_client()

        self.sample_application = {
            "company": "Test Company",
            "position": "Business Analyst",
            "date": "2026-12-01",
            "status": "Applied",
            "notes": "Test application"
        }

    # Clean up after each test
    def tearDown(self):
        self.patcher.stop()
        self.temp_dir.cleanup()

    # Test that the home page loads
    def test_home_page(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)

    # Test adding an application
    def test_add_application(self):
        response = self.client.post(
            "/", data=self.sample_application,
            follow_redirects=True
        )

        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Test Company", response.data)
        self.assertEqual(len(tracker.load_applications()), 1)

    # Test saving application data
    def test_data_storage(self):
        self.client.post("/", data=self.sample_application)

        self.assertTrue(self.test_file.exists())

        applications = tracker.load_applications()
        self.assertEqual(applications[0]["company"], "Test Company")

    # Test editing an application
    def test_edit_application(self):
        self.client.post("/", data=self.sample_application)

        application_id = tracker.load_applications()[0]["id"]

        response = self.client.get(f"/edit/{application_id}")
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Test Company", response.data)

        updated_application = self.sample_application.copy()
        updated_application["status"] = "Interview"

        response = self.client.post(
            f"/edit/{application_id}",
            data=updated_application,
            follow_redirects=True
        )

        self.assertEqual(response.status_code, 200)

        applications = tracker.load_applications()
        self.assertEqual(len(applications), 1)
        self.assertEqual(applications[0]["status"], "Interview")
        self.assertEqual(applications[0]["id"], application_id)

    # Test deleting an application
    def test_delete_application(self):
        self.client.post("/", data=self.sample_application)

        application_id = tracker.load_applications()[0]["id"]

        response = self.client.post(
            f"/delete/{application_id}",
            follow_redirects=True
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(tracker.load_applications()), 0)

    # Test missing required information
    def test_required_fields(self):
        invalid_application = self.sample_application.copy()
        invalid_application["company"] = ""

        response = self.client.post("/", data=invalid_application)

        self.assertEqual(response.status_code, 400)
        self.assertEqual(len(tracker.load_applications()), 0)

    # Test an application that does not exist
    def test_application_not_found(self):
        response = self.client.get("/edit/invalid-id")
        self.assertEqual(response.status_code, 404)

        response = self.client.post("/delete/invalid-id")
        self.assertEqual(response.status_code, 404)


if __name__ == "__main__":
    unittest.main()