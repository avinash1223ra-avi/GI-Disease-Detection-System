# 📁 Dataset Folder Structure Guide

## 🎯 Exact Folder Structure Needed

```
dataset/
├── train/                          (80% of images for training)
│   ├── normal/                     [Need: 800 images]
│   │   ├── image_001.jpg
│   │   ├── image_002.jpg
│   │   └── ... (800 total)
│   │
│   ├── polyps/                     [Need: 800 images]
│   │   ├── image_001.jpg
│   │   ├── image_002.jpg
│   │   └── ... (800 total)
│   │
│   ├── ulcerative_colitis/         [Need: 800 images]
│   │   ├── image_001.jpg
│   │   ├── image_002.jpg
│   │   └── ... (800 total)
│   │
│   ├── esophagitis/                [Need: 800 images]
│   │   ├── image_001.jpg
│   │   ├── image_002.jpg
│   │   └── ... (800 total)
│   │
│   ├── hemorrhoids/                [Need: 50-200 images]
│   │   ├── hemorrhoid_001.jpg
│   │   ├── hemorrhoid_002.jpg
│   │   └── ... (50-200 total)
│   │
│   ├── crohns_disease/             [Need: 50-200 images]
│   │   ├── crohns_001.jpg
│   │   ├── crohns_002.jpg
│   │   └── ... (50-200 total)
│   │
│   ├── barretts_esophagus/         [Need: 50-200 images]
│   │   ├── barretts_001.jpg
│   │   ├── barretts_002.jpg
│   │   └── ... (50-200 total)
│   │
│   ├── gastric_ulcers/             [Need: 50-200 images]
│   │   ├── ulcer_001.jpg
│   │   ├── ulcer_002.jpg
│   │   └── ... (50-200 total)
│   │
│   └── diverticulosis/             [Need: 50-200 images]
│       ├── divert_001.jpg
│       ├── divert_002.jpg
│       └── ... (50-200 total)
│
└── test/                           (20% of images for testing)
    ├── normal/                     [Auto-split: 200 images]
    ├── polyps/                     [Auto-split: 200 images]
    ├── ulcerative_colitis/         [Auto-split: 200 images]
    ├── esophagitis/                [Auto-split: 200 images]
    ├── hemorrhoids/                [Auto-split: 10-50 images]
    ├── crohns_disease/             [Auto-split: 10-50 images]
    ├── barretts_esophagus/         [Auto-split: 10-50 images]
    ├── gastric_ulcers/             [Auto-split: 10-50 images]
    └── diverticulosis/             [Auto-split: 10-50 images]
```

---

## 📊 What Each Disease Folder Contains

### 1. Normal (Healthy Tissue)
**Folder:** `dataset/train/normal/`

**What to put:**
- Healthy cecum images
- Normal pylorus images
- Normal z-line images
- Any healthy GI tract tissue

**Examples:**
```
normal/
├── normal_cecum_001.jpg
├── normal_pylorus_045.jpg
├── normal_zline_089.jpg
└── healthy_tissue_234.jpg
```

**Source:** ✅ Kvasir (automatic)

---

### 2. Polyps
**Folder:** `dataset/train/polyps/`

**What to put:**
- Colorectal polyps
- Dyed lifted polyps
- Adenomatous polyps
- Hyperplastic polyps

**Examples:**
```
polyps/
├── polyp_001.jpg
├── dyed_polyp_045.jpg
├── adenoma_089.jpg
└── hyperplastic_234.jpg
```

**Source:** ✅ Kvasir (automatic)

---

### 3. Ulcerative Colitis
**Folder:** `dataset/train/ulcerative_colitis/`

**What to put:**
- Inflamed colon tissue
- Ulcerated mucosa
- Active colitis
- Chronic inflammation

**Examples:**
```
ulcerative_colitis/
├── uc_001.jpg
├── colitis_active_045.jpg
├── inflamed_colon_089.jpg
└── ulcerated_234.jpg
```

**Source:** ✅ Kvasir (automatic)

---

### 4. Esophagitis
**Folder:** `dataset/train/esophagitis/`

**What to put:**
- Inflamed esophagus
- Erosive esophagitis
- Reflux esophagitis
- Esophageal inflammation

**Examples:**
```
esophagitis/
├── esoph_001.jpg
├── erosive_045.jpg
├── reflux_089.jpg
└── inflamed_esoph_234.jpg
```

**Source:** ✅ Kvasir (automatic)

---

### 5. Hemorrhoids ⚠️
**Folder:** `dataset/train/hemorrhoids/`

