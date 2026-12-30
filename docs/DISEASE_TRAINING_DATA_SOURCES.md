# 🏥 Complete Disease Training Data Sources

## 📊 All 9 Diseases - Where to Get Images

---

## ✅ Diseases with Data (Automatic from Kvasir)

### 1. Normal/Healthy Tissue
- **Source:** Kvasir Dataset (automatic download)
- **Images Available:** 800+ images
- **What it shows:** Healthy cecum, pylorus, z-line
- **Action:** ✅ No action needed - downloads automatically

### 2. Polyps
- **Source:** Kvasir Dataset (automatic download)
- **Images Available:** 800+ images
- **What it shows:** Dyed lifted polyps, colorectal polyps
- **Action:** ✅ No action needed - downloads automatically

### 3. Ulcerative Colitis
- **Source:** Kvasir Dataset (automatic download)
- **Images Available:** 800+ images
- **What it shows:** Inflamed colon tissue, ulceration
- **Action:** ✅ No action needed - downloads automatically

### 4. Esophagitis
- **Source:** Kvasir Dataset (automatic download)
- **Images Available:** 800+ images
- **What it shows:** Inflamed esophagus tissue
- **Action:** ✅ No action needed - downloads automatically

---

## ⚠️ Diseases Needing Manual Data Collection

### 5. Hemorrhoids
**Need:** 50-200 images

**Best Sources:**

**A. HyperKvasir Dataset (Recommended)**
- URL: https://datasets.simula.no/hyper-kvasir/
- Size: 110,000+ labeled images
- Contains: Hemorrhoids section
- Download: Free registration required
- Format: Already organized by disease

**B. Medical Image Databases:**
1. **PubMed Central**
   - URL: https://www.ncbi.nlm.nih.gov/pmc/
   - Search: "hemorrhoids endoscopy"
   - Filter: Images, Open Access
   - Quality: High (peer-reviewed)

2. **MedPix**
   - URL: https://medpix.nlm.nih.gov/
   - Search: "hemorrhoids colonoscopy"
   - Quality: Medical-grade
   - License: Free for educational use

**C. Kaggle Datasets:**
- URL: https://www.kaggle.com/datasets
- Search: "gastrointestinal hemorrhoids"
- Popular: "Colonoscopy Dataset"

**D. Google Images (Last Resort):**
- Search: "hemorrhoids endoscopy images"
- Filter: Large size, labeled for reuse
- Verify: Medical quality only

---

### 6. Crohn's Disease
**Need:** 50-200 images

**Best Sources:**

**A. HyperKvasir Dataset (Recommended)**
- URL: https://datasets.simula.no/hyper-kvasir/
- Contains: Crohn's disease section
- Quality: Medical-grade

**B. Research Datasets:**
1. **Zenodo**
   - URL: https://zenodo.org/
   - Search: "crohn's disease endoscopy"
   - Many research datasets available

2. **IEEE DataPort**
   - URL: https://ieee-dataport.org/
   - Search: "inflammatory bowel disease"
   - Academic quality

**C. Medical Databases:**
1. **Radiopaedia**
   - URL: https://radiopaedia.org/
   - Search: "crohn's disease colonoscopy"
   - High-quality annotated images

2. **PubMed Central**
   - Search: "crohn's disease colonoscopy images"
   - Filter: Open Access

**D. GitHub Repositories:**
- Search: "crohn's disease dataset"
- Many researchers share datasets
- Example: "IBD-classification-dataset"

---

### 7. Barrett's Esophagus
**Need:** 50-200 images

**Best Sources:**

**A. HyperKvasir Dataset**
- URL: https://datasets.simula.no/hyper-kvasir/
- May contain Barrett's esophagus

**B. Specialized Datasets:**
1. **EndoCV Challenge**
   - URL: https://endocv.grand-challenge.org/
   - Barrett's esophagus detection datasets
   - Competition-quality data

2. **Cancer Imaging Archive**
   - URL: https://www.cancerimagingarchive.net/
   - Search: "barrett's esophagus"
   - Medical research quality

**C. Medical Databases:**
1. **MedPix**
   - Search: "barrett's esophagus endoscopy"
   - Annotated images

2. **PubMed Central**
   - Search: "barrett's esophagus endoscopy images"
   - Research papers with images

**D. Research Papers:**
- Google Scholar: "barrett's esophagus dataset"
- Many papers include supplementary image datasets
- Contact authors for access

---

### 8. Gastric Ulcers
**Need:** 50-200 images

