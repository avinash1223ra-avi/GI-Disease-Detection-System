# 🏥 AI-Based GI Disease Detection System

An intelligent endoscopic gastrointestinal disease detection system using deep learning.

## 🚀 Quick Start

### Run the Web Application
```bash
cd "Source code"
start_web.bat
```
Then open: **http://localhost:8080**

### Train the AI Model
```bash
# Install dependencies
pip install -r requirements_training.txt

# Download dataset
python download_kvasir_dataset.py

# Organize dataset
python organize_kvasir.py kvasir-dataset-v2

# Train model
python train_gi_model.py
```

## 📁 Project Structure

```
Source code/          # Main application code
├── web/             # Web interface (HTML/CSS/JS)
├── backend/         # Python Flask backend
├── frontend/        # React frontend
└── ai-model/        # AI model files

Abstract/            # Project abstract PDF
Base paper/          # Research paper
ppt/                 # Presentation
docs/                # All documentation files
```

## 🎯 Features

- **9 Disease Detection**: Normal, Polyps, Ulcerative Colitis, Esophagitis, Hemorrhoids, Crohn's Disease, Barrett's Esophagus, Gastric Ulcers, Diverticulosis
- **Real-time Analysis**: Upload images and get instant predictions
- **Grid Detection**: Analyze multiple regions in a single image
- **Confidence Scores**: See prediction confidence for each disease
- **User Management**: Secure login and patient records

## 📚 Documentation

All documentation is in the `docs/` folder:
- Training guides
- Setup instructions
- Feature documentation
- Troubleshooting guides

## 🔧 Requirements

- Python 3.8+
- TensorFlow 2.x
- Modern web browser
- 4GB+ RAM recommended

## 📄 License

Educational/Research Project

---

**For detailed instructions, see `Source code/README.md`**
