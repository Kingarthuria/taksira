# Taksira: estimasi harga mobil bekas Inggris

Taksira menaksir harga iklan mobil bekas di Inggris dari spesifikasinya, lengkap dengan kisaran harganya. Aplikasinya dibuat dengan Streamlit.

**Coba aplikasinya: [taksira.streamlit.app](https://taksira.streamlit.app)**. Kalau lama tidak dibuka, aplikasinya tertidur dan perlu dibangunkan dulu lewat tombol di layarnya.

<p>
  <img src="gambar/tampilan/hasil_laptop.webp" alt="Hasil taksiran Volkswagen Golf 2019 di laptop: £22.814" width="70%">
  <img src="gambar/tampilan/hasil_hp.webp" alt="Hasil taksiran yang sama di HP" width="21%">
</p>

Tugas Data Mining (semester 5): menaksir harga (`price`) mobil bekas dari spesifikasinya, misalnya merek, tipe, tahun, dan jarak tempuh. Ini tugas **estimasi**, bukan peramalan: satu baris adalah satu iklan yang berdiri sendiri, tanpa urutan waktu. Urutan kerjanya mengikuti CRISP-DM.

## Isi folder

| Berkas | Isinya |
|---|---|
| `Notebook/estimasi_harga_mobil_bekas_sederhana.ipynb` | **Notebook utama**, memakai metode dasar dengan penjelasan untuk pemula |
| `Notebook/estimasi_harga_mobil_bekas_eksperimen.ipynb` | Versi lengkap dari notebook utama, dengan sel percobaan dan bukti tambahan |
| `models/model_sederhana.joblib` | Model dari notebook utama |
| `models/angka_lazim.csv` | mpg dan pajak jalan yang lazim per mobil, untuk contoh isian di aplikasi, dan banyaknya iklan tiap tipe (dibuat `design/hitung_angka_lazim.py`) |
| `app.py`, `halaman/`, `taksiran.py`, `style.css` | Aplikasi Streamlit untuk menaksir harga |
| `tampilan.py`, `logo.svg`, `logo_simbol.svg`, `gambar/`, `logo_merek/`, `.streamlit/config.toml` | Nama, logo, foto mobil, logo merek, dan warna aplikasi (Taksira) |
| `design/` | Catatan desain (`CATATAN_DESAIN.md`), skrip sumber angka di aplikasi, dan skrip penyiapan foto mobil |
| `reference/` | Daftar jurnal dan project lain yang dirujuk, dengan catatan tiap sumbernya |
| `requirements.txt` | Versi paket Python untuk aplikasi |
| `requirements-notebook.txt` | Paket aplikasi ditambah paket untuk notebook |
| `LICENSE` | Lisensi kode (MIT) |

## Hasil

Model terpilih adalah **HistGradientBoosting**. Angka di bawah dihitung pada data uji (19.488 iklan) di bagian 7 notebook.

| Cara menaksir | MAPE (rata-rata meleset, %) | MAE (rata-rata meleset, £) |
|---|---|---|
| HistGradientBoosting | 6,42% | £1.035 |
| Median per tipe dan tahun (pembanding terbaik) | 12,64% | £2.059 |

**Batasan:**

- Yang ditaksir harga **iklan** di pasar Inggris sekitar tahun 2020, bukan harga terjual dan bukan harga sekarang.
- Mobil listrik murni tidak bisa ditaksir, karena tidak ada contohnya yang jelas di data.
- Mobil bertahun 2010 ke bawah jauh lebih sulit ditaksir (MAPE 24,16%).
- Untuk mobil di bawah £5.000, galatnya juga jauh lebih besar (MAPE 19,28%).

## Cara menjalankan

### 1. Unduh data

Data **tidak ikut di repo** (folder `Dataset/` diabaikan Git) karena situs asal data hasil scrape tidak disebut, sehingga hak redistribusinya tidak jelas.

- **Sumber:** Kaggle, *100,000 UK Used Car Data set* (pembuat: Aditya, `adityadesai13`), lisensi yang dinyatakan pengunggah: CC0 (Public Domain).
- **Halaman:** https://www.kaggle.com/datasets/adityadesai13/used-car-dataset-ford-and-mercedes

Unduh zip (±1,15 MB) lewat tombol Download di halaman itu (mungkin perlu akun Kaggle), lalu ekstrak isinya ke folder `Dataset/` di folder utama project (yang berisi `app.py`). Cara lain tanpa login, lewat terminal Git Bash dari folder utama project:

```bash
mkdir -p Dataset
curl -L -o usedcars.zip "https://www.kaggle.com/api/v1/datasets/download/adityadesai13/used-car-dataset-ford-and-mercedes"
python -m zipfile -e usedcars.zip Dataset
rm usedcars.zip
```

- **Verifikasi:** isi zip 13 berkas CSV dengan total 6.404.540 byte.
- **Dipakai kedua notebook:** sembilan file merek `audi`, `bmw`, `ford`, `hyundi`, `merc`, `skoda`, `toyota`, `vauxhall`, `vw` (total 99.187 baris).
- **Jangan digabungkan:** `cclass`, `focus`, dan dua file `unclean` adalah versi lama yang sebagian besar barisnya sudah ada di file merek.
- **Satuan kolom:** `price` dan `tax` dalam pound sterling (£), `mileage` dalam mil, `engineSize` dalam liter, menurut keterangan kolom tiap file di halaman Kaggle.

### 2. Siapkan Python

Memakai Python 3.12 dalam env conda `dm_usedcars`. Dari folder utama project:

```bash
conda create -n dm_usedcars python=3.12
conda activate dm_usedcars
pip install -r requirements-notebook.txt
python -m ipykernel install --user --name dm_usedcars --display-name "Python (dm_usedcars)"
```

Kalau hanya ingin menjalankan aplikasi, cukup `pip install -r requirements.txt` dan lewati baris `ipykernel`.

### 3. Jalankan notebook

Buka notebook di VS Code (dengan ekstensi Jupyter), pilih kernel `dm_usedcars`, lalu **Run All**. Notebook utama perlu sekitar 12 sampai 15 menit dan memori sampai sekitar 2,4 GB (diukur di laptop 8 core).

Berkas model hanya bisa dibuka dengan versi paket yang sama. Berkas `joblib` juga bisa menjalankan kode saat dibuka, jadi hanya buka berkas yang kamu percaya.

### 4. Jalankan aplikasi

Aplikasi memakai `models/model_sederhana.joblib`, jadi **tidak perlu** folder `Dataset/`. Dari folder utama project:

```bash
conda activate dm_usedcars
python -m streamlit run app.py --server.address 127.0.0.1
```

Isi data mobil dalam tiga langkah (tombol **Selanjutnya**), lalu tekan **Taksir harga**. Formulir diganti kartu berisi taksiran harga iklan dan kisaran acuan; tombol **Ubah mobil**, **Ubah mesin**, atau **Ubah pemakaian** di atas kartu untuk mencoba lagi.

## Pembuat

Dibuat oleh tujuh mahasiswa: [@Kingarthuria](https://github.com/Kingarthuria), [@Irpaannn](https://github.com/Irpaannn), [@rafamarzalinoo](https://github.com/rafamarzalinoo), [@bohlamisasi](https://github.com/bohlamisasi), [@BryanErga](https://github.com/BryanErga), [@ajengdwsh](https://github.com/ajengdwsh), dan [@ranggakhairy](https://github.com/ranggakhairy). Desain aplikasinya berawal dari rancangan [@BryanErga](https://github.com/BryanErga).

## Lisensi

Kode dan notebook memakai lisensi [MIT](LICENSE). Lisensi itu **tidak** berlaku untuk foto mobil, logo merek, dan data.

- **Foto mobil** diambil dari Wikimedia Commons lalu diedit. Hampir semuanya karya [Vauxford](https://commons.wikimedia.org/wiki/User:Vauxford) dengan lisensi [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0); tiga foto lain karya pembuat yang berbeda. Hasil editnya mengikuti lisensi aslinya, termasuk yang terlihat di gambar tampilan di atas. Sumber tiap foto dan perubahannya ada di `gambar/foto/SUMBER.md`.
- **Logo merek** dari [Simple Icons](https://simpleicons.org) (CC0) dan tetap merek dagang pabrikan masing-masing (`logo_merek/SUMBER.md`).
- **Data** tidak disertakan di repo; sumbernya ada di bagian "Unduh data".

## Catatan

Notebook dan aplikasi disusun dengan bantuan AI.