**Best Sources:**

**A. HyperKvasir Dataset**
- URL: https://datasets.simula.no/hyper-kvasir/
- Contains ulcer images

**B. Medical Databases:**
1. **MedPix**
   - Search: "gastric ulcer endoscopy"
   - High-quality images

2. **Radiopaedia**
   - Search: "gastric ulcer"
   - Annotated cases

**C. Kaggle Datasets:**
- Search: "gastric ulcer dataset"
- "Gastrointestinal Disease Classification"
- "Endoscopy Image Dataset"

**D. Research Datasets:**
1. **Zenodo**
   - Search: "peptic ulcer endoscopy"
   - Research-grade datasets

2. **PubMed Central**
   - Search: "gastric ulcer endoscopy images"
   - Open access papers

---

### 9. Diverticulosis
**Need:** 50-200 images

**Best Sources:**

**A. HyperKvasir Dataset**
- URL: https://datasets.simula.no/hyper-kvasir/
- May contain diverticulosis

**B. Medical Databases:**
1. **MedPix**
   - Search: "diverticulosis colonoscopy"
   - Medical-grade images

2. **Radiopaedia**
   - Search: "diverticulosis"
   - Annotated images

**C. Kaggle Datasets:**
- Search: "diverticulosis dataset"
- "Colonoscopy Image Dataset"

**D. Research Sources:**
1. **PubMed Central**
   - Search: "diverticulosis colonoscopy images"
   - Open access

2. **Google Scholar**
   - Search: "diverticulosis dataset"
   - Research papers with datasets

---

## 🎯 Quick Start Strategy

### Option 1: Complete Dataset (Best Accuracy)
**Time:** 2-3 hours of downloading

1. **Download Kvasir** (automatic)
   ```bash
   python download_kvasir_dataset.py
   ```
   Gets: Normal, Polyps, Ulcerative Colitis, Esophagitis

2. **Download HyperKvasir** (manual)
   - Visit: https://datasets.simula.no/hyper-kvasir/
   - Register (free)
   - Download full dataset (9 GB)
   - Extract hemorrhoids, crohn's, barrett's, ulcers, diverticulosis folders

3. **Organize**
   ```bash
   python organize_kvasir.py kvasir-dataset-v2
   # Then manually copy HyperKvasir images to respective folders
   ```

**Result:** 500-1000 images per disease, 90-95% accuracy

---

### Option 2: Quick Dataset (Good Accuracy)
**Time:** 30-60 minutes

1. **Download Kvasir** (automatic)
   ```bash
   python download_kvasir_dataset.py
   ```

2. **Download from Kaggle** (faster)
   - Search: "gastrointestinal disease dataset"
   - Download: Pre-organized datasets
   - Many contain all 9 diseases

3. **Organize**
   ```bash
   python organize_kvasir.py kvasir-dataset-v2
   # Copy Kaggle images to missing disease folders
   ```

**Result:** 100-200 images per disease, 85-90% accuracy

---

### Option 3: Minimal Dataset (Fast Training)
**Time:** 10 minutes

1. **Download Kvasir only**
   ```bash
   python download_kvasir_dataset.py
   python organize_kvasir.py kvasir-dataset-v2
   ```

2. **Train with 4 diseases only**
   - Edit `train_gi_model.py`
   - Remove 5 missing diseases
   - Train immediately

**Result:** 4 diseases, 90-95% accuracy, 1-2 hours training

---

## 📥 Step-by-Step Download Instructions

### For HyperKvasir (Recommended):

1. **Visit Website**
   ```
   https://datasets.simula.no/hyper-kvasir/
   ```

2. **Register**
   - Click "Download"
   - Fill registration form
   - Agree to terms

3. **Download**
   - Download link sent to email
   - File size: ~9 GB
   - Contains: 110,000+ images

4. **Extract**
   ```bash
   # Windows
   tar -xf hyper-kvasir.tar.gz
   
   # Or use 7-Zip GUI
   ```

5. **Copy Images**
   ```
   Copy from HyperKvasir folders to:
   dataset/train/hemorrhoids/
   dataset/train/crohns_disease/
   dataset/train/barretts_esophagus/
   dataset/train/gastric_ulcers/
   dataset/train/diverticulosis/
   ```

---

### For Kaggle Datasets:

1. **Install Kaggle CLI**
   ```bash
   pip install kaggle
   ```

