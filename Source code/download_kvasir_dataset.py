"""
Download and organize Kvasir dataset for training
Downloads images from Kvasir dataset and organizes them by disease class
"""

import os
import sys
import urllib.request
import zipfile
import shutil
from pathlib import Path

print("=" * 60)
print("📥 Kvasir Dataset Downloader")
print("=" * 60)

# Disease class mapping
KVASIR_TO_PROJECT = {
    'dyed-lifted-polyps': 'polyps',
    'dyed-resection-margins': 'normal',
    'esophagitis': 'esophagitis',
    'normal-cecum': 'normal',
    'normal-pylorus': 'normal',
    'normal-z-line': 'normal',
    'polyps': 'polyps',
    'ulcerative-colitis': 'ulcerative_colitis'
}

# Additional classes (you'll need to find images for these)
ADDITIONAL_CLASSES = [
    'hemorrhoids',
    'crohns_disease',
    'barretts_esophagus',
    'gastric_ulcers',
    'diverticulosis'
]

print("\n📋 This script will help you set up the dataset structure.")
print("\n⚠️ Note: Kvasir dataset contains 8 classes.")
print("   You'll need to find images for the additional 5 classes.")

# Create dataset structure
print("\n📁 Creating dataset structure...")

for split in ['train', 'test']:
    for disease in ['normal', 'polyps', 'ulcerative_colitis', 'esophagitis',
                    'hemorrhoids', 'crohns_disease', 'barretts_esophagus',
                    'gastric_ulcers', 'diverticulosis']:
        path = f'dataset/{split}/{disease}'
        os.makedirs(path, exist_ok=True)
        print(f"   ✅ Created: {path}")

print("\n✅ Dataset structure created!")

print("\n" + "=" * 60)
print("📥 DATASET DOWNLOAD OPTIONS")
print("=" * 60)

print("\n🔗 Option 1: Download Kvasir Dataset (Recommended)")
print("   URL: https://datasets.simula.no/kvasir/")
print("   Size: ~2.3 GB")
print("   Contains: 8,000 images (8 classes)")
print("\n   Steps:")
print("   1. Visit the URL above")
print("   2. Download 'kvasir-dataset-v2.zip'")
print("   3. Extract to a folder")
print("   4. Run: python organize_kvasir.py <path_to_extracted_folder>")

print("\n🔗 Option 2: Download HyperKvasir Dataset")
print("   URL: https://datasets.simula.no/hyper-kvasir/")
print("   Size: ~58 GB (larger, more images)")
print("   Contains: 110,000+ images")

print("\n🔗 Option 3: Use Your Own Images")
print("   Place images in the dataset folders:")
print("   dataset/train/<disease_name>/image1.jpg")
print("   dataset/train/<disease_name>/image2.jpg")
print("   etc.")

print("\n📊 Minimum images per class:")
print("   • For good results: 100-200 images per class")
print("   • For best results: 500-1000 images per class")

print("\n" + "=" * 60)
print("🔍 FINDING ADDITIONAL DISEASE IMAGES")
print("=" * 60)

print("\nFor the 5 additional diseases, search:")
print("\n1. 🔬 Medical Image Databases:")
print("   • PubMed Central (PMC)")
print("   • Medical Image Database (MedPix)")
print("   • Radiopaedia")

print("\n2. 🎓 Research Datasets:")
print("   • Kaggle medical datasets")
print("   • GitHub medical image repositories")
print("   • University medical databases")

print("\n3. 🌐 Google Images:")
print("   Search: '<disease> endoscopy images'")
print("   Example: 'hemorrhoids endoscopy images'")
print("   ⚠️ Ensure images are licensed for use")

print("\n" + "=" * 60)
print("📝 NEXT STEPS")
print("=" * 60)

print("\n1. Download Kvasir dataset from:")
print("   https://datasets.simula.no/kvasir/")

print("\n2. Extract and organize images:")
print("   python organize_kvasir.py <path_to_kvasir>")

print("\n3. Add images for additional diseases:")
print("   • hemorrhoids")
print("   • crohns_disease")
print("   • barretts_esophagus")
print("   • gastric_ulcers")
print("   • diverticulosis")

print("\n4. Verify dataset:")
print("   python verify_dataset.py")

print("\n5. Train model:")
print("   python train_gi_model.py")

print("\n" + "=" * 60)

# Check if user wants to download automatically
print("\n❓ Would you like to:")
print("   1. Download Kvasir dataset automatically (requires wget)")
print("   2. I'll download manually")
print("   3. I already have images")

try:
    choice = input("\nEnter choice (1/2/3): ").strip()
    
    if choice == '1':
        print("\n📥 Attempting automatic download...")
        print("⚠️ This will download ~2.3 GB")
        
        confirm = input("Continue? (y/n): ").strip().lower()
        if confirm == 'y':
            url = "https://datasets.simula.no/downloads/kvasir-dataset-v2.zip"
            print(f"\n📥 Downloading from {url}...")
            print("⏳ This may take 10-30 minutes depending on your connection...")
            
            try:
                urllib.request.urlretrieve(url, "kvasir-dataset-v2.zip")
                print("\n✅ Download complete!")
                print("📦 Extracting...")
                
                with zipfile.ZipFile("kvasir-dataset-v2.zip", 'r') as zip_ref:
                    zip_ref.extractall("kvasir-dataset-v2")
                
                print("✅ Extraction complete!")
                print("\n🚀 Run: python organize_kvasir.py kvasir-dataset-v2")
                
            except Exception as e:
                print(f"\n❌ Error: {e}")
                print("💡 Please download manually from:")
                print("   https://datasets.simula.no/kvasir/")
    
    elif choice == '2':
        print("\n📝 Manual download instructions:")
        print("1. Visit: https://datasets.simula.no/kvasir/")
        print("2. Download 'kvasir-dataset-v2.zip'")
        print("3. Extract the zip file")
        print("4. Run: python organize_kvasir.py <path_to_extracted_folder>")
    
    else:
        print("\n✅ Great! Make sure your images are organized in:")
        print("   dataset/train/<disease_name>/")
        print("\n🚀 Run: python verify_dataset.py")
        
except KeyboardInterrupt:
    print("\n\n⚠️ Cancelled by user")
    sys.exit(0)
