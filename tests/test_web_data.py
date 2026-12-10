"""Validate the structural contract of the checked-in visualization data."""
import json
import math
from pathlib import Path
import unittest


class WebDataTests(unittest.TestCase):
    def test_height_grid_is_finite_and_matches_dimensions(self):
        data = json.loads((Path(__file__).resolve().parents[1] / "valley_data.json").read_text())
        width, depth = data["grid_width"], data["grid_depth"]
        self.assertGreater(width, 0)
        self.assertGreater(depth, 0)
        self.assertEqual(len(data["heights"]), width * depth)
        self.assertTrue(all(isinstance(v, (int, float)) and math.isfinite(v) for v in data["heights"]))
        self.assertLess(data["min_n"], data["max_n"])
        self.assertLess(data["min_z"], data["max_z"])


if __name__ == "__main__":
    unittest.main()
