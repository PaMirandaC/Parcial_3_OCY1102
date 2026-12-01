import unittest
from app import app


class TestXSS(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()

    def test_texto_normal(self):
        r = self.client.get("/?input=Hola")
        self.assertIn(b"<h1>Hola</h1>", r.data)

    def test_script_es_escapado(self):
        r = self.client.get("/?input=<script>alert(1)</script>")
        self.assertNotIn(b"<script>", r.data)


if __name__ == "__main__":
    unittest.main()