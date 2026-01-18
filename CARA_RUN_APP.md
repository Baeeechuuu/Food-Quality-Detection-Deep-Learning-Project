# 🚀 CARA MENJALANKAN APP.PY - Panduan Lengkap

## ⚠️ **MASALAH SAAT INI:**
TensorFlow tidak bisa diinstall karena **Windows Long Path limitation**.

## ✅ **SOLUSI TERCEPAT (5 Menit):**

### **Pilihan A: Enable Long Path (Butuh Admin + Restart)**

1. **Klik kanan** file `enable_long_paths.bat`
2. Pilih **"Run as Administrator"**  
   ![Run as Admin](https://i.imgur.com/example.png)
3. Tekan tombol apapun
4. **RESTART** komputer Anda
5. Setelah restart, jalankan di terminal:
   ```bash
   pip install tensorflow
   python app.py
   ```

---

### **Pilihan B: Gunakan Anaconda (PALING MUDAH, Tidak Perlu Admin)**

#### Step 1: Install Miniconda
- Download: https://docs.conda.io/en/latest/miniconda.html
- Install (next → next → finish)

#### Step 2: Buka Anaconda Prompt
- Tekan `Win`, ketik "Anaconda Prompt"
- Klik **Anaconda Prompt**

#### Step 3: Setup Environment
```bash
# Navigate ke project
cd D:\FinalProject_deep_learning_food_detection

# Buat environment baru
conda create -n food_ai python=3.11 -y

# Aktifkan environment
conda activate food_ai

# Install TensorFlow via conda
conda install tensorflow -c conda-forge -y

# Install dependencies lainnya
pip install flask werkzeug pillow matplotlib scikit-learn seaborn tqdm

# DONE! Sekarang jalankan app
python app.py
```

#### Step 4: Buka Browser
```
http://127.0.0.1:5000
```

---

## 📖 **Penjelasan Lengkap:**

### **Kenapa Error?**
Windows punya batasan panjang path (260 karakter). TensorFlow punya file dengan nama sangat panjang, jadi error saat install.

### **Kenapa Anaconda Solusi Terbaik?**
- ✅ Tidak butuh admin rights
- ✅ Tidak perlu restart
- ✅ Tidak ada masalah Long Path
- ✅ Environment management lebih baik
- ✅ Banyak package sudah pre-built

---

## 🎯 **Quick Commands (Setelah TensorFlow Terinstall)**

### Jalankan App:
```bash
python app.py
```

### Cek Setup:
```bash
python check_setup.py
```

### Test TensorFlow:
```bash
python -c "import tensorflow as tf; print(tf.__version__)"
```

---

## 📺 **Visual Guide:**

```
┌─────────────────────────────────────────────────────────┐
│  WORKFLOW NORMAL                                        │
├─────────────────────────────────────────────────────────┤
│                                                         │
│  1. Install Dependencies                                │
│     ├─ pip install tensorflow      ❌ ERROR (Long Path)│
│     └─ pip install -r requirements.txt                  │
│                                                         │
│  2. Run App                                             │
│     └─ python app.py                                    │
│                                                         │
│  3. Open Browser                                        │
│     └─ http://127.0.0.1:5000                           │
│                                                         │
└─────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────┐
│  WORKFLOW DENGAN ANACONDA (RECOMMENDED)                 │
├─────────────────────────────────────────────────────────┤
│                                                         │
│  1. Install Miniconda                                   │
│     └─ Download dari website → Install                  │
│                                                         │
│  2. Open Anaconda Prompt                                │
│     └─ Win → ketik "Anaconda Prompt"                   │
│                                                         │
│  3. Create & Activate Environment                       │
│     ├─ conda create -n food_ai python=3.11 -y          │
│     └─ conda activate food_ai                           │
│                                                         │
│  4. Install TensorFlow via Conda                        │
│     └─ conda install tensorflow -c conda-forge -y      │
│                                                         │
│  5. Install Other Dependencies                          │
│     └─ pip install flask werkzeug pillow ...           │
│                                                         │
│  6. Run App                                             │
│     └─ python app.py                                    │
│                                                         │
│  7. Open Browser                                        │
│     └─ http://127.0.0.1:5000                           │
│                                                         │
└─────────────────────────────────────────────────────────┘
```

---

## 🔍 **Troubleshooting:**

### ❌ `ModuleNotFoundError: No module named 'tensorflow'`
**Solusi:** TensorFlow belum terinstall
```bash
# Via pip (setelah enable Long Path):
pip install tensorflow

# Via conda (recommended):
conda install tensorflow -c conda-forge -y
```

### ❌ `ModuleNotFoundError: No module named 'flask'`
**Solusi:**
```bash
pip install flask
```

### ❌ `Port 5000 already in use`
**Solusi:** Port sudah dipakai, ganti port di `app.py` line terakhir:
```python
app.run(debug=True, host='0.0.0.0', port=5001)  # Ganti ke 5001
```

### ❌ `Model not found`
**Solusi:** Model belum di-training
```bash
python food_quality_detection.py
```

---

## 📚 **File Panduan Lengkap:**

1. **FIX_TENSORFLOW_INSTALL.md** - Solusi lengkap masalah TensorFlow
2. **PANDUAN_LENGKAP.md** - Panduan aplikasi lengkap
3. **QUICK_START.md** - Quick reference
4. **README_DEPLOYMENT.md** - Technical documentation

---

## 🎓 **Langkah Demi Langkah (Detail):**

### **MENGGUNAKAN ANACONDA (RECOMMENDED):**

#### 1. Download & Install Miniconda
```
1. Buka browser
2. Go to: https://docs.conda.io/en/latest/miniconda.html
3. Download: Miniconda3 Windows 64-bit
4. Double-click installer
5. Next → I Agree → Just Me → Next → Install
6. Tunggu sampai selesai
7. Finish
```

#### 2. Buka Anaconda Prompt
```
1. Tekan tombol Windows
2. Ketik: anaconda prompt
3. Klik: Anaconda Prompt (miniconda3)
4. Terminal akan terbuka
```

#### 3. Navigate ke Project Folder
```bash
# Di Anaconda Prompt, ketik:
d:
cd FinalProject_deep_learning_food_detection
```

#### 4. Create Conda Environment
```bash
# Buat environment baru dengan nama food_ai
conda create -n food_ai python=3.11 -y

# Tunggu sampai selesai (1-2 menit)
```

#### 5. Activate Environment
```bash
# Aktifkan environment
conda activate food_ai

# Prompt akan berubah jadi:
# (food_ai) D:\FinalProject_deep_learning_food_detection>
```

#### 6. Install TensorFlow
```bash
# Install TensorFlow via conda (TIDAK akan ada Long Path error)
conda install tensorflow -c conda-forge -y

# Tunggu 3-5 menit
# Anda akan lihat: done
```

#### 7. Install Dependencies Lainnya
```bash
# Install package lain via pip
pip install flask==2.3.3 werkzeug==2.3.7 pillow==10.0.0 matplotlib==3.7.2 scikit-learn==1.3.0 seaborn==0.12.2 tqdm==4.66.1

# Tunggu 1-2 menit
```

#### 8. Verify Installation
```bash
# Test TensorFlow
python -c "import tensorflow as tf; print('TensorFlow:', tf.__version__)"

# Test Flask
python -c "import flask; print('Flask:', flask.__version__)"

# Jika tidak ada error, SUKSES!
```

#### 9. Run Application
```bash
# Jalankan app
python app.py

# Anda akan lihat output:
# ============================================================
# INITIALIZING FLASK APP - AI FOOD QUALITY DETECTION
# ============================================================
# Loading model assets...
# ✓ Loaded class_info: 18 classes
# ...
# 🚀 Server running at: http://127.0.0.1:5000
```

#### 10. Buka Browser
```
1. Buka Chrome/Firefox/Edge
2. Ketik di address bar: http://127.0.0.1:5000
3. Tekan Enter
4. Web akan terbuka!
5. Upload gambar makanan
6. Klik "Analyze"
7. Lihat hasil prediksi!
```

---

## ✅ **Selesai!**

Sekarang aplikasi Anda sudah jalan! 🎉

### **Untuk Run App Di Lain Waktu:**

```bash
# 1. Buka Anaconda Prompt
# 2. Navigate ke project
cd D:\FinalProject_deep_learning_food_detection

# 3. Activate environment
conda activate food_ai

# 4. Run app
python app.py

# 5. Buka browser: http://127.0.0.1:5000
```

---

## 💡 **Tips:**

- 💾 Jangan hapus folder `vit_checkpoints` dan `model_assets`
- 🔄 Untuk stop server: Tekan `Ctrl + C` di terminal
- 🌐 Aplikasi hanya bisa diakses dari komputer Anda sendiri
- 📱 Bisa dibuka di browser HP jika dalam satu WiFi: `http://[IP_KOMPUTER]:5000`

---

**Selamat menggunakan AI Food Quality Detection! 🍎🍌🥒**

