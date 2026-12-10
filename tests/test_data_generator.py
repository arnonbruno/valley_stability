"""Exercise the web-grid generator on small synthetic data without network."""
import json
import math
import os
from pathlib import Path
import tempfile
import unittest

import pandas as pd

import data_gen


class DataGeneratorTests(unittest.TestCase):
    def test_synthetic_data_produces_finite_web_grid(self):
        frame = pd.DataFrame({
            "N": [1, 1, 2, 2, 3, 3],
            "Z": [1, 2, 1, 2, 1, 2],
            "BE": [7.1, 7.4, 7.5, 8.0, 7.8, 8.2],
        })
        terrain = data_gen.calculate_topography(frame)
        previous = Path.cwd()
        with tempfile.TemporaryDirectory() as directory:
            try:
                os.chdir(directory)
                data_gen.export_json(terrain)
                data = json.loads(Path("valley_data.json").read_text())
            finally:
                os.chdir(previous)
        self.assertEqual((data["grid_width"], data["grid_depth"]), (150, 150))
        self.assertEqual(len(data["heights"]), 150 * 150)
        self.assertTrue(all(math.isfinite(value) for value in data["heights"]))
        self.assertEqual((data["min_n"], data["max_n"]), (1.0, 3.0))
        self.assertEqual((data["min_z"], data["max_z"]), (1.0, 2.0))


if __name__ == "__main__":
    unittest.main()
