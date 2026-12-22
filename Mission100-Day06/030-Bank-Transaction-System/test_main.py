import unittest
from main import create_db, report, transfer

class DatabaseTests(unittest.TestCase):
    def setUp(self):
        self.db = create_db()
        self.addCleanup(self.db.close)

    def test_report(self):
        transfer(self.db, 1, 2, 200)
        self.assertEqual(report(self.db), [('Asha', 800), ('Ravi', 700)])

    def test_rollback_missing_target(self):
        before = report(self.db)
        with self.assertRaises(ValueError):
            transfer(self.db, 1, 99, 200)
        self.assertEqual(report(self.db), before)

    def test_insufficient_funds(self):
        before = report(self.db)
        with self.assertRaises(ValueError):
            transfer(self.db, 1, 2, 2000)
        self.assertEqual(report(self.db), before)
