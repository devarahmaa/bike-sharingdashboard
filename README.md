Proyek Analisis Data Sistem Bike Sharing

Diskripsi Proyek
Proyek ini bertujuan untuk menganalisis dataset Bike Sharing untuk memahami pola penggunaan sepeda berdasakan kondisi cuaca, waktu, dan faktor lingkungan lainnya. Analisis ini memberikan wawasan bagi pengelola sistem untuk mengoptimal distribusi dan ketersediaan sepeda.

Pertanyaan Bisnis
1. Bagaimana hubungan antara suhu, kelembapan, dan kecepatan angin terhadap rata-rata jumlah penyewaan bike harian pada tahun 2011-2012, serta pada kondisi cuaca seperti apa jumlah penyewaan mencapai nilai tertinggi dan terendah?
2. Bagaimana distribusi jumlah penyewaan bike pada setiap jam dalam sehari, serta bagaimana perbedaannya antara hari kerja dan hari libur selama tahun 2011-2012?
3. Bagaimana pengelompokan tingkat penyewaan bike berdasarkan interval waktu (jam) dan tingkat jumlah penyewaan selama tahun 2011-2012, serta bagaimana karakteristik masing-masing kelompok tersebut?

Struktur Folder
- `Dashboard.py`
- `notebook.ipnyb`
- `day.csv`
- `hour.csv`
- `requirements.txt`
- `README.md`

Setup Environment
Untuk menjalankan dashboard, pastikan telah menginstal dependensi yang diperlukan:

```bash
pip install -r requirements.txtProyek Analisis Data Sistem Bike Sharing
pip install -r requirements.txt
streamlit run dashboard.py
