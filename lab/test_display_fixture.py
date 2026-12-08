# SPDX-License-Identifier: MIT
# Copyright (c) 2026 The RadioFoundry Authors
# Copyright (c) 2026 Franco Cortés
"""Standalone example for synthetic battery display data; no firmware imports."""
import unittest


def battery_label(value):
    if value is None:
        return "Unknown"
    if type(value) is not int or not 0 <= value <= 100:
        raise ValueError("Invalid synthetic battery percentage")
    return f"{value}%"


class SyntheticBatteryDisplayTests(unittest.TestCase):
    def test_missing(self):
        self.assertEqual(battery_label(None), "Unknown")

    def test_zero(self):
        self.assertEqual(battery_label(0), "0%")

    def test_full(self):
        self.assertEqual(battery_label(100), "100%")

    def test_invalid(self):
        for value in (-1, 101, True, "50", 50.5):
            with self.subTest(value=value):
                with self.assertRaises(ValueError):
                    battery_label(value)

    def test_no_stale_value(self):
        self.assertEqual(battery_label(75), "75%")
        self.assertEqual(battery_label(None), "Unknown")


if __name__ == "__main__":
    unittest.main()
