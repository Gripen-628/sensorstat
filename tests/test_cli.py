# Copyright (c) 2026 Gripen-628
# SPDX-License-Identifier: BSD-3-Clause

import unittest
from unittest.mock import patch
from io import StringIO

from sensorstat.cli import main


class TestSensorStat(unittest.TestCase):

    def test_normal_input(self):
        with patch("sys.stdin", StringIO("10\n20\n30\n")):
            with patch("sys.stdout", new_callable=StringIO) as out:
                result = main()

        self.assertEqual(result, 0)
        self.assertIn("Count: 3", out.getvalue())
        self.assertIn("Min: 10", out.getvalue())
        self.assertIn("Max: 30", out.getvalue())
        self.assertIn("Mean: 20", out.getvalue())
        self.assertIn("Median: 20", out.getvalue())

    def test_decimal_input(self):
        with patch("sys.stdin", StringIO("1.5\n2.5\n")):
            with patch("sys.stdout", new_callable=StringIO) as out:
                result = main()

        self.assertEqual(result, 0)
        self.assertIn("Mean: 2", out.getvalue())
        self.assertIn("StdDev: 0.5", out.getvalue())

    def test_blank_lines(self):
        with patch("sys.stdin", StringIO("\n10\n\n20\n")):
            with patch("sys.stdout", new_callable=StringIO) as out:
                result = main()

        self.assertEqual(result, 0)
        self.assertIn("Count: 2", out.getvalue())

    def test_invalid_input(self):
        with patch("sys.stdin", StringIO("10\nabc\n")):
            with patch("sys.stderr", new_callable=StringIO) as err:
                result = main()

        self.assertEqual(result, 2)
        self.assertIn("invalid number", err.getvalue())

    def test_empty_input(self):
        with patch("sys.stdin", StringIO("")):
            with patch("sys.stderr", new_callable=StringIO) as err:
                result = main()

        self.assertEqual(result, 1)
        self.assertIn("no numeric data", err.getvalue())

    def test_non_finite_input(self):
        with patch("sys.stdin", StringIO("10\nnan\n")):
            with patch("sys.stderr", new_callable=StringIO) as err:
                result = main()

        self.assertEqual(result, 2)
        self.assertIn("invalid number", err.getvalue())


if __name__ == "__main__":
    unittest.main()
