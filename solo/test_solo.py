"""Build it yourself: the 6 checks of your solo task (set 2). Do not change this file: the Check button compares it."""
import copy
import hashlib
import json
import unittest

import solve
from rows import load_rows

FUNC = "count_at_least"
CASES = [(34, "all"), (29, "all"), (51, "half")]
HASHES = ["09cfd3f51b536313", "98e253b38c857fac", "40057671047edbb9"]
BAD_T = [-1, "3"]


def _rows(which):
    rows = load_rows()
    return rows if which == "all" else rows[: len(rows) // 2]


def _hash(out):
    return hashlib.sha256(json.dumps(out, separators=(",", ":")).encode()).hexdigest()[:16]


def _run(rows, t):
    return getattr(solve, FUNC)(rows, t)


class Solo(unittest.TestCase):
    def _case(self, k):
        t, which = CASES[k]
        out = _run(_rows(which), t)
        self.assertIsInstance(out, list, "return a list")
        self.assertEqual(_hash(out), HASHES[k], "case %d (t = %s) gives a different answer. Print it and check it by hand on a few rows." % (k + 1, t))

    def test_1(self):
        self._case(0)

    def test_2(self):
        self._case(1)

    def test_3(self):
        self._case(2)

    def test_4(self):
        self.assertEqual(_run([], CASES[0][0]), [], "an empty list must give []")

    def test_5(self):
        for bad in BAD_T:
            with self.assertRaises(ValueError, msg="t = %r must raise ValueError" % (bad,)):
                _run(_rows("all"), bad)

    def test_6(self):
        rows = _rows("all")
        before = copy.deepcopy(rows)
        out = _run(rows, CASES[1][0])
        self.assertIsInstance(out, list, "return a list")
        self.assertEqual(rows, before, "do not change the rows you get (sort a copy)")


if __name__ == "__main__":
    unittest.main()
