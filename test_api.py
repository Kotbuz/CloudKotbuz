"""Проверки запущенного API с компьютера пользователя."""

import json
import os
import unittest
from urllib.error import HTTPError
from urllib.request import urlopen


def get(path):
    port = os.getenv("HOST_PORT", "8080")
    with urlopen(f"http://127.0.0.1:{port}{path}", timeout=5) as response:
        return json.load(response)


class ShelterTests(unittest.TestCase):
    def test_health(self):
        data = get("/health")
        self.assertEqual(data["status"], "ok")
        self.assertTrue(data["env"])
        self.assertTrue(data["service"])

    def test_dog_details(self):
        catalog = get("/dogs")
        self.assertTrue(catalog["dogs"])
        for dog in catalog["dogs"]:
            with self.subTest(dog_id=dog["id"]):
                result = get(f"/dogs/{dog['id']}")
                self.assertEqual(result["dog"], dog)
                self.assertEqual(result["shelter"], catalog["shelter"])

    def test_missing_dog(self):
        with self.assertRaises(HTTPError) as error:
            get("/dogs/999999")
        with error.exception as response:
            self.assertEqual(response.code, 404)
            self.assertIn("error", json.load(response))


if __name__ == "__main__":
    unittest.main()
