import pathlib
import unittest

from app import app

STATIC = pathlib.Path(__file__).parent / "static"
VALID = {"name": "Asha Verma", "bio": "Engineering student.", "image_url": "https://example.com/a.jpg"}


class ProfileTests(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()

    def post(self, payload):
        return self.client.post("/profile", json=payload)

    def test_valid_profile_returns_200(self):
        response = self.post(VALID)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json(), VALID)

    def test_missing_name_returns_400(self):
        for payload in ({**VALID, "name": ""}, {**VALID, "name": "   "}, {"bio": "x", "image_url": VALID["image_url"]}):
            response = self.post(payload)
            self.assertEqual(response.status_code, 400)
            self.assertIn("error", response.get_json())

    def test_missing_bio_returns_400(self):
        self.assertEqual(self.post({**VALID, "bio": ""}).status_code, 400)

    def test_bio_over_300_returns_400(self):
        self.assertEqual(self.post({**VALID, "bio": "a" * 301}).status_code, 400)
        self.assertEqual(self.post({**VALID, "bio": "a" * 300}).status_code, 200)

    def test_http_image_url_returns_400(self):
        self.assertEqual(self.post({**VALID, "image_url": "http://example.com/a.jpg"}).status_code, 400)
        self.assertEqual(self.post({**VALID, "image_url": ""}).status_code, 400)

    def test_malformed_json_returns_400(self):
        response = self.client.post("/profile", data="{bad json", content_type="application/json")
        self.assertEqual(response.status_code, 400)
        self.assertIn("error", response.get_json())

    def test_wrong_types_return_400(self):
        self.assertEqual(self.post({**VALID, "name": 123}).status_code, 400)
        self.assertEqual(self.post(["not", "an", "object"]).status_code, 400)

    def test_html_is_returned_as_plain_text(self):
        response = self.post({**VALID, "bio": "<b>hi</b>"})
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json()["bio"], "<b>hi</b>")
        self.assertEqual(response.mimetype, "application/json")

    def test_frontend_never_uses_innerhtml(self):
        script = (STATIC / "script.js").read_text(encoding="utf-8")
        self.assertNotIn("innerHTML", script)
        self.assertNotIn("insertAdjacentHTML", script)
        self.assertIn("textContent", script)

    def test_home_page_loads(self):
        self.assertEqual(self.client.get("/").status_code, 200)


if __name__ == "__main__":
    unittest.main()
