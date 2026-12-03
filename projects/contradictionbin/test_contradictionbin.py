import unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
import contradictionbin

class ContradictionBinTests(unittest.TestCase):
    def test_conflict_is_not_usable_until_resolved(self):
        store = contradictionbin.fresh()
        contradictionbin.add_memory(store, "port", "443", "a")
        status = contradictionbin.add_memory(store, "port", "80", "b")
        self.assertEqual(status, "quarantined")
        self.assertFalse(contradictionbin.usable(store, "port"))
        contradictionbin.resolve(store, "port", "80")
        self.assertTrue(contradictionbin.usable(store, "port"))
        self.assertEqual(store["active"]["port"]["value"], "80")

    def test_same_value_stays_active(self):
        store = contradictionbin.fresh()
        contradictionbin.add_memory(store, "port", "443", "a")
        self.assertEqual(contradictionbin.add_memory(store, "port", "443", "b"), "same")
        self.assertTrue(contradictionbin.usable(store, "port"))

    def test_write_while_quarantined_rejected(self):
        store = contradictionbin.fresh()
        contradictionbin.add_memory(store, "port", "443", "a")
        contradictionbin.add_memory(store, "port", "80", "b")
        with self.assertRaises(RuntimeError):
            contradictionbin.add_memory(store, "port", "8080", "c")

    def test_unknown_winner_rejected(self):
        store = contradictionbin.fresh()
        contradictionbin.add_memory(store, "port", "443", "a")
        contradictionbin.add_memory(store, "port", "80", "b")
        with self.assertRaises(ValueError):
            contradictionbin.resolve(store, "port", "22")

if __name__ == "__main__":
    unittest.main()
