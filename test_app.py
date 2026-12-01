import unittest
from app import app

class TestXSS(unittest.TestCase):
    def test_script_escapado(self):
        r = app.test_client().get("/?input=<script>alert(1)</script>")
        self.assertNotIn(b"<script>", r.data)

if __name__ == "__main__":
    unittest.main()