# Career Salary Advisor

**Know Your Worth. Shape Your Future.**

Career Salary Advisor merupakan aplikasi berbasis web yang dirancang untuk memberikan estimasi gaji berdasarkan profil pekerjaan serta mengevaluasi daya saing kompetensi pengguna.

Aplikasi ini mengintegrasikan **Machine Learning** dan **Fuzzy Logic Mamdani** untuk menghasilkan prediksi gaji, membandingkannya dengan acuan pasar, serta memberikan rekomendasi pengembangan karier.

---

## Preview

**Career Salary Advisor — Noir Gold Edition**

Aplikasi menggunakan kombinasi warna hitam, charcoal, ivory, dan gold untuk menghadirkan antarmuka yang minimalis, modern, dan profesional.

---

## Fitur Utama

### 1. Salary Prediction

Menghasilkan estimasi gaji berdasarkan informasi profil pekerjaan, meliputi:

- Posisi pekerjaan.
- Pengalaman kerja.
- Pendidikan terakhir.
- Industri.
- Ukuran perusahaan.
- Lokasi pekerjaan.
- Sistem kerja.
- Jumlah keterampilan.
- Jumlah sertifikasi.

### 2. Salary Benchmark

Menyediakan informasi pembanding berupa:

- Estimasi gaji bulanan.
- Estimasi gaji tahunan.
- Rentang gaji wajar.
- Acuan gaji pasar berdasarkan posisi pekerjaan.

### 3. Fuzzy Logic Evaluation

Mengevaluasi daya saing profil berdasarkan beberapa variabel:

- Perbandingan gaji dengan acuan pasar.
- Pengalaman kerja.
- Kompetensi berdasarkan keterampilan dan sertifikasi.

Hasil evaluasi ditampilkan dalam bentuk skor daya saing, status profil, dan rekomendasi pengembangan karier.

---

## Teknologi yang Digunakan

| Teknologi | Kegunaan |
|---|---|
| Python | Bahasa pemrograman utama |
| Streamlit | Pengembangan antarmuka web |
| Pandas | Pengolahan dan manipulasi data |
| NumPy | Operasi numerik |
| Scikit-learn | Implementasi Machine Learning |
| Joblib | Penyimpanan dan pemuatan model |
| Matplotlib | Visualisasi fungsi keanggotaan Fuzzy |

### Metode yang Digunakan

**Machine Learning — Log-Linear Ridge Regression**

Digunakan untuk memperkirakan gaji berdasarkan karakteristik profil pekerjaan. Metode ini menggabungkan transformasi logaritmik dengan algoritma Ridge Regression untuk membangun model prediksi.

**Fuzzy Logic — Mamdani**

Digunakan untuk mengevaluasi daya saing profil berdasarkan variabel yang telah ditentukan melalui fungsi keanggotaan dan aturan fuzzy. Hasil proses defuzzifikasi digunakan untuk menghasilkan skor evaluasi dan rekomendasi karier.

---

## Struktur Proyek

```text
carrer_salary/
│
├── .github/
│
├── assets/
│   ├── style.css
│   ├── animations.js
│   └── navbar.js
│
├── app.py
├── fuzzy_engine.py
├── predictor_service.py
├── salary_model.joblib
├── requirements.txt
├── README.md
└── .gitignore
```

### Deskripsi Folder dan File

| Folder/File | Fungsi |
|---|---|
| `.github/` | Menyimpan konfigurasi dan kebutuhan pendukung repository GitHub. |
| `assets/` | Menyimpan file pendukung tampilan dan interaksi antarmuka aplikasi. |
| `assets/style.css` | Mengatur styling, layout, warna, tipografi, dan tampilan komponen aplikasi. |
| `assets/animations.js` | Mengatur animasi dan efek interaktif pada halaman aplikasi. |
| `assets/navbar.js` | Mengatur interaksi navigasi, termasuk menu navbar. |
| `app.py` | Menangani antarmuka Streamlit, alur aplikasi, input pengguna, dan penampilan hasil analisis. |
| `fuzzy_engine.py` | Mengimplementasikan metode Fuzzy Logic Mamdani untuk mengevaluasi daya saing profil dan menghasilkan rekomendasi karier. |
| `predictor_service.py` | Menangani pemuatan model, pengolahan input, prediksi gaji, dan integrasi proses evaluasi. |
| `salary_model.joblib` | Menyimpan model Machine Learning beserta komponen pendukung prediksi. |
| `requirements.txt` | Berisi daftar library dan dependensi Python yang diperlukan untuk menjalankan aplikasi. |
| `README.md` | Berisi dokumentasi proyek, fitur, teknologi, struktur folder, dan panduan instalasi. |
| `.gitignore` | Mengatur file dan folder yang tidak disertakan dalam Git repository, termasuk dataset CSV. |

---

## Instalasi dan Penggunaan

### 1. Clone Repository

```bash
git clone https://github.com/akbarramadhn/CareerSalaryAdvistor.git
```

### 2. Masuk ke Folder Proyek

```bash
cd carrer_salary
```

Sesuaikan nama folder apabila repository hasil clone menggunakan nama direktori yang berbeda.

### 3. Install Dependencies

Pastikan Python sudah terpasang, kemudian jalankan:

```bash
pip install -r requirements.txt
```

### 4. Jalankan Aplikasi

Jalankan perintah berikut dari direktori utama proyek:

```bash
streamlit run app.py
```

Aplikasi akan berjalan melalui browser menggunakan alamat lokal yang diberikan oleh Streamlit.

---

## Deployment

Aplikasi dapat di-deploy menggunakan **Streamlit Community Cloud** dengan menghubungkan repository GitHub.

Langkah umum:

1. Pastikan seluruh file aplikasi dan model yang dibutuhkan sudah tersedia di repository.
2. Pastikan `requirements.txt` sudah tersedia dan berisi dependensi yang diperlukan.
3. Hubungkan repository GitHub ke Streamlit Community Cloud.
4. Pilih `app.py` sebagai main file.
5. Jalankan proses deployment.

---

## Catatan

- File model `salary_model.joblib` diperlukan agar aplikasi dapat melakukan prediksi.
- Dataset CSV tidak disertakan dalam repository.
- File pendukung seperti CSS dan JavaScript harus tetap berada di dalam folder `assets` agar dapat dimuat oleh aplikasi.
- Pastikan penggunaan dan distribusi model maupun data telah memperoleh izin dari pemiliknya.
- Hasil prediksi merupakan estimasi berdasarkan model, bukan jaminan besaran gaji yang akan diterima.
- Hasil evaluasi Fuzzy Logic merupakan indikator pendukung untuk memahami daya saing profil, bukan penilaian mutlak terhadap kemampuan seseorang.

---

## Author

**Career Salary Advisor**

*Machine Learning & Fuzzy Logic Based Career Analysis System.*
