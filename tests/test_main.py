import importlib.util
import pathlib
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("main", ROOT / "main.py")
main = importlib.util.module_from_spec(spec)
spec.loader.exec_module(main)


class EntryTest(unittest.TestCase):
    def test_gate_limits(self):
        self.assertTrue(1 <= len(main.ENTRY) <= 780)
        self.assertLess(len(main.ENTRY.split()), 120)
        self.assertTrue(main.ENTRY.strip())

    def test_all_photographic_slots_locked(self):
        text = main.ENTRY.lower()
        for token in ("[product", "light", "background", "85mm", "f/8",
                      "three-quarter", "style", "example"):
            self.assertIn(token, text)

    def test_example_is_specific_and_resolved(self):
        text = main.ENTRY.lower()
        self.assertIn("candle", text)
        self.assertNotIn("[", text.split("example", 1)[1])

    def test_deterministic_write(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = pathlib.Path(tmp) / "entry.txt"
            main.write_entry(out)
            first = out.read_bytes()
            main.write_entry(out)
            self.assertEqual(out.read_bytes(), first)
            self.assertEqual(first.decode("utf-8"), main.ENTRY)


if __name__ == "__main__":
    unittest.main()
