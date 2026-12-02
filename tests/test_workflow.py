import unittest
from pathlib import Path
from src.cleaning import parse_practitioners, parse_hospitals

ROOT = Path(__file__).resolve().parents[1]

class TestRawParsing(unittest.TestCase):
    def test_practitioner_coverage_and_rows(self):
        df = parse_practitioners(ROOT/"data/raw/T9_14_raw.csv")
        self.assertEqual(set(df.Year.unique()), set(range(2013,2024)))
        self.assertEqual(df.Region.nunique(), 17)
        self.assertEqual(len(df), 11*4*17)

    def test_hospital_coverage_and_rows(self):
        df = parse_hospitals(ROOT/"data/raw/T9_18_raw.csv")
        self.assertEqual(set(df.Year.unique()), set(range(2020,2025)))
        self.assertEqual(df.Region.nunique(), 17)
        self.assertEqual(len(df), 5*3*17)

if __name__ == "__main__":
    unittest.main()
