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


    # Pengujian validasi lokasi kosong: pengguna diminta mengisi ulang
    def test_geocoding_empty_location_retry(self):
        fake_response = unittest.mock.Mock()
        fake_response.status_code = 200
        fake_response.json.return_value = {"hits": [{
            "point": {"lat": 0.5071, "lng": 101.4478},
            "name": "Pekanbaru", "osm_value": "city",
            "state": "Riau", "country": "Indonesia"}]}
        with patch("builtins.input", side_effect=["Pekanbaru"]), \
             patch.object(app.requests, "get", return_value=fake_response):
            status, lat, lng, name = app.geocoding("", "dummy-key")
        self.assertEqual(status, 200)
        self.assertEqual(name, "Pekanbaru, Riau, Indonesia")

    # Pengujian lokasi tidak ditemukan
    def test_geocoding_location_not_found(self):
        fake_response = unittest.mock.Mock()
        fake_response.status_code = 200
        fake_response.json.return_value = {"hits": []}
        with patch.object(app.requests, "get", return_value=fake_response):
            status, lat, lng, name = app.geocoding("Kotatidakada", "dummy-key")
        self.assertEqual(status, 200)
        self.assertEqual(lat, "null")
        self.assertEqual(lng, "null")

    # Pengujian kegagalan koneksi API
    def test_geocoding_connection_error(self):
        with patch.object(app.requests, "get",
                          side_effect=app.requests.exceptions.ConnectionError):
            status, lat, lng, name = app.geocoding("Pekanbaru", "dummy-key")
        self.assertEqual(status, 0)
        self.assertEqual(lat, "null")


if __name__ == "__main__":
    unittest.main()
