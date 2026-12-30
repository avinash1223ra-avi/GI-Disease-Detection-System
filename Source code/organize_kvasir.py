"""
Organize Kvasir dataset into training structure
Maps Kvasir classes to project disease classes
"""

import os
import sys
import shutil
from pathlib import Path
import random

# Kvasir to project class mapping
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

def organize_kvasir(kvasir_path, train_split=0.8):
    """
    Organize Kvasir dataset into train/test splits
    """
    print("=" * 60)
    print("📁 Organizing Kvasir Dataset")
    print("=" * 60)
    
    kvasir_path = Path(kvasir_path)
    
    if not kvasir_path.exists():
        print(f"❌ Error: Path not found: {kvasir_path}")
        sys.exit(1)
    
    print(f"\n📂 Source: {kvasir_path}")
    print(f"📊 Train/Test split: {train_split:.0%}/{(1-train_split):.0%}")
    
    # Create dataset structure
    for split in ['train', 'test']:
        for disease in ['normal', 'polyps', 'ulcerative_colitis', 'esophagitis']:
            path = f'dataset/{split}/{disease}'
            os.makedirs(path, exist_ok=True)
    
    # Process each Kvasir class
    total_images = 0
    class_counts = {}
    
    for kvasir_class, project_class in KVASIR_TO_PROJECT.items():
        kvasir_class_path = kvasir_path / kvasir_class
        
        if not kvasir_class_path.exists():
            print(f"⚠️ Warning: {kvasir_class} folder not found, skipping...")
            continue
        
        # Get all images
        images = list(kvasir_class_path.glob('*.jpg')) + list(kvasir_class_path.glob('*.png'))
        
        if not images:
            print(f"⚠️ Warning: No images found in {kvasir_class}")
            continue
        
        # Shuffle images
        random.shuffle(images)
        
        # Split into train/test
        split_idx = int(len(images) * train_split)
        train_images = images[:split_idx]
        test_images = images[split_idx:]
        
        # Copy to train folder
        for img in train_images:
            dest = f'dataset/train/{project_class}/{img.name}'
            shutil.copy2(img, dest)
        
        # Copy to test folder
        for img in test_images:
            dest = f'dataset/test/{project_class}/{img.name}'
            shutil.copy2(img, dest)
        
        total_images += len(images)
        if project_class not in class_counts:
            class_counts[project_class] = {'train': 0, 'test': 0}
        class_counts[project_class]['train'] += len(train_images)
        class_counts[project_class]['test'] += len(test_images)
        
        print(f"✅ {kvasir_class:25} → {project_class:20} ({len(train_images)} train, {len(test_images)} test)")
    
    # Print summary
    print("\n" + "=" * 60)
    print("📊 DATASET SUMMARY")
    print("=" * 60)
    
    for disease, counts in sorted(class_counts.items()):
        total = counts['train'] + counts['test']
        print(f"{disease:25} {total:4} images ({counts['train']:4} train, {counts['test']:4} test)")
    
    print(f"\n{'TOTAL':25} {total_images:4} images")
    
    print("\n" + "=" * 60)
    print("⚠️ MISSING CLASSES")
    print("=" * 60)
    
    missing_classes = [
        'hemorrhoids',
        'crohns_disease',
        'barretts_esophagus',
        'gastric_ulcers',
        'diverticulosis'
    ]
    
    print("\nYou still need images for:")
    for disease in missing_classes:
        print(f"   • {disease}")
    
    print("\n💡 Options:")
    print("   1. Search Google Images: '<disease> endoscopy'")
    print("   2. Download from medical databases")
    print("   3. Use HyperKvasir dataset (has more classes)")
    print("   4. Train with available classes only (remove missing from code)")
    
    print("\n" + "=" * 60)
    print("✅ ORGANIZATION COMPLETE!")
    print("=" * 60)
    
    print("\n🚀 Next steps:")
    print("   1. Add images for missing classes")
    print("   2. Run: python verify_dataset.py")
    print("   3. Run: python train_gi_model.py")

if __name__ == '__main__':
    if len(sys.argv) < 2:
        print("Usage: python organize_kvasir.py <path_to_kvasir_folder>")
        print("\nExample:")
        print("   python organize_kvasir.py kvasir-dataset-v2")
        print("   python organize_kvasir.py C:/Downloads/kvasir-dataset-v2")
        sys.exit(1)
    
    kvasir_path = sys.argv[1]
    organize_kvasir(kvasir_path)
