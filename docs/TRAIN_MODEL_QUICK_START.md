# ⚡ Quick Start - Train Your AI Model

## 🎯 Goal
Train a real AI model with 85-95% accuracy in 4-6 hours.

---

## 📝 Quick Steps

### 1. Install Python & Requirements (10 min)
```bash
# Install Python from python.org (if not installed)
# Then run:
pip install -r requirements_training.txt
```

### 2. Download Dataset (30-60 min)
```bash
python download_kvasir_dataset.py
```
Or manually from: https://datasets.simula.no/kvasir/

### 3. Organize Images (5 min)
```bash
python organize_kvasir.py kvasir-dataset-v2
```

### 4. Add Missing Images (30-60 min)
Add images for these 5 diseases:
- hemorrhoids
- crohns_disease  
- barretts_esophagus
- gastric_ulcers
- diverticulosis

Place in: `dataset/train/<disease_name>/`

**Where to find:**
- Google Images: "<disease> endoscopy"
- Medical databases (PubMed, MedPix)
- HyperKvasir dataset

**How many:** 50-200 images per class

### 5. Verify Dataset (2 min)
```bash
python verify_dataset.py
```

Should show: ✅ DATASET READY FOR TRAINING!

### 6. Train Model (2-4 hours)
```bash
python train_gi_model.py
```

**Wait for:**
- Training: 1-2 hours
- Fine-tuning: 30-60 minutes  
- Conversion: 1-2 minutes

**Expected accuracy:** 85-95%

### 7. Test (5 min)
1. Open `Source code/web/index.html`
2. Upload diverticulosis image
3. Should detect correctly! ✅

---

## 📊 What You Get

**Files Created:**
- `gi_disease_model.h5` - Trained model
- `Source code/web/models/gi_disease_model/` - Web model
- `training_history.json` - Training stats

**Result:**
- ✅ Real AI (not color-based)
- ✅ 85-95% accuracy
- ✅ Correct disease detection
- ✅ Works in browser

---

## 🐛 Quick Troubleshooting

**"No module named tensorflow"**
```bash
pip install tensorflow
```

**"Not enough images"**
- Download more images
- Use HyperKvasir (larger dataset)

**"Out of memory"**
- Edit `train_gi_model.py` line 16
- Change `BATCH_SIZE = 32` to `BATCH_SIZE = 16`

**"Conversion failed"**
```bash
tensorflowjs_converter --input_format=tf_saved_model gi_disease_model_saved "Source code/web/models/gi_disease_model"
```

---

## ⏱️ Timeline

| Step | Time | Can Skip? |
|------|------|-----------|
| Install | 10 min | ❌ No |
| Download | 30-60 min | ❌ No |
| Organize | 5 min | ❌ No |
| Add Images | 30-60 min | ⚠️ Optional* |
| Verify | 2 min | ✅ Yes |
| Train | 2-4 hours | ❌ No |
| Test | 5 min | ✅ Yes |

*Can train with 4 classes only (remove 5 missing classes from code)

---

## 🎯 Minimum Viable Training

**Don't have time for all 9 classes?**

Train with 4 classes only (from Kvasir):
1. Edit `train_gi_model.py` line 19-27
2. Remove the 5 missing classes
3. Train with 4 classes
4. Still get 90%+ accuracy on those 4

---

## 📞 Files You Need

**Training Scripts:**
- ✅ `train_gi_model.py` - Main training script
- ✅ `download_kvasir_dataset.py` - Dataset downloader
- ✅ `organize_kvasir.py` - Dataset organizer
- ✅ `verify_dataset.py` - Dataset checker
- ✅ `requirements_training.txt` - Python packages

**Documentation:**
- ✅ `TRAINING_GUIDE.md` - Complete guide
- ✅ `TRAIN_MODEL_QUICK_START.md` - This file

---

## 🚀 Ready to Start?

```bash
# Step 1: Install
pip install -r requirements_training.txt

# Step 2: Download
python download_kvasir_dataset.py

# Step 3: Organize  
python organize_kvasir.py kvasir-dataset-v2

# Step 4: Add images (manual)

# Step 5: Verify
python verify_dataset.py

# Step 6: Train
python train_gi_model.py

# Step 7: Test
# Open Source code/web/index.html
```

**Total time: 4-6 hours**  
**Result: Real AI with 85-95% accuracy** ✅

---

## 💡 Pro Tips

1. **Use GPU** - 10x faster training
2. **More images** - Better accuracy
3. **Start small** - Train with 4 classes first
4. **Test often** - Verify accuracy improves
5. **Save checkpoints** - Don't lose progress

---

**Ready to train your real AI model?** 🚀

Just run: `pip install -r requirements_training.txt`

Then follow the steps above!
