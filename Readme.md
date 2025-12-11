# SPILAS
---
SPILAS adalah sebuah proyek tugas akhir untuk mata kuliah **Cryptocurrency**, yang berfokus pada proses:
- Pengambilan (fetching) data,
- Penyimpanan data ke dalam database, dan
- Analisis data terkait topik cryptocurrency.

## 🚀 Fitur Utama
- Pengambilan data harga cryptocurrency secara otomatis melalui platform serpapi.
- Penyimpanan data ke database (contoh: PostgreSQL / MySQL / MongoDB).
- Analisis data historis seperti tren harga, volatilitas, dan visualisasi.
- API / dashboard (opsional jika ada dalam proyekmu).



## 🛠️ Teknologi yang Digunakan
- Python 3.x  
- Library: requests, pandas, matplotlib, SQLAlchemy, dll.  
- Database: PostgreSQL / MySQL (sesuaikan dengan proyekmu)

## ⚙️ Cara Menjalankan Proyek
1. Clone repository:
   ```bash
   git clone https://github.com/username/spilas.git
   cd spilas

2. Setup enviroment
Untuk menjalankan proyek ini, kamu perlu membuat file `.env`.  
Kamu bisa mencontoh format dari file **`.env.example`**.
```.env.local
SERAPI_API_KEY = "<Your_API>"

```

2. Install dependency:
   ```
   pip install -r requirements.txt
   ```
