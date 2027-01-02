"""Loads solo/data.csv into a list of rows: {"id": int, "cat": str, "num": int}. Do not change this file."""
import csv
import os

CAT, NUM = "region", "cpu"


def load_rows(path=None):
    path = path or os.path.join(os.path.dirname(os.path.abspath(__file__)), "data.csv")
    with open(path, newline="", encoding="utf-8") as f:
        return [{"id": int(r["id"]), "cat": r[CAT], "num": int(r[NUM])} for r in csv.DictReader(f)]
