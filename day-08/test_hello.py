# day-08/test_hello.py  - run:  python -m unittest discover -s day-08 -p "test_*.py" -v
import sys, unittest, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "app"))
from hello import app

class HelloTest(unittest.TestCase):
    def setUp(self): self.c = app.test_client()
    def test_home(self): self.assertIn(b"Hello", self.c.get("/").data)
    def test_health(self):
        r = self.c.get("/health"); self.assertEqual(r.status_code, 200); self.assertEqual(r.get_json()["status"], "ok")
    def test_missing_page(self): self.assertEqual(self.c.get("/nope").status_code, 404)