**What to put:**
- Internal hemorrhoids
- External hemorrhoids
- Thrombosed hemorrhoids
- Bleeding hemorrhoids

**Examples:**
```
hemorrhoids/
├── hemorrhoid_internal_001.jpg
├── hemorrhoid_external_045.jpg
├── thrombosed_089.jpg
└── bleeding_hem_234.jpg
```

**Source:** ⚠️ Need to collect
- HyperKvasir dataset
- MedPix database
- Kaggle datasets

**Search terms:**
- "hemorrhoids endoscopy"
- "internal hemorrhoids colonoscopy"
- "hemorrhoid colonoscopy images"

---

### 6. Crohn's Disease ⚠️
**Folder:** `dataset/train/crohns_disease/`

**What to put:**
- Crohn's inflammation
- Skip lesions
- Cobblestone appearance
- Fistulas

**Examples:**
```
crohns_disease/
├── crohns_001.jpg
├── skip_lesion_045.jpg
├── cobblestone_089.jpg
└── fistula_234.jpg
```

**Source:** ⚠️ Need to collect
- HyperKvasir dataset
- Research datasets (Zenodo)
- Medical databases

**Search terms:**
- "crohn's disease colonoscopy"
- "crohn's disease endoscopy"
- "inflammatory bowel disease images"

---

### 7. Barrett's Esophagus ⚠️
**Folder:** `dataset/train/barretts_esophagus/`

**What to put:**
- Barrett's mucosa
- Salmon-colored tissue
- Intestinal metaplasia
- Dysplastic Barrett's

**Examples:**
```
barretts_esophagus/
├── barretts_001.jpg
├── metaplasia_045.jpg
├── dysplastic_089.jpg
└── salmon_tissue_234.jpg
```

**Source:** ⚠️ Need to collect
- HyperKvasir dataset
- Cancer Imaging Archive
- EndoCV Challenge datasets

**Search terms:**
- "barrett's esophagus endoscopy"
- "barrett's metaplasia"
- "barrett's esophagus images"

---

### 8. Gastric Ulcers ⚠️
**Folder:** `dataset/train/gastric_ulcers/`

**What to put:**
- Gastric ulcers
- Peptic ulcers
- Duodenal ulcers
- Bleeding ulcers

**Examples:**
```
gastric_ulcers/
├── gastric_ulcer_001.jpg
├── peptic_ulcer_045.jpg
├── duodenal_089.jpg
└── bleeding_ulcer_234.jpg
```

**Source:** ⚠️ Need to collect
- HyperKvasir dataset
- MedPix database
- Kaggle datasets

**Search terms:**
- "gastric ulcer endoscopy"
- "peptic ulcer images"
- "stomach ulcer colonoscopy"

---

### 9. Diverticulosis ⚠️
**Folder:** `dataset/train/diverticulosis/`

**What to put:**
- Colonic diverticula
- Diverticular disease
- Multiple diverticula
- Diverticular pouches

**Examples:**
```
diverticulosis/
├── diverticula_001.jpg
├── diverticular_045.jpg
├── pouches_089.jpg
└── multiple_divert_234.jpg
```

**Source:** ⚠️ Need to collect
- HyperKvasir dataset
- MedPix database
- Radiopaedia

**Search terms:**
- "diverticulosis colonoscopy"
- "colonic diverticula"
- "diverticular disease images"

---

## 🚀 How to Fill the Folders

### Step 1: Automatic (Kvasir)
```bash
# Downloads and organizes 4 diseases automatically
python download_kvasir_dataset.py
python organize_kvasir.py kvasir-dataset-v2
```

**Result:**
```
✅ dataset/train/normal/              [800 images]
✅ dataset/train/polyps/              [800 images]
✅ dataset/train/ulcerative_colitis/  [800 images]
✅ dataset/train/esophagitis/         [800 images]
❌ dataset/train/hemorrhoids/         [0 images]
❌ dataset/train/crohns_disease/      [0 images]
❌ dataset/train/barretts_esophagus/  [0 images]
❌ dataset/train/gastric_ulcers/      [0 images]
❌ dataset/train/diverticulosis/      [0 images]
```

---

### Step 2: Manual Collection

**Option A: HyperKvasir (Best)**

1. Download HyperKvasir (9 GB)
2. Extract to temporary folder
3. Copy images:

