import sys
from pathlib import Path
import unittest
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from src.analysis_charts import calculate_kpis

class ProjectTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.df = pd.read_csv(ROOT/"data/clean/helpdesk_tickets_clean.csv")

    def test_ticket_ids_are_unique(self):
        self.assertEqual(self.df["ticket_id"].nunique(), len(self.df))

    def test_no_negative_resolution_hours(self):
        values = pd.to_numeric(self.df["resolution_hours"], errors="coerce").dropna()
        self.assertTrue((values >= 0).all())

    def test_satisfaction_range(self):
        values = pd.to_numeric(self.df["satisfaction_score"], errors="coerce").dropna()
        self.assertTrue(values.between(1,5).all())

    def test_kpi_total_matches_rows(self):
        result = calculate_kpis(self.df)
        self.assertEqual(result["total_tickets"], len(self.df))

if __name__ == "__main__":
    unittest.main()
