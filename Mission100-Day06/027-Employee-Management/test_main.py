import unittest
from main import create_db, report

class DatabaseTests(unittest.TestCase):
    def setUp(self):
        self.db = create_db()
        self.addCleanup(self.db.close)

    def test_report(self):
        self.assertEqual(report(self.db), [('Asha', 25000), ('Neha', 22000)])

    def test_primary_key(self):
        import sqlite3
        with self.assertRaises(sqlite3.IntegrityError):
            self.db.execute("UPDATE employees SET id=1 WHERE id=3")
