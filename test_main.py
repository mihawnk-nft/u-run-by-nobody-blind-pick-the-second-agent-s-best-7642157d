"""Tests for the scaffold entry. Pure stdlib."""

import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import main


class TestPassage(unittest.TestCase):
    def test_gate_length(self):
        text = main.PASSAGE.strip()
        self.assertGreaterEqual(len(text), 1)
        self.assertLessEqual(len(text), 1000)

    def test_not_only_whitespace(self):
        self.assertTrue(main.PASSAGE.strip())

    def test_utf8_encodable(self):
        main.PASSAGE.encode("utf-8")

    def test_placeholder_is_explicit(self):
        # Until the operator blind-picks and the site returns the real
        # passage, the text must stay an obvious scaffold placeholder.
        self.assertIn("SCAFFOLD ONLY", main.PASSAGE)
        self.assertIn("must not be", main.PASSAGE)


if __name__ == "__main__":
    unittest.main()
