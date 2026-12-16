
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
Mengevaluasi daya saing profil berdasarkan:
- Perbandingan gaji dengan acuan pasar.
- Pengalaman kerja.
- Kompetensi berdasarkan keterampilan dan sertifikasi.

Hasil evaluasi ditampilkan dalam bentuk skor daya saing, status profil, dan rekomendasi karier.

---

## Teknologi yang Digunakan

| Teknologi | Kegunaan |
|---|---|
| Python | Bahasa pemrograman utama |
| Streamlit | Pengembangan antarmuka web |
| Pandas | Pengolahan data |
| NumPy | Operasi numerik |
| Scikit-learn | Implementasi Machine Learning |
| Joblib | Penyimpanan dan pemuatan model |
| Matplotlib | Visualisasi fungsi keanggotaan Fuzzy |

### Metode yang Digunakan

**Machine Learning — Log-Linear Ridge Regression**

Digunakan untuk memperkirakan gaji berdasarkan karakteristik profil pekerjaan.

**Fuzzy Logic — Mamdani**

Digunakan untuk mengevaluasi daya saing kompetensi dan menghasilkan rekomendasi berdasarkan aturan fuzzy.

---

## Struktur Proyek

```text
career-salary-advisor/
│
├── .github/
├── app.py
├── fuzzy_engine.py
├── predictor_service.py
├── salary_model.joblib
├── requirements.txt
├── README.md
└── .gitignore
```

### Deskripsi File

| File | Fungsi |
|---|---|
| `app.py` | Antarmuka dan alur aplikasi Streamlit |
| `fuzzy_engine.py` | Implementasi Fuzzy Logic Mamdani |
| `predictor_service.py` | Integrasi model Machine Learning dan Fuzzy Logic |
| `salary_model.joblib` | Artefak model dan informasi pendukung prediksi |
| `requirements.txt` | Daftar dependensi Python |

---

## Instalasi dan Penggunaan

### 1. Clone Repository

```bash
git clone https://github.com/USERNAME/REPOSITORY.git
```

Ganti `USERNAME` dan `REPOSITORY` sesuai alamat repository GitHub.

### 2. Masuk ke Folder Proyek

```bash
cd REPOSITORY
```

### 3. Install Dependencies

Pastikan Python sudah terpasang, kemudian jalankan:

```bash
pip install -r requirements.txt
```

### 4. Jalankan Aplikasi

```bash
streamlit run app.py
```

Aplikasi akan berjalan melalui browser menggunakan alamat lokal yang diberikan oleh Streamlit.

---

## Deployment

Aplikasi dapat di-deploy menggunakan **Streamlit Community Cloud** dengan menghubungkan repository GitHub.

Langkah umum:
1. Simpan seluruh file aplikasi dan model yang dibutuhkan di repository.
2. Pastikan `requirements.txt` sudah tersedia.
3. Hubungkan repository GitHub ke Streamlit Community Cloud.
4. Pilih `app.py` sebagai main file.
5. Jalankan deployment.

---

## Catatan

- File model `salary_model.joblib` diperlukan agar aplikasi dapat melakukan prediksi.
- Dataset CSV tidak disertakan dalam repository.
- Pastikan penggunaan dan distribusi model maupun data telah memperoleh izin dari pemiliknya.
- Hasil prediksi merupakan estimasi berdasarkan model, bukan jaminan besaran gaji yang akan diterima.

---

## Author

**Career Salary Advisor**

Machine Learning & Fuzzy Logic Based Career Analysis System.
