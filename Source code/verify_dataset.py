"""
Verify dataset is ready for training
Checks image counts, formats, and structure
"""

import os
from pathlib import Path
from PIL import Image

print("=" * 60)
print("🔍 Dataset Verification")
print("=" * 60)

REQUIRED_CLASSES = [
    'normal',
    'polyps',
    'ulcerative_colitis',
    'esophagitis',
    'hemorrhoids',
    'crohns_disease',
    'barretts_esophagus',
    'gastric_ulcers',
    'diverticulosis'
]

MIN_IMAGES_PER_CLASS = 50
RECOMMENDED_IMAGES = 200

def verify_dataset():
    if not os.path.exists('dataset'):
        print("❌ ERROR: 'dataset' folder not found!")
        print("\n💡 Run: python download_kvasir_dataset.py")
        return False
    
    all_good = True
    total_train = 0
    total_test = 0
    
    print("\n📊 Checking dataset structure...\n")
    
    for split in ['train', 'test']:
        print(f"\n{split.upper()}:")
        print("-" * 60)
        
        for disease in REQUIRED_CLASSES:
            path = Path(f'dataset/{split}/{disease}')
            
            if not path.exists():
                print(f"❌ {disease:25} MISSING")
                all_good = False
                continue
            
            # Count images
            images = list(path.glob('*.jpg')) + list(path.glob('*.png')) + list(path.glob('*.jpeg'))
            count = len(images)
            
            if split == 'train':
                total_train += count
            else:
                total_test += count
            
            # Status
            if count == 0:
                status = "❌ EMPTY"
                all_good = False
            elif count < MIN_IMAGES_PER_CLASS:
                status = f"⚠️  TOO FEW ({count} < {MIN_IMAGES_PER_CLASS})"
                all_good = False
            elif count < RECOMMENDED_IMAGES:
                status = f"⚠️  LOW ({count} < {RECOMMENDED_IMAGES} recommended)"
            else:
                status = f"✅ GOOD ({count} images)"
            
            print(f"{disease:25} {status}")
            
            # Verify first image
            if images:
                try:
                    img = Image.open(images[0])
                    img.verify()
                except Exception as e:
                    print(f"   ⚠️  Image error: {e}")
                    all_good = False
    
    print("\n" + "=" * 60)
    print("📊 SUMMARY")
    print("=" * 60)
    print(f"Total training images: {total_train}")
    print(f"Total test images: {total_test}")
    print(f"Total images: {total_train + total_test}")
    
    print("\n" + "=" * 60)
    
    if all_good:
        print("✅ DATASET READY FOR TRAINING!")
        print("\n🚀 Run: python train_gi_model.py")
    else:
        print("❌ DATASET NOT READY")
        print("\n💡 Issues found:")
        print("   • Missing or empty disease folders")
        print("   • Not enough images per class")
        print("\n📝 Solutions:")
        print("   1. Download Kvasir dataset: python download_kvasir_dataset.py")
        print("   2. Add more images to empty folders")
        print("   3. Search for medical images online")
        print("   4. Use HyperKvasir dataset (larger)")
    
    print("=" * 60)
    
    return all_good

if __name__ == '__main__':
    verify_dataset()
