import unittest
import importlib.util
from pathlib import Path
from unittest.mock import patch
import tempfile
import csv


# Mengambil file aplikasi utama
app_path = Path(__file__).resolve().parents[1] / "graphhopper_parse-json_7.py"

# Menghindari program utama meminta input saat file diimpor
with patch("builtins.input", side_effect=["q"]):
    spec = importlib.util.spec_from_file_location("graphhopper_app", app_path)
    app = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(app)


class TestGraphHopper(unittest.TestCase):

    # Pengujian format durasi
    def test_format_duration(self):
        self.assertEqual(app.format_duration(90), "1 jam 30 menit")
        self.assertEqual(app.format_duration(45), "45 menit")
        self.assertEqual(app.format_duration(120), "2 jam")

    # Pengujian penyimpanan CSV
    def test_save_trip_history(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            app.csv_file = str(Path(temp_dir) / "trip_history.csv")

            app.save_trip_history(
                "Pekanbaru",
                "Dumai",
                "car",
                120.5,
                90
            )

            with open(app.csv_file, newline="", encoding="utf-8") as file:
                data = list(csv.DictReader(file))

            self.assertEqual(len(data), 1)
            self.assertEqual(data[0]["Starting Location"], "Pekanbaru")
            self.assertEqual(data[0]["Destination"], "Dumai")
            self.assertEqual(data[0]["Vehicle"], "car")


if __name__ == "__main__":
    unittest.main()
