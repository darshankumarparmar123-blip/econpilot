
import unittest
import json
import csv
import tempfile

from io import BytesIO
from pathlib import Path
from unittest.mock import patch

import numpy as np
import pandas as pd

from world_bank import fetch_data, save_csv
from econometrics import prepare_data, run_regression


class TestWorldBank(unittest.TestCase):

    @patch("world_bank.urlopen")
    def test_data_cleaning(self, mock_open):

        sample = [
            {},
            [
                {
                    "country": {"value": "Pakistan"},
                    "indicator": {"value": "GDP Growth"},
                    "date": "2022",
                    "value": 5.0
                },
                {
                    "country": {"value": "Pakistan"},
                    "indicator": {"value": "GDP Growth"},
                    "date": "2021",
                    "value": None
                },
                {
                    "country": {"value": "Pakistan"},
                    "indicator": {"value": "GDP Growth"},
                    "date": "2020",
                    "value": 0.0
                }
            ]
        ]

        mock_open.return_value = BytesIO(
            json.dumps(sample).encode("utf-8")
        )

        rows = fetch_data("PAK", "gdp")

        self.assertEqual(len(rows), 2)
        self.assertEqual(
            [row["year"] for row in rows],
            [2020, 2022]
        )
        self.assertEqual(rows[0]["value"], 0.0)

    def test_csv_export(self):

        rows = [{
            "country": "Pakistan",
            "year": 2020,
            "indicator": "GDP Growth",
            "value": 2.5
        }]

        with tempfile.TemporaryDirectory() as folder:

            path = Path(folder) / "test.csv"
            save_csv(rows, path)

            with open(path, encoding="utf-8") as file:
                result = list(csv.DictReader(file))

            self.assertEqual(len(result), 1)
            self.assertEqual(result[0]["country"], "Pakistan")
            self.assertEqual(result[0]["value"], "2.5")


class TestEconometrics(unittest.TestCase):

    def setUp(self):

        self.data = pd.DataFrame({
            "year": [2000, 2001, 2002, 2003, 2004],
            "X": [1, 2, 3, 4, 5],
            "Y": [2, 3, 5, 4, 6]
        })

    def test_year_matching(self):

        x = [
            {"year": 2020, "value": 2},
            {"year": 2021, "value": None},
            {"year": 2022, "value": 4}
        ]

        y = [
            {"year": 2020, "value": 3},
            {"year": 2021, "value": 5},
            {"year": 2022, "value": 7}
        ]

        result = prepare_data(x, y, 2020, 2022)

        self.assertEqual(
            result["year"].tolist(),
            [2020, 2022]
        )

    def test_regression_coefficients(self):

        model, _, _ = run_regression(self.data)

        self.assertAlmostEqual(
            model.params["const"], 1.3
        )
        self.assertAlmostEqual(
            model.params["X"], 0.9
        )

    def test_r_squared(self):

        model, _, _ = run_regression(self.data)

        self.assertAlmostEqual(
            model.rsquared, 0.81
        )

    def test_residuals(self):

        _, _, results = run_regression(self.data)

        self.assertAlmostEqual(
            results["Residual"].sum(), 0
        )

        np.testing.assert_allclose(
            results["Y"] - results["Fitted_Y"],
            results["Residual"]
        )

    def test_insufficient_data(self):

        with self.assertRaises(ValueError):
            run_regression(self.data.head(3))

    def test_constant_variable(self):

        data = self.data.copy()
        data["X"] = 5

        with self.assertRaises(ValueError):
            run_regression(data)

    def test_duplicate_years(self):

        x = [
            {"year": 2020, "value": 2},
            {"year": 2020, "value": 3}
        ]

        y = [{"year": 2020, "value": 5}]

        with self.assertRaises(ValueError):
            prepare_data(x, y, 2020, 2024)


if __name__ == "__main__":
    unittest.main()
