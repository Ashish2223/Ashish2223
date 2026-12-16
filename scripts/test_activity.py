"""Run with python -m unittest discover -s scripts."""
from datetime import date, timedelta
import unittest
import xml.etree.ElementTree as ET

import activity


class ActivityTests(unittest.TestCase):
    def test_streaks(self):
        self.assertEqual(activity.streaks([1, 1, 0, 4]), (1, 2))
        self.assertEqual(activity.streaks([2, 1, 1, 0]), (0, 3))
        self.assertEqual(activity.streaks([0] * 365), (0, 0))

    def test_partial_calendar_rejected(self):
        with self.assertRaises(ValueError):
            activity.read_days("<html>Unavailable</html>")

    def test_calendar_count_and_integrity(self):
        start = date(2026, 1, 1)
        cells = "".join(
            f'<td data-date="{start + timedelta(days=i)}" id="d{i}"></td>'
            f'<tool-tip for="d{i}">{"2" if i == 0 else "No"} contributions on day {i}</tool-tip>'
            for i in range(365)
        )
        self.assertEqual(sum(activity.read_days("2 contributions in the last year" + cells).values()), 2)
        with self.assertRaises(ValueError):
            activity.read_days("3 contributions in the last year" + cells)

    def test_render(self):
        first = date(2026, 1, 1)
        for level in [0, 1]:
            days = {first + timedelta(days=i): level for i in range(365)}
            for small in [True, False]:
                ET.fromstring(activity.graph(days, small))
                svg = activity.metrics(days, (2, 3, ["A&B", "Python"]), small)
                ET.fromstring(svg)
                self.assertIn("A&amp;B", svg)
                self.assertIn("365" if level else ">0<", svg)
