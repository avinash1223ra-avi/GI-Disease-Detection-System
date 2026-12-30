# 🤖 TensorFlow.js Integration Guide - Real AI Model

## Overview
This guide shows how to integrate a real pre-trained AI model for accurate GI disease detection.

---

## 📦 Step 1: Get Pre-trained Model

### Option A: Use Existing Medical AI Models

**Kvasir Dataset Models** (Recommended):
- Dataset: 8,000 GI images across 8 classes
- Pre-trained models available
- Research-validated
- Download: https://datasets.simula.no/kvasir/

**HyperKvasir Models**:
- Dataset: 110,000+ labeled images
- State-of-the-art accuracy
- Multiple disease classes
- Download: https://datasets.simula.no/hyper-kvasir/

### Option B: Convert Your Own Model

If you have a trained model:
```bash
# Convert PyTorch to ONNX
python convert_to_onnx.py

# Convert TensorFlow to TensorFlow.js
tensorflowjs_converter \
    --input_format=tf_saved_model \
    --output_format=tfjs_graph_model \
    ./saved_model \
    ./tfjs_model
```

---

## 🔧 Step 2: Model Files Needed

### Required Files:
```
models/
├── gi_disease_model/
│   ├── model.json          # Model architecture
│   ├── group1-shard1of4.bin  # Weights (part 1)
│   ├── group1-shard2of4.bin  # Weights (