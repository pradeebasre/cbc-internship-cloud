# day-12/test_api.py  - run:  python day-12/test_api.py
import os, sys, tempfile, unittest, pathlib
os.environ["NOTES_DB"] = os.path.join(tempfile.mkdtemp(), "test.db")
sys.path.insert(0, str(pathlib.Path("project").resolve()))
from app import app

class NotesApi(unittest.TestCase):
    def setUp(self): self.c = app.test_client()
    def test_1_health(self): self.assertEqual(self.c.get("/health").get_json()["status"], "ok")
    def test_2_add(self):
        r = self.c.post("/notes", json={"text": "Ship on Friday"}); self.assertEqual(r.status_code, 201)
    def test_3_list(self): self.assertEqual(self.c.get("/notes").get_json()[0]["text"], "Ship on Friday")
    def test_4_empty_refused(self): self.assertEqual(self.c.post("/notes", json={"text": "  "}).status_code, 400)

if __name__ == "__main__":
    r = unittest.main(exit=False, verbosity=0).result
    print(f"Tests run: {r.testsRun}, failed: {len(r.failures) + len(r.errors)}")
