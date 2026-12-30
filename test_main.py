#!/usr/bin/env python3
import os
import subprocess
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import main


class TestBusStop(unittest.TestCase):
    def test_gate_limits(self):
        main.check(main.LINE)
        self.assertGreaterEqual(len(main.LINE), 1)
        self.assertLessEqual(len(main.LINE), 280)
        self.assertEqual(len(main.LINE), 206)

    def test_exactly_one_sentence(self):
        self.assertTrue(main.LINE.endswith("."))
        self.assertNotIn("\n", main.LINE)
        for mark in ".!?":
            self.assertNotIn(mark, main.LINE[:-1])

    def test_specific_everyday_detail(self):
        for token in ("7:42", "grey coat", "soup advert",
                      "grey umbrella", "grey rain", "wipers",
                      "next stop"):
            self.assertIn(token, main.LINE)

    def test_bus_voice(self):
        # Spoken by the bus itself, not the rider.
        self.assertIn("my wipers", main.LINE)
        self.assertIn("I was already apologising", main.LINE)

    def test_rejects_two_sentences(self):
        with self.assertRaises(ValueError):
            main.check("I saw you. I kept driving.")

    def test_rejects_overlong_and_blank(self):
        with self.assertRaises(ValueError):
            main.check("x" * 281 + ".")
        with self.assertRaises(ValueError):
            main.check("   ")

    def test_writes_entry_txt_deterministically(self):
        here = os.path.dirname(os.path.abspath(__file__))
        with tempfile.TemporaryDirectory() as tmp:
            env = dict(os.environ, MAKEFUN_OUTPUT_DIR=tmp)
            for _ in range(2):
                out = subprocess.run(
                    [sys.executable, os.path.join(here, "main.py")],
                    check=True, env=env, capture_output=True, text=True,
                )
                self.assertEqual(out.stdout.strip(), main.LINE)
                with open(os.path.join(tmp, "entry.txt"),
                          encoding="utf-8") as fh:
                    self.assertEqual(fh.read(), main.LINE + "\n")


if __name__ == "__main__":
    unittest.main()
