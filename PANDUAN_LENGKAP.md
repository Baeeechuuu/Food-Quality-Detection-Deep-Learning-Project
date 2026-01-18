# 🍎 Panduan Lengkap - Sistem Deteksi Kualitas Makanan dengan AI

## 📖 Daftar Isi
1. [Pengenalan](#pengenalan)
2. [Persiapan](#persiapan)
3. [Instalasi](#instalasi)
4. [Training Model](#training-model)
5. [Menjalankan Aplikasi Web](#menjalankan-aplikasi-web)
6. [Cara Menggunakan](#cara-menggunakan)
7. [Troubleshooting](#troubleshooting)

---

## 🎯 Pengenalan

Sistem ini adalah aplikasi web berbasis AI yang dapat mendeteksi kualitas makanan (segar atau busuk) menggunakan teknologi **Vision Transformer (ViT)** - arsitektur deep learning terkini untuk klasifikasi gambar.

### Fitur Utama:
- ✅ Deteksi 9 jenis makanan berbeda
- ✅ Akurasi tinggi (95%+)
- ✅ Interface web yang modern dan responsif
- ✅ Hasil prediksi real-time
- ✅ Rekomendasi berdasarkan hasil analisis

### Jenis Makanan yang Didukung:
1. Apel (Apples)
2. Pisang (Banana)
3. Pare (Bitter Gourd)
4. Paprika (Capsicum)
5. Timun (Cucumber)
6. Okra
7. Jeruk (Oranges)
8. Kentang (Potato)
9. Tomat (Tomato)

**Total Kategori:** 18 (9 segar + 9 busuk)

---

## 🛠️ Persiapan

### Kebutuhan Sistem:
- **Python:** Versi 3.8 atau lebih tinggi
- **RAM:** Minimal 4GB (8GB direkomendasikan untuk training)
- **Storage:** Minimal 5GB ruang kosong
- **GPU:** Opsional (akan mempercepat training secara signifikan)

### Cek Versi Python:
```bash
python --version
```
atau
```bash
python3 --version
```

---

## 📦 Instalasi

### Langkah 1: Buka Terminal/Command Prompt
- **Windows:** Tekan `Win + R`, ketik `cmd`, tekan Enter
- **Mac/Linux:** Buka Terminal

### Langkah 2: Masuk ke Folder Project
```bash
cd D:\FinalProject_deep_learning_food_detection
```

### Langkah 3: Install Dependencies

**Cara Otomatis (Direkomendasikan):**

**Windows:**
```bash
run_app.bat
```

**Mac/Linux:**
```bash
chmod +x run_app.sh
./run_app.sh
```

**Cara Manual:**
```bash
pip install -r requirements.txt
```

### Verifikasi Instalasi:
```bash
python -c "import tensorflow; print('TensorFlow:', tensorflow.__version__)"
python -c "import flask; print('Flask:', flask.__version__)"
```

---

## 🎓 Training Model

**PENTING:** Sebelum menjalankan aplikasi web, Anda HARUS melatih model terlebih dahulu!

### Langkah 1: Pastikan Dataset Tersedia
Struktur folder dataset harus seperti ini:
```
dataset_food_quality/
└── train/
    ├── freshapples/
    │   ├── image1.jpg
    │   ├── image2.jpg
    │   └── ...
    ├── rottenapples/
    │   ├── image1.jpg
    │   └── ...
    ├── freshbanana/
    ├── rottenbanana/
    └── ... (dan seterusnya)
```

### Langkah 2: Jalankan Training
```bash
python food_quality_detection.py
```

### Proses Training:
1. **Loading Dataset** (~1-2 menit)
   - Memuat semua gambar dari folder dataset
   - Membuat split train/validation (80/20)

2. **Training** (~1-3 jam tergantung hardware)
   - Epoch 1/12... 
   - Epoch 2/12...
   - ...
   - Training Loss, Accuracy akan ditampilkan

3. **Evaluation** (~2-5 menit)
   - Menghitung akurasi, precision, recall
   - Membuat confusion matrix
   - Menyimpan visualisasi

4. **Saving Assets** (~1 menit)
   - Menyimpan model weights
   - Menyimpan konfigurasi
   - Menyimpan class information

### Output Training:
Setelah training selesai, akan dibuat folder-folder berikut:
- `vit_checkpoints/` - Model weights (vit_food_quality.h5)
- `model_assets/` - Konfigurasi model
- `vit_plots/` - Grafik training dan confusion matrix
- `vit_logs/` - TensorBoard logs

### Tips Training:
- ⚡ Jika punya GPU, pastikan TensorFlow dapat mengaksesnya
- 💾 Pastikan ada cukup ruang disk (minimal 2GB)
- ⏱️ Jangan tutup terminal selama training
- 📊 Anda bisa melihat grafik training di folder `vit_plots/`

---

## 🚀 Menjalankan Aplikasi Web

Setelah training selesai, Anda bisa menjalankan aplikasi web.

### Cara 1: Menggunakan Script Otomatis (Mudah)

**Windows:**
```bash
run_app.bat
```

**Mac/Linux:**
```bash
./run_app.sh
```

### Cara 2: Manual

```bash
python app.py
```

### Output yang Diharapkan:
```
============================================================
INITIALIZING FLASK APP - AI FOOD QUALITY DETECTION
============================================================
Loading model assets...
✓ Loaded class_info: 18 classes
✓ Loaded model_config
✓ Loaded preprocess_params
Initializing model architecture...
Loading model weights from vit_checkpoints\vit_food_quality.h5...
✓ Model loaded successfully!

============================================================
MODEL LOADED SUCCESSFULLY!
============================================================

Supported classes:
  0: freshapples
  1: freshbanana
  2: freshbittergourd
  ...

============================================================
STARTING FLASK SERVER...
============================================================

🚀 Server running at: http://127.0.0.1:5000
📊 Access the web interface at: http://127.0.0.1:5000
```

### Mengakses Aplikasi:
1. Buka browser (Chrome, Firefox, Edge, dll)
2. Ketik di address bar: `http://127.0.0.1:5000`
3. Tekan Enter

---

## 📱 Cara Menggunakan Aplikasi Web

### 1. Upload Gambar
Ada 2 cara upload gambar:

**Cara A: Klik Upload**
- Klik area bertuliskan "Click or drag image here"
- Pilih file gambar dari komputer
- Klik "Open"

**Cara B: Drag & Drop**
- Buka folder yang berisi gambar
- Drag (seret) gambar ke area upload
- Drop (lepas) gambar

### 2. Analyze Gambar
- Setelah gambar ter-upload, tombol "Analyze Food Quality" akan aktif
- Klik tombol tersebut
- Tunggu beberapa detik (biasanya < 2 detik)

### 3. Lihat Hasil
Hasil akan menampilkan:
- **Status:** FRESH (Segar) atau ROTTEN (Busuk)
- **Food Type:** Jenis makanan yang terdeteksi
- **Confidence Level:** Tingkat kepercayaan model (0-100%)
- **Recommendation:** Rekomendasi untuk Anda

### 4. Upload Gambar Lain
- Klik tombol "Remove" untuk menghapus gambar
- Ulangi proses dari langkah 1

---

## 🔍 Memahami Hasil Prediksi

### Contoh Output:

#### Hasil 1: Makanan Segar ✅
```
FRESH ✓ Safe to Eat
Food Type: Apples
Confidence Level: 96.5%
━━━━━━━━━━━━━━━━━━━━━ [96.5%]

💡 Recommendation:
This food appears to be fresh and safe to consume. 
Store it properly to maintain its quality.
```

#### Hasil 2: Makanan Busuk ❌
```
ROTTEN ✗ Not Safe
Food Type: Banana
Confidence Level: 94.2%
━━━━━━━━━━━━━━━━━━━━━ [94.2%]

💡 Recommendation:
This food appears to be rotten. We recommend not 
consuming it to avoid potential health risks.
```

### Interpretasi Confidence Level:
- **90-100%:** Sangat yakin - hasil akurat
- **80-89%:** Cukup yakin - hasil kemungkinan akurat
- **70-79%:** Kurang yakin - pertimbangkan faktor lain
- **< 70%:** Tidak yakin - coba gambar yang lebih jelas

---

## 🐛 Troubleshooting

### Problem 1: Model Not Found
**Error:**
```
FileNotFoundError: Model checkpoint not found at vit_checkpoints/vit_food_quality.h5
```

**Solusi:**
Anda belum training model. Jalankan:
```bash
python food_quality_detection.py
```

---

### Problem 2: Module Not Found
**Error:**
```
ModuleNotFoundError: No module named 'flask'
atau
ModuleNotFoundError: No module named 'tensorflow'
```

**Solusi:**
Install dependencies:
```bash
pip install -r requirements.txt
```

Jika masih error, coba upgrade pip:
```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

---

### Problem 3: Port Already in Use
**Error:**
```
OSError: [Errno 48] Address already in use
```

**Solusi:**
Port 5000 sudah digunakan aplikasi lain.

**Windows:**
```bash
netstat -ano | findstr :5000
taskkill /PID <PID_NUMBER> /F
```

**Mac/Linux:**
```bash
lsof -ti:5000 | xargs kill -9
```

Atau ubah port di `app.py`:
```python
app.run(debug=True, host='0.0.0.0', port=5001)  # Ganti 5000 ke 5001
```

---

### Problem 4: GPU Out of Memory
**Error:**
```
ResourceExhaustedError: OOM when allocating tensor
```

**Solusi:**
Kurangi batch size di `food_quality_detection.py`:
```python
BATCH_SIZE = 16  # Dari 32 ke 16
# Atau lebih kecil lagi: BATCH_SIZE = 8
```

---

### Problem 5: Gambar Tidak Bisa Di-Upload
**Error di browser:** "Invalid file type"

**Solusi:**
- Pastikan file format: PNG, JPG, atau JPEG
- Ukuran file maksimal: 10MB
- Coba compress gambar jika terlalu besar

---

### Problem 6: Prediksi Salah/Tidak Akurat

**Penyebab:**
- Gambar blur/buram
- Pencahayaan kurang
- Objek terlalu kecil
- Background yang ramai

**Solusi:**
Ambil foto yang lebih baik:
- ✅ Fokus pada makanan
- ✅ Pencahayaan cukup
- ✅ Background sederhana
- ✅ Ukuran objek cukup besar
- ✅ Gambar tidak blur

---

## 📞 Bantuan Tambahan

### Cek Status Server
Akses: `http://127.0.0.1:5000/health`

Response:
```json
{
  "status": "healthy",
  "model_loaded": true,
  "num_classes": 18
}
```

### Lihat Daftar Class
Akses: `http://127.0.0.1:5000/classes`

Response:
```json
{
  "success": true,
  "classes": ["freshapples", "rottenapples", ...],
  "num_classes": 18
}
```

---

## 🎓 Informasi Teknis

### Arsitektur Model:
- **Model:** Vision Transformer (ViT)
- **Image Size:** 224x224 pixels
- **Patch Size:** 16x16 pixels
- **Embedding Dim:** 256
- **Layers:** 8 transformer blocks
- **Attention Heads:** 8
- **Parameters:** ~10 million

### Tech Stack:
- **Backend:** Flask (Python web framework)
- **AI/ML:** TensorFlow 2.13
- **Frontend:** HTML5, TailwindCSS, JavaScript
- **Image Processing:** Pillow (PIL)

---

## 📝 Catatan Penting

1. ⚠️ **Training Wajib:** Aplikasi tidak akan berjalan tanpa model yang sudah di-training
2. 💾 **Backup Model:** Simpan folder `vit_checkpoints` dan `model_assets` sebagai backup
3. 🔒 **Privacy:** Gambar yang di-upload akan dihapus otomatis setelah prediksi
4. 🌐 **Network:** Aplikasi berjalan secara lokal (localhost), tidak perlu internet

---

## ✅ Checklist Sebelum Mulai

- [ ] Python 3.8+ terinstall
- [ ] Dependencies terinstall (`pip install -r requirements.txt`)
- [ ] Dataset tersedia di folder `dataset_food_quality/train/`
- [ ] Model sudah di-training (`python food_quality_detection.py`)
- [ ] File `vit_checkpoints/vit_food_quality.h5` sudah ada
- [ ] Folder `model_assets/` sudah berisi file-file konfigurasi

---

## 🎉 Selamat!

Jika semua langkah sudah diikuti, aplikasi Anda seharusnya sudah berjalan dengan baik!

**Enjoy using the AI Food Quality Detection System! 🍎🍌🥒**

---

**Dibuat dengan ❤️ menggunakan Vision Transformer & Deep Learning**

