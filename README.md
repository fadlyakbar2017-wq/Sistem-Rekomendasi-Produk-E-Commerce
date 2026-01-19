# Sistem Rekomendasi Produk E-Commerce Menggunakan Machine Learning

## 📌 Deskripsi
Proyek ini merupakan implementasi **sistem rekomendasi produk e-commerce** menggunakan algoritma **Machine Learning sederhana berbasis popularitas produk**.  
Sistem dikembangkan menggunakan **Python** dan **Flask**, serta dijalankan secara **local environment** tanpa Google Colab.

Sistem rekomendasi ini membantu pengguna dalam menemukan produk yang relevan berdasarkan data transaksi pengguna e-commerce.

---

## 🚀 Fitur
- Rekomendasi produk berdasarkan tingkat popularitas
- Input User ID melalui web
- Menampilkan daftar produk rekomendasi
- Aplikasi web sederhana berbasis Flask
- Menggunakan dataset e-commerce dari Kaggle

---

## 📊 Dataset
Dataset yang digunakan berasal dari **Kaggle** dan disimpan dalam file:


### Kolom Dataset
| Kolom | Deskripsi |
|-----|----------|
| event_time | Waktu transaksi |
| order_id | ID pesanan |
| product_id | ID produk |
| category_id | ID kategori |
| category_code | Kode kategori |
| brand | Merek produk |
| price | Harga produk |
| user_id | ID pengguna |

---

## 🧠 Metode
Metode yang digunakan adalah **Popularity-Based Recommendation**, yaitu:
- Produk direkomendasikan berdasarkan frekuensi pembelian tertinggi
- Produk yang sudah pernah dibeli oleh pengguna tidak direkomendasikan kembali

Metode ini dipilih karena efisien, ringan, dan cocok untuk dataset berukuran besar.

---

## 🛠 Teknologi
- Python 3
- Flask
- Pandas
- NumPy
- HTML & CSS

---

## 📁 Struktur Folder
rekomendasi_ecommerce/
│
├── app.py
├── model.py
├── kz.csv
├── templates/
│ └── index.html
├── venv/
└── README.md

---

## ▶️ Cara Menjalankan Aplikasi

### 1️⃣ Aktifkan Virtual Environment
```cmd
venv\Scripts\activate
pip install flask pandas numpy
python app.py
http://127.0.0.1:5000
🧪 Pengujian

Pengujian dilakukan secara fungsional dengan memastikan:

Aplikasi berjalan tanpa error

Rekomendasi produk ditampilkan dengan benar

Input pengguna diproses dengan baik

📈 Pengembangan Selanjutnya

Implementasi Collaborative Filtering

Penyimpanan data menggunakan database

Penambahan fitur login pengguna

Peningkatan tampilan UI/UX

Evaluasi performa sistem rekomendasi

✅ Kesimpulan

Sistem rekomendasi produk e-commerce berbasis Machine Learning sederhana berhasil diimplementasikan menggunakan Python dan Flask. Sistem ini mampu memberikan rekomendasi produk secara otomatis berdasarkan data transaksi pengguna dan dapat dikembangkan lebih lanjut.

📌 Catatan:

---

Kalau mau, aku bisa:
- 🔥 Tambahin **badge GitHub (Python, Flask, License)**
- 🔥 Bikin **deskripsi repo + tagline**
- 🔥 Ngerapihin biar kelihatan **proyek skripsi / tugas akhir**

Tinggal bilang aja mau yang mana 😄
