<div align="center">

# 🌱 NANEM

**Rekomendasi tanaman berdasarkan kondisi cuaca & media tanam kamu.**

![Django](https://img.shields.io/badge/Django-092E20?style=for-the-badge&logo=django&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Open-Meteo](https://img.shields.io/badge/Open--Meteo-API-2E86C1?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-In%20Development-F39C12?style=for-the-badge)

🌐 [**Live Demo (PWS)**](https://jihan-nabiilah-nanem.pws.cs.ui.ac.id/) &nbsp;|&nbsp; 🎨 [**Desain Figma (Low-Fi)**](https://www.figma.com/design/cHfPMtY5z1b3hZdhOH6qLj/Untitled?t=8elytltRLo4KhqEf-1)

</div>

---

## 📑 Daftar Isi

- [👥 Anggota Tim](#-anggota-tim)
- [📖 Deskripsi Aplikasi](#-deskripsi-aplikasi)
- [🔍 Benchmarking](#-benchmarking)
- [🧩 Daftar Modul & PIC](#-daftar-modul--pic)
- [🗄️ Daftar Model & PIC](#️-daftar-model--pic)
- [🔌 Eksternal API](#-eksternal-api)
- [🔐 User Role](#-user-role)
- [📸 Penjelasan Fitur](#-penjelasan-fitur)
- [⚙️ Instalasi & Menjalankan Secara Lokal](#️-instalasi--menjalankan-secara-lokal)
- [🤖 Penggunaan AI](#-penggunaan-ai)
- [🔗 Tautan Penting](#-tautan-penting)

---

## 👥 Anggota Tim

| No  | Nama                          | NPM        |
| :-: | ----------------------------- | ---------- |
|  1  | Jihan Nabiilah Permata Sukma  | 2506549026 |
|  2  | Muhammad Hafidz Muazzam       | 2506621812 |
|  3  | Zhafira Richas                | 2506540941 |
|  4  | Muhammad Eshan Bobby Bhaskara | 2506546333 |
|  5  | Johannes Nichola Simatupang   | 2406495930 |

---

## 📖 Deskripsi Aplikasi

**NANEM** adalah aplikasi yang memberikan **rekomendasi tanaman berdasarkan kondisi cuaca di lokasi pengguna**, dengan mempertimbangkan media tanam yang dipakai (tanah atau hidroponik). Dengan begitu, pengguna bisa tahu tanaman apa yang cocok ditanam tanpa harus menebak-nebak.

### 🎯 Siapa pelanggannya?

- 🌿 Masyarakat yang ingin mulai bercocok tanam
- 🏡 Pemilik lahan skala kecil
- 🔰 Pemula yang belum tahu tanaman apa yang cocok dengan kondisi lingkungannya
- 🏙️ Pengguna urban farming dengan media tanam terbatas, termasuk hidroponik

### 💡 Solusi yang ditawarkan

Pengguna cukup memasukkan:

| Input              | Wajib? | Keterangan                                                                           |
| ------------------ | ------ | ------------------------------------------------------------------------------------ |
| 📍 **Lokasi**      | Ya     | Latitude & longitude                                                                 |
| 🪴 **Media tanam** | Ya     | Tanah atau hidroponik (media lain)                                                   |
| 📐 **Luas lahan**  | Tidak  | Luas area tanam yang tersedia dalam m²; angka positif, boleh desimal                 |
| ☀️ **Sunlight**    | Tidak  | Paparan sinar matahari pada area tanam; pilihan matahari penuh, sebagian, atau teduh |

Luas lahan dan sunlight merupakan parameter opsional untuk memperinci kecocokan rekomendasi. Pengguna tetap bisa meminta rekomendasi dengan lokasi dan media tanam saja. Sunlight diisi berdasarkan kondisi area tanam pengguna, bukan diasumsikan dari cuaca lokasi.

> Bagian ini merupakan spesifikasi fitur yang akan diimplementasikan. Form, model domain, dan mesin rekomendasi saat ini masih berupa skeleton; input opsional ini belum tersedia di halaman aplikasi.

Setelah itu sistem akan:

1. Mengambil data **suhu, kelembapan, dan curah hujan** dari koordinat tersebut lewat **Open-Meteo API**.
2. Mencocokkan data cuaca dan media tanam dengan karakteristik tanaman di database menggunakan **rule-based recommendation engine** (bukan machine learning).
   Jika diisi, luas lahan dicocokkan dengan kebutuhan ruang tanam dan sunlight dengan kebutuhan cahaya tanaman. Parameter kosong tidak dianggap nol atau teduh dan tidak mengurangi skor; faktor yang datanya belum tersedia tidak dinilai. Bobot dan aturan pencocokan ditentukan saat implementasi bersama PIC rekomendasi dan katalog.
3. Menampilkan daftar tanaman beserta **tingkat kecocokan** dan informasi kebutuhannya.

```mermaid
flowchart LR
    A[📍 Input: Lokasi + Media Tanam<br/>Opsional: Luas Lahan + Sunlight] --> B[☁️ Ambil data cuaca<br/>Open-Meteo API]
    B --> C[⚙️ Rule-based Engine<br/>cocokkan dengan data Plant]
    C --> D[🌱 Output: Daftar tanaman<br/>+ tingkat kecocokan]
    D --> E{Sudah login?}
    E -- Ya --> F[💾 Simpan ke Riwayat]
    E -- Guest --> G[Tidak disimpan]
```

### ✨ Manfaat

- ✅ Menentukan tanaman yang sesuai dengan kondisi cuaca setempat
- ✅ Mengurangi risiko salah pilih tanaman
- ✅ Memudahkan akses informasi kebutuhan tanaman
- ✅ Membantu pemanfaatan lahan yang lebih optimal
- ✅ Meningkatkan pemahaman hubungan antara kondisi lingkungan dan pertumbuhan tanaman

### 🏆 Kenapa NANEM lebih baik?

NANEM menggabungkan **data kondisi lingkungan** dan **rekomendasi tanaman** dalam satu aplikasi. Pengguna tidak perlu mencari informasi tiap tanaman secara terpisah. Keunggulan lebih lanjut akan divalidasi lewat benchmarking di bawah.

### ⏰ Kenapa harus sekarang?

Lahan semakin terbatas dan kondisi lingkungan terus berubah, sementara teknologi sudah memungkinkan data cuaca dan informasi tanaman dimanfaatkan untuk membantu pengguna memilih tanaman yang tepat.

---

## 🔍 Benchmarking

| Aplikasi     | Fokus Utama                           | Kelebihan                                 | Keterbatasan                                             |
| ------------ | ------------------------------------- | ----------------------------------------- | -------------------------------------------------------- |
| **Plantix**  | Deteksi penyakit tanaman lewat foto   | Komunitas petani aktif, forum tanya-jawab | Fokus diagnosa penyakit, bukan rekomendasi jenis tanaman |
| **PlantNet** | Identifikasi tanaman lewat foto       | Database spesies luas, akurasi tinggi     | Tidak ada rekomendasi berdasarkan kondisi lingkungan     |
| **Planta**   | Perawatan tanaman hias                | UI/UX rapi, jadwal perawatan personal     | Untuk tanaman hias rumahan, bukan kebun/lahan pertanian  |
| **CropIn**   | Manajemen lahan pertanian skala besar | Analitik data satelit & prediksi panen    | Kompleks, ditujukan untuk petani profesional             |

> 📌 **Kesimpulan:** Kombinasi _"input lokasi & media tanam → rekomendasi tanaman berbasis cuaca"_ masih jarang jadi fitur utama di aplikasi yang ada. Ini jadi peluang diferensiasi NANEM untuk pengguna pemula dan pemilik lahan skala kecil dengan alur yang lebih sederhana.

---

## 🧩 Daftar Modul & PIC

|  #  | Modul                                 | PIC          |
| :-: | ------------------------------------- | ------------ |
|  1  | 🔐 Autentikasi, Rekomendasi & Riwayat | **Jihan**    |
|  2  | 👤 Profil Pengguna                    | **Hafidz**   |
|  3  | 📔 Koleksi Tanaman                    | **Zhafira**  |
|  4  | 📚 Katalog Tanaman                    | **Bobby**    |
|  5  | 🧑‍🌾 Panduan Budidaya                   | **Nicholas** |

### 1️⃣ Autentikasi, Rekomendasi & Riwayat — _Jihan_

Mengelola autentikasi (register, login, logout), sistem rekomendasi tanaman berbasis rule-based dengan data cuaca dari Open-Meteo, dan riwayat rekomendasi pengguna.

**Alur rekomendasi**

| Tahap          | Detail                                                                                                                                        |
| -------------- | --------------------------------------------------------------------------------------------------------------------------------------------- |
| 📥 **Input**   | Wajib: lokasi (latitude & longitude) dan media tanam. Opsional: luas lahan (m²) dan sunlight                                                  |
| ⚙️ **Proses**  | Cocokkan cuaca dari Open-Meteo dan media tanam dengan `Plant`; evaluasi ruang tanam dan cahaya jika input serta data pembanding tersedia      |
| 📤 **Output**  | Daftar tanaman + skor kecocokan + alasan per faktor yang dinilai; tandai faktor yang belum dapat dinilai                                      |
| 💾 **Riwayat** | Khusus user login: snapshot semua input (termasuk luas lahan dan sunlight, atau null jika kosong), data cuaca, faktor yang dinilai, dan hasil |

**CRUD**

| Operasi   | Deskripsi                                                                                                            |
| --------- | -------------------------------------------------------------------------------------------------------------------- |
| ➕ Create | Generate rekomendasi dari lokasi & media tanam, ditambah luas lahan dan sunlight jika diisi; simpan snapshot riwayat |
| 👁️ Read   | Melihat daftar riwayat dan detail satu riwayat                                                                       |
| ✏️ Update | Mengubah nama lahan pada riwayat (hasil rekomendasi tidak bisa diubah manual)                                        |
| 🗑️ Delete | Menghapus riwayat rekomendasi                                                                                        |

### 2️⃣ Profil Pengguna — _Hafidz_

Mengelola data profil yang terhubung dengan akun Django (`User`).

| Operasi   | Deskripsi                                            |
| --------- | ---------------------------------------------------- |
| ➕ Create | Profil dibuat otomatis saat registrasi               |
| 👁️ Read   | Melihat profil sendiri maupun profil pengguna lain   |
| ✏️ Update | Mengubah nama, username, foto profil, dan kata sandi |
| 🗑️ Delete | Menghapus akun                                       |

### 3️⃣ Koleksi Tanaman — _Zhafira_

Jurnal pribadi untuk mendokumentasikan tanaman yang dimiliki atau ditanam pengguna.

| Operasi   | Deskripsi                                               |
| --------- | ------------------------------------------------------- |
| ➕ Create | Menambah tanaman ke koleksi (foto, judul, deskripsi)    |
| 👁️ Read   | Melihat koleksi milik sendiri                           |
| ✏️ Update | Mengubah judul dan deskripsi (foto tidak dapat diganti) |
| 🗑️ Delete | Menghapus tanaman dari koleksi                          |

### 4️⃣ Katalog Tanaman — _Bobby_

Master data tanaman yang dipakai bersama oleh modul Rekomendasi, Koleksi Tanaman, dan Panduan Budidaya.

| Operasi   | Deskripsi                                                                                                            |
| --------- | -------------------------------------------------------------------------------------------------------------------- |
| ➕ Create | Admin menambah tanaman baru (nama, rentang suhu, kelembapan, curah hujan ideal, media tanam yang cocok, gambar, dll) |
| 👁️ Read   | User melihat, mencari, dan memfilter katalog; admin melihat seluruh data                                             |
| ✏️ Update | Admin memperbarui data tanaman                                                                                       |
| 🗑️ Delete | Admin menghapus tanaman dari katalog                                                                                 |

**Alur data CRUD katalog:** akun dengan `is_staff=True` mengelola tanaman melalui
`/catalog/manage/`. Operasi tambah, edit, dan hapus langsung mengubah tabel `Plant`
pada database environment yang sedang digunakan. Operasi tersebut tidak menulis ulang
file JSON riset atau seed; file seed tetap berfungsi sebagai sumber data awal yang dapat
diimpor secara terpisah. Database SQLite lokal di-ignore Git dan tidak ikut saat branch
di-push; deployment memakai database environment production sendiri.

Import ulang mencocokkan tanaman berdasarkan nama NANEM (tanpa membedakan kapitalisasi)
atau ID Perenual. Karena itu data seed yang diedit atau dihapus lewat CRUD dapat
diperbarui atau dibuat kembali saat import dijalankan. Perubahan permanen pada baseline
harus dilakukan melalui review file riset/seed, kemudian diimport kembali. Jalankan
`python manage.py migrate` setelah menarik perubahan schema sebelum memakai CRUD atau
importer.

### 5️⃣ Panduan Budidaya — _Nicholas_

Informasi praktis cara membudidayakan tanaman: cara menanam, media tanam, kebutuhan air, frekuensi penyiraman, kebutuhan cahaya, pemupukan, dan waktu panen.

| Operasi   | Deskripsi                                           |
| --------- | --------------------------------------------------- |
| ➕ Create | Admin menambah panduan budidaya untuk suatu tanaman |
| 👁️ Read   | User melihat dan memfilter panduan budidaya         |
| ✏️ Update | Admin memperbarui panduan                           |
| 🗑️ Delete | Admin menghapus panduan                             |

> 📝 **Catatan**
>
> - Modul **Katalog Tanaman** dan **Panduan Budidaya** tetap dua modul terpisah dengan ownership berbeda, meskipun di sisi pengguna keduanya tampil sebagai satu halaman _Plant Detail_.
> - CRUD Admin untuk kedua modul tersebut dibuat dengan **Views, Template, dan Form khusus**, bukan Django Admin bawaan, agar memenuhi definisi modul pada ketentuan tugas.
> - Setiap modul dikembangkan pada **branch Git terpisah** sesuai PIC masing-masing.

---

## 🗄️ Daftar Model & PIC

| Model                   | Deskripsi                                                                                                                                               | PIC      |
| ----------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------- | -------- |
| `User`                  | Model bawaan Django untuk autentikasi (username, password)                                                                                              | Jihan    |
| `UserProfile`           | Data profil tambahan (nama, foto profil), relasi 1:1 dengan `User`                                                                                      | Hafidz   |
| `Plant`                 | Data master tanaman: identitas, gambar, rentang cuaca ideal, media tanam, kebutuhan cahaya, dan kebutuhan ruang tanam sebagai pembanding input opsional | Bobby    |
| `CultivationGuide`      | Panduan budidaya tanaman, relasi 1:1 dengan `Plant`                                                                                                     | Nicholas |
| `PlantCollection`       | Koleksi tanaman pribadi pengguna (foto, judul, deskripsi)                                                                                               | Zhafira  |
| `RecommendationHistory` | Snapshot input lokasi, media, luas lahan dan sunlight (nullable), data cuaca, faktor penilaian, dan hasil rekomendasi                                   | Jihan    |

> ⚠️ Model dan PIC masih dapat disesuaikan dengan kebutuhan implementasi.

---

## 🔌 Eksternal API

| API                                                 | Fungsi                                                                                        |    API Key     |
| --------------------------------------------------- | --------------------------------------------------------------------------------------------- | :------------: |
| ☁️ **[Open-Meteo](https://open-meteo.com/en/docs)** | Data suhu, kelembapan, dan curah hujan berdasarkan koordinat, sebagai input rule-based engine | ❌ Tidak perlu |
| 🌿 **[Perenual](https://perenual.com/docs/api)**    | Sumber kandidat tanaman dan sebagian detail katalog (sunlight, watering, care level, dll.)    |    ✅ Perlu    |

**Catatan Perenual:** API dipakai saat seeding, bukan pada setiap halaman katalog. Paket gratis membatasi detail spesies ke ID 1–3000 dan 100 request/hari. Tanaman yang tidak punya match tepercaya tetap dapat dicatat sebagai data NANEM lokal. Lihat [alur kurasi katalog](apps/plants/seed_data/README.md).

**Mock API:** tidak diperlukan untuk saat ini karena kebutuhan data tanaman sudah terpenuhi lewat seed dari Perenual.

> ⚠️ External API dapat berubah sesuai ketersediaan dan feasibility implementasi.

---

## 🔐 User Role

| Fitur                                |      👻 Guest       |      👤 User       | 🛡️ Admin |
| ------------------------------------ | :-----------------: | :----------------: | :------: |
| Rekomendasi Tanaman                  | ✅ (tidak disimpan) | ✅ (bisa disimpan) |    ✅    |
| Lihat, cari & filter Katalog Tanaman |         ❌          |         ✅         |    ✅    |
| Detail Tanaman + Panduan Budidaya    |         ❌          |         ✅         |    ✅    |
| CRUD Riwayat Rekomendasi\*           |         ❌          |         ✅         |    ✅    |
| CRUD Profil Pengguna                 |         ❌          |         ✅         |    ✅    |
| CRUD Koleksi Tanaman                 |         ❌          |         ✅         |    ✅    |
| CRUD Katalog Tanaman                 |         ❌          |         ❌         |    ✅    |
| CRUD Panduan Budidaya                |         ❌          |         ❌         |    ✅    |

\* Hasil rekomendasi tidak dapat diubah manual.

**🎯 Target utama:** pemilik lahan skala kecil, masyarakat yang ingin mulai bercocok tanam, dan pemula yang belum tahu tanaman apa yang cocok dengan kondisi lingkungannya.

---

## 📸 Penjelasan Fitur

> 🚧 Bagian ini masih dalam proses pengisian — akan dilengkapi tangkapan layar dan penjelasan tiap fitur.

### 🔍 Rekomendasi & Riwayat

_(Tangkap layar & penjelasan menyusul)_

### 👤 Profil Pengguna & Autentikasi

_(Tangkap layar & penjelasan menyusul)_

### 📔 Koleksi Tanaman

_(Tangkap layar & penjelasan menyusul)_

### 📚 Katalog Tanaman

_(Tangkap layar & penjelasan menyusul)_

### 🧑‍🌾 Panduan Budidaya

_(Tangkap layar & penjelasan menyusul)_

---

## ⚙️ Instalasi & Menjalankan Secara Lokal

Ikuti langkah berikut untuk menjalankan NANEM di komputer kamu:

### 1. Clone repository

```bash
git clone https://github.com/PBP-C13-25/NANEM.git
cd NANEM
```

### 2. Buat & aktifkan virtual environment

```bash
python -m venv env

# Windows
env\Scripts\activate

# macOS/Linux
source env/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Siapkan environment variables

Buat file `.env` di root project (lihat `.env.example` kalau ada), minimal berisi:

```env
SECRET_KEY=ganti-dengan-secret-key-kamu
DEBUG=True
```

### 5. Jalankan migration

```bash
python manage.py migrate
```

### 6. (Opsional) Buat akun admin

```bash
python manage.py createsuperuser
```

### 7. (Opsional) Isi data awal tanaman dan panduan

```bash
python manage.py seed_plants --import-selected
python manage.py seed_guides
```

Jalankan setelah migrasi. Import ini memakai data kurasi dari repo dan tidak memerlukan API key Perenual.

### 8. Jalankan server

```bash
python manage.py runserver
```

Buka [http://127.0.0.1:8000](http://127.0.0.1:8000) di browser.

### 9. Menjalankan test

```bash
python manage.py test
```

Atau dengan laporan coverage:

```bash
coverage run manage.py test
coverage report -m
```

---
 
## ⚠️ Keterbatasan yang Diketahui
 
- *Foto yang di-upload berpotensi hilang setelah redeploy.* Foto koleksi dan foto profil disimpan di folder media/ di dalam container aplikasi, sehingga dapat hilang jika container dibuat ulang saat deploy. Data lain di database tetap aman. Solusi ke depannya adalah memindahkan penyimpanan media ke layanan eksternal seperti Cloudinary.
---

---

## 🤖 Penggunaan AI

Selama pengembangan NANEM, tim menggunakan asisten AI (seperti Claude) sebagai teman diskusi dan alat bantu, antara lain untuk:

- 💬 **Diskusi perancangan:** alur tiap modul, struktur data, pembagian peran user dan admin, serta integrasi antarmodul.
- 🛠️ **Perbaikan dan revisi kode:** menyesuaikan kode berdasarkan masukan code review agar perbaikan lebih cepat dan konsisten.
- 🔍 **Code review dan Git:** membantu menganalisis perubahan pada pull request, menyusun komentar review, serta merumuskan pesan commit.
- 📚 **Pengumpulan data seed:** mencari sumber data tanaman dan panduan budidaya, yang kemudian di-cross-check manual sebelum dipakai.
- 🧪 **Pengujian:** membantu menyusun unit test dan memeriksa kode untuk mencapai target coverage.
- 🔀 **Alur kerja Git:** membantu menganalisis perubahan pada pull request saat code review, menyusun komentar review, dan menulis pesan commit.
  Keputusan akhir mengenai alur dan fitur tetap ditentukan oleh tim. Seluruh kode yang digunakan telah dipahami, disesuaikan, dan diuji sendiri oleh PIC masing-masing modul.

---

## 🔗 Tautan Penting

|                       | Tautan                                                                                          |
| --------------------- | ----------------------------------------------------------------------------------------------- |
| 🚀 **Deployment PWS** | https://jihan-nabiilah-nanem.pws.cs.ui.ac.id/                                                   |
| 🎨 **Figma (Low-Fi)** | [Buka Figma](https://www.figma.com/design/cHfPMtY5z1b3hZdhOH6qLj/Untitled?t=8elytltRLo4KhqEf-1) |
| 📱 **APK Android** | [GitHub Releases NANEM Mobile](https://github.com/PBP-C13-25/NANEM-mobile/releases) |
| 🎬 **Video Promosi** | [Tonton video NANEM di YouTube](https://youtu.be/W60vR6FZoH8) |

Setelah APK terbit, isi `APK_URL` di environment PWS dengan URL unduhan `app-release.apk` dari rilis tersebut agar tombol **Unduh APK** tampil di halaman depan.