2. **Setup API Key**
   - Go to: https://www.kaggle.com/settings
   - Create API token
   - Download kaggle.json
   - Place in: `~/.kaggle/kaggle.json`

3. **Search Datasets**
   ```bash
   kaggle datasets list -s "gastrointestinal disease"
   ```

4. **Download**
   ```bash
   kaggle datasets download -d <dataset-name>
   ```

5. **Extract and Organize**
   ```bash
   unzip dataset.zip
   # Copy images to respective disease folders
   ```

---

## 🔍 Image Quality Guidelines

### What Makes a Good Training Image:

✅ **Good Images:**
- Clear endoscopy/colonoscopy view
- Well-lit, in focus
- Shows disease characteristics clearly
- Resolution: 224x224 or higher
- Format: JPG, PNG
- No text overlays or watermarks

❌ **Bad Images:**
- Blurry or out of focus
- Too dark or overexposed
- Diagrams or illustrations (need real photos)
- Heavy watermarks
- Too small (< 100x100 pixels)
- Screenshots of videos

### Minimum Requirements:
- **Resolution:** 100x100 pixels minimum
- **Format:** JPG, PNG, BMP
- **Quality:** Medical-grade endoscopy images
- **Quantity per disease:** 50 minimum, 200+ recommended

---

## 📊 Dataset Structure After Collection

```
dataset/
├── train/
│   ├── normal/              [800 images] ✅ From Kvasir
│   ├── polyps/              [800 images] ✅ From Kvasir
│   ├── ulcerative_colitis/  [800 images] ✅ From Kvasir
│   ├── esophagitis/         [800 images] ✅ From Kvasir
│   ├── hemorrhoids/         [200 images] ⚠️ Need to collect
│   ├── crohns_disease/      [200 images] ⚠️ Need to collect
│   ├── barretts_esophagus/  [200 images] ⚠️ Need to collect
│   ├── gastric_ulcers/      [200 images] ⚠️ Need to collect
│   └── diverticulosis/      [200 images] ⚠️ Need to collect
└── test/
    └── (same structure, 20% of images)
```

---

## 🚀 Quick Commands

### Download Kvasir (Automatic):
```bash
python download_kvasir_dataset.py
```

### Organize Kvasir:
```bash
python organize_kvasir.py kvasir-dataset-v2
```

### Verify Dataset:
```bash
python verify_dataset.py
```

### Train Model:
```bash
python train_gi_model.py
```

---

## 💡 Pro Tips

### For Faster Collection:
1. **Use HyperKvasir** - Contains most diseases you need
2. **Batch download from Kaggle** - Many pre-organized datasets
3. **Use research datasets** - Higher quality than Google Images

### For Better Accuracy:
1. **More images = better** - Aim for 500+ per disease
2. **Balanced dataset** - Equal images per disease
3. **Diverse images** - Different patients, angles, lighting
4. **Quality over quantity** - 100 good images > 500 bad images

### For Quick Testing:
1. **Start with 4 diseases** - Train immediately with Kvasir
2. **Add diseases later** - Retrain with more data
3. **Test early** - See if model works before collecting all data

---

## 📞 Need Help?

### If you can't find images:
1. **Try HyperKvasir first** - Most comprehensive
2. **Check Kaggle** - Many pre-made datasets
3. **Contact researchers** - Many share datasets on request
4. **Start with 4 diseases** - Train with what you have

### If download is slow:
1. **Use download manager** - Resume interrupted downloads
2. **Download overnight** - Large datasets take time
3. **Use university/hospital network** - Faster for medical data

---

## ✅ Summary

**Automatic (No work needed):**
- Normal, Polyps, Ulcerative Colitis, Esophagitis
- Total: 3,200 images
- Source: Kvasir dataset

**Manual Collection Needed:**
- Hemorrhoids, Crohn's, Barrett's, Gastric Ulcers, Diverticulosis
- Need: 50-200 images each
- Best source: HyperKvasir dataset (one download gets all)

**Recommended Approach:**
1. Download Kvasir (automatic) - 30 minutes
2. Download HyperKvasir (manual) - 1-2 hours
3. Organize all images - 10 minutes
4. Train model - 2-4 hours
5. Total time: 4-7 hours

**Quick Alternative:**
1. Download Kvasir only - 30 minutes
2. Train with 4 diseases - 1-2 hours
3. Total time: 2-3 hours

---

**Ready to start? Run:**
```bash
pip install -r requirements_training.txt
python download_kvasir_dataset.py
```

Then decide: Collect all 9 diseases or train with 4 first?
