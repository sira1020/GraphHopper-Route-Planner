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

## Cara Mengunduh

Aplikasi ini dijalankan di komputer sendiri, jadi unduh dulu repositorinya dari GitHub. Pilih salah satu cara:

**Cara 1 — Clone dengan Git (disarankan)**

Syarat: komputer sudah terpasang Git. Kalau belum, unduh dan pasang dulu dari [git-scm.com](https://git-scm.com/), atau gunakan Cara 2 di bawah.

1. Buka **CMD** (Command Prompt), PowerShell, atau Terminal.
2. Pindah ke folder tempat project akan disimpan, contohnya:

   ```bash
   cd Documents
   ```

3. Unduh repositori dengan perintah berikut:

   ```bash
   git clone https://github.com/sira1020/GraphHopper-Route-Planner.git
   ```

4. Masuk ke folder hasil unduhan:

   ```bash
   cd GraphHopper-Route-Planner
   ```

Dengan cara ini, kalau ada perubahan baru di GitHub, cukup jalankan `git pull` dari dalam folder tersebut untuk memperbaruinya.

> Jika muncul error `git is not recognized`, berarti Git belum terpasang. Pasang Git dari git-scm.com lalu ulangi, atau gunakan Cara 2.

**Cara 2 — Download ZIP (tanpa Git)**

1. Buka halaman repositori di GitHub.
2. Klik tombol hijau **Code**, lalu pilih **Download ZIP**.
3. Ekstrak file ZIP yang terunduh.
4. Buka CMD, lalu masuk ke folder hasil ekstrak dengan perintah `cd` diikuti nama foldernya.

Setelah terunduh, lanjutkan ke langkah **Cara Menjalankan** di bawah ini.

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