```bash
# Windows Command Prompt
copy "HyperKvasir\hemorrhoids\*.jpg" "dataset\train\hemorrhoids\"
copy "HyperKvasir\crohns\*.jpg" "dataset\train\crohns_disease\"
copy "HyperKvasir\barretts\*.jpg" "dataset\train\barretts_esophagus\"
copy "HyperKvasir\ulcers\*.jpg" "dataset\train\gastric_ulcers\"
copy "HyperKvasir\diverticula\*.jpg" "dataset\train\diverticulosis\"
```

**Option B: Manual Download**

1. Search Google Images / Medical databases
2. Download 50-200 images per disease
3. Save directly to disease folders:
   - Save hemorrhoid images → `dataset/train/hemorrhoids/`
   - Save Crohn's images → `dataset/train/crohns_disease/`
   - etc.

---

## ✅ Verification

### Check Your Folders:

```bash
python verify_dataset.py
```

**Expected Output:**
```
📊 Dataset Verification Report
================================

✅ normal:              800 images
✅ polyps:              800 images
✅ ulcerative_colitis:  800 images
✅ esophagitis:         800 images
✅ hemorrhoids:         200 images
✅ crohns_disease:      200 images
✅ barretts_esophagus:  200 images
✅ gastric_ulcers:      200 images
✅ diverticulosis:      200 images

✅ All classes have sufficient images!
✅ Dataset is ready for training!
```

---

## 📏 Image Requirements

### File Format:
- ✅ JPG, JPEG, PNG
- ❌ GIF, BMP, TIFF (will be converted)

### File Size:
- ✅ Any size (will be resized to 224x224)
- Recommended: 500x500 or larger

### File Naming:
- ✅ Any name (e.g., `image_001.jpg`, `polyp.jpg`, `IMG_1234.jpg`)
- ❌ No special characters in filename

### Image Quality:
- ✅ Clear endoscopy/colonoscopy images
- ✅ Well-lit, in focus
- ❌ Blurry, dark, or low quality

---

## 🎯 Quick Start Commands

### Create folders manually:
```bash
mkdir dataset
mkdir dataset\train
mkdir dataset\train\normal
mkdir dataset\train\polyps
mkdir dataset\train\ulcerative_colitis
mkdir dataset\train\esophagitis
mkdir dataset\train\hemorrhoids
mkdir dataset\train\crohns_disease
mkdir dataset\train\barretts_esophagus
mkdir dataset\train\gastric_ulcers
mkdir dataset\train\diverticulosis
mkdir dataset\test
```

### Or use the script:
```bash
python download_kvasir_dataset.py
python organize_kvasir.py kvasir-dataset-v2
```

---

## 💡 Pro Tips

### For Faster Collection:
1. **Download HyperKvasir** - Gets all 5 missing diseases at once
2. **Use Kaggle** - Many pre-organized datasets available
3. **Batch download** - Use download managers for multiple images

### For Better Organization:
1. **Rename images** - Use consistent naming (disease_001.jpg)
2. **Remove duplicates** - Check for duplicate images
3. **Verify quality** - Remove blurry/bad images

### For Training:
1. **Minimum 50 images** per disease to start
2. **Recommended 200+ images** per disease for good accuracy
3. **Best 500+ images** per disease for excellent accuracy

---

## ❓ FAQ

**Q: Can I have different numbers of images per disease?**  
A: Yes! But balanced is better (equal images per disease).

**Q: What if I only have 30 images for one disease?**  
A: Minimum is 50. Try to find 20 more, or remove that disease.

**Q: Can I add more images later?**  
A: Yes! Just add images and retrain.

**Q: Do images need to be the same size?**  
A: No, they'll be resized automatically to 224x224.

**Q: Can I use images from Google?**  
A: Yes, but medical databases are better quality.

---

## ✅ Checklist

Before training:
- [ ] `dataset/train/` folder exists
- [ ] All 9 disease folders created
- [ ] Normal folder has 800+ images
- [ ] Polyps folder has 800+ images
- [ ] Ulcerative colitis folder has 800+ images
- [ ] Esophagitis folder has 800+ images
- [ ] Hemorrhoids folder has 50+ images
- [ ] Crohn's disease folder has 50+ images
- [ ] Barrett's esophagus folder has 50+ images
- [ ] Gastric ulcers folder has 50+ images
- [ ] Diverticulosis folder has 50+ images
- [ ] Ran `python verify_dataset.py` successfully

---

## 🚀 Next Steps

**After organizing folders:**
```bash
# Verify dataset
python verify_dataset.py

# Train model
python train_gi_model.py
```

**Your dataset structure is ready!**

**Start with:** `python download_kvasir_dataset.py`
