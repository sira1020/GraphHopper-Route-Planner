# GraphHopper Route Planner Enhancement

Aplikasi Python pencari rute perjalanan menggunakan GraphHopper REST API,
dikembangkan dari Lab 4.9.2 untuk Project DEVASC (Workshop JK4-DEVNET).

Pengguna memasukkan lokasi awal, lokasi tujuan, dan jenis kendaraan
(`car`, `bike`, atau `foot`), lalu aplikasi menampilkan jarak, durasi,
dan petunjuk arah perjalanan.

## Fitur

- **Input Validation** (Aldino Alathu) — validasi lokasi kosong, lokasi
  tidak ditemukan, error API/koneksi, dan pilihan kendaraan.
- **Trip Summary** (Pradipa Atallah Anargya) — ringkasan perjalanan
  terstruktur: lokasi awal, tujuan, kendaraan, jarak (km), dan durasi
  dalam format jam-menit.
- **CSV Trip History** (Assyira Anwar) — riwayat pencarian rute tersimpan
  otomatis ke file `trip_history.csv`.

## Cara Menjalankan

1. Pasang library yang dibutuhkan:

   ```bash
   pip install requests
   ```

2. Dapatkan API key gratis di [graphhopper.com](https://www.graphhopper.com/)
   (menu Dashboard → API Keys). Setiap anggota memakai API key masing-masing.

3. Buka `graphhopper_parse-json_7.py`, lalu ganti baris berikut dengan
   API key kamu:

   ```python
   key = "ganti api key masing-masing"
   ```

   Jangan mengunggah API key pribadi ke GitHub.

4. Jalankan aplikasi:

   ```bash
   python graphhopper_parse-json_7.py
   ```

5. Ikuti petunjuk di layar: pilih kendaraan, masukkan lokasi awal dan
   tujuan. Ketik `quit` atau `q` untuk keluar.

Contoh tampilan ringkasan:

```text
=================================================
Trip Summary
=================================================
Starting Location : Pekanbaru, Riau, Indonesia
Destination       : Dumai, Riau, Indonesia
Vehicle           : car
Distance          : 120.50 km
Estimated Time    : 2 jam 15 menit
=================================================
```

## Pengujian

Unit test dijalankan dengan `unittest`:

```bash
python -m unittest discover -s tests -v
```

Pengujian otomatis juga berjalan melalui GitHub Actions
(workflow **Python Automated Testing**) setiap ada push atau
Pull Request ke branch `main`.

## Tim — Kelompok 2 (Sukses)

| Nama | Peran | Fitur |
| --- | --- | --- |
| Assyira Anwar | Scrum Leader | CSV Trip History |
| Aldino Alathu | Recorder | Input Validation |
| Pradipa Atallah Anargya | Team Member | Trip Summary |
