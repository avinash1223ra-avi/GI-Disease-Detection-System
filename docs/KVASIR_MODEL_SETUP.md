# 🚀 Kvasir Pre-trained Model Setup - Complete Guide

## Overview
This guide will help you download and integrate a real pre-trained Kvasir model for accurate GI disease detection.

---

## 📦 Step 1: Download Kvasir Pre-trained Model

### Option A: Download from Official Sources

**Kvasir Dataset & Models**:
1. Visit: https://datasets.simula.no/kvasir/
2. Or GitHub: https://github.com/simula/kvasir-dataset
3. Look for pre-trained models section

**Alternative Sources**:
- **TensorFlow Hub**: https://tfhub.dev/ (search "medical" or "endoscopy")
- **Hugging Face**: https://huggingface.co/models (search "kvasir" or "gastrointestinal")
- **Papers with Code**: https://paperswithcode.com/dataset/kvasir

### Option B: Use Research Paper Models

Many research papers provide pre-trained models:
1. Search Google Scholar: "Kvasir dataset pre-trained model"
2. Look for papers with GitHub links
3. Download model weights from repository

---

## 🔧 Step 2: Convert Model to TensorFlow.js

### If Model is in PyTorch (.pth, .pt):

```bash
# Install ONNX tools
pip install torch onnx onnx-tf tensorflowjs

# Convert PyTorch → ONNX → TensorFlow → TensorFlow.js
python convert_pytorch_to_tfjs.py
```

**convert_pytorch_to_tfjs.py**:
```python
import torch
import onnx
from onnx_tf.backend import prepare
import tensorflowjs as tfjs

# Load PyTorch model
model = torch.load('kvasir_model.pth')
model.eval()

# Create dummy input
dummy_input = torch.randn(1, 3, 224, 224)

# Export to ONNX
torch.onnx.export(model, dummy_input, "model.onnx")

# Convert ONNX to TensorFlow
onnx_model = onnx.load("model.onnx")
tf_model = prepare(onnx_model)
tf_model.export_graph("tf_model")

# Convert TensorFlow to TensorFlow.js
tfjs.converters.convert_tf_saved_model(
    "tf_model",
    "Source code/web/models/kvasir_model"
)
```

### If Model is in TensorFlow/Keras (.h5, SavedModel):

```bash
# Install converter
pip install tensorflowjs

# Convert Keras H5
tensorflowjs_converter \
    --input_format=keras \
    kvasir_model.h5 \
    Source\ code/web/models/kvasir_model

# Or convert SavedModel
tensorflowjs_converter \
    --input_format=tf_saved_model \
    ./saved_model_dir \
    Source\ code/web/models/kvasir_model
```

---

## 📁 Step 3: Place Model Files

Create this structure:
```
Source code/web/
└── models/
    └── kvasir_model/
        ├── model.json
        ├── group1-shard1of1.bin
        └── (other weight files)
```

---

## ⚙️ Step 4: Update Model Configuration

Update `ai-model-loader.js` with Kvasir classes:

```javascript
// Kvasir dataset classes (8 classes)
this.diseaseClasses = [
    'dyed-lifted-polyps',
    'dyed-resection-margins',
    'esophagitis',
    'normal-cecum',
    'normal-pylorus',
    'normal-z-line',
    'polyps',
    'ulcerative-colitis'
];

// Or simplified for your project
this.diseaseClasses = [
    'normal',
    'polyps',
    'ulcerative_colitis',
    'esophagitis',
    'hemorrhoids',
    'crohns_disease',
    'barretts_esophagus',
    'gastric_ulcers',
    'diverticulosis'
];
```

---

## 🎯 Step 5: Quick Alternative - Use MobileNet Transfer Learning

If you can't get Kvasir model, use MobileNet as base:

Update `ai-model-loader.js`:

```javascript
async loadModel() {
    try {
        console.log('Loading MobileNet base model...');
        
        // Load MobileNet from TensorFlow Hub
        this.model = await tf.loadLayersModel(
            'https://storage.googleapis.com/tfjs-models/tfjs/mobilenet_v1_0.25_224/model.json'
        );
        
        console.log('Model loaded successfully!');
        this.modelLoaded = true;
        
        // Note: This is a general image classifier
        // For medical accuracy, you need Kvasir-trained model
        
        return true;
    } catch (error) {
        console.error('Error loading model:', error);
        this.modelLoaded = false;
        return false;
    }
}
```

---

## 🔬 Step 6: Train Your Own Model (Best Accuracy)

### Quick Training Script:

**train_kvasir_model.py**:
```python
import tensorflow as tf
from tensorflow.keras.applications import MobileNetV2
from tensorflow.keras.layers import Dense, GlobalAveragePooling2D, Dropout
from tensorflow.keras.models import Model
from tensorflow.keras.preprocessing.image import ImageDataGenerator
import tensorflowjs as tfjs

# Configuration
IMG_SIZE = 224
BATCH_SIZE = 32
EPOCHS = 20
NUM_CLASSES = 9  # Your disease classes

# Data generators
train_datagen = ImageDataGenerator(
    rescale=1./255,
    rotation_range=20,
    width_shift_range=0.2,
    height_shift_range=0.2,
    horizontal_flip=True,
    validation_split=0.2
)

train_generator = train_datagen.flow_from_directory(
    'dataset/train',
    target_size=(IMG_SIZE, IMG_SIZE),
    batch_size=BATCH_SIZE,
    class_mode='categorical',
    subset='training'
)

validation_generator = train_datagen.flow_from_directory(
    'dataset/train',
    target_size=(IMG_SIZE, IMG_SIZE),
    batch_size=BATCH_SIZE,
    class_mode='categorical',
    subset='validation'
)

# Build model
base_model = MobileNetV2(
    weights='imagenet',
    include_top=False,
    input_shape=(IMG_SIZE, IMG_SIZE, 3)
)

# Freeze base model
base_model.trainable = False

# Add custom layers
x = base_model.output
x = GlobalAveragePooling2D()(x)
x = Dense(256, activation='relu')(x)
x = Dropout(0.5)(x)
x = Dense(128, activation='relu')(x)
x = Dropout(0.3)(x)
predictions = Dense(NUM_CLASSES, activation='softmax')(x)

model = Model(inputs=base_model.input, outputs=predictions)

# Compile
model.compile(
    optimizer=tf.keras.optimizers.Adam(learning_rate=0.001),
    loss='categorical_crossentropy',
    metrics=['accuracy']
)

# Train
print("Training model...")
history = model.fit(
    train_generator,
    epochs=EPOCHS,
    validation_data=validation_generator,
    verbose=1
)

# Save model
model.save('gi_disease_model')

# Convert to TensorFlow.js
print("Converting to TensorFlow.js...")
tfjs.converters.convert_tf_saved_model(
    'gi_disease_model',
    'Source code/web/models/gi_disease_model'
)

print("✅ Model trained and converted successfully!")
print(f"Final accuracy: {history.history['accuracy'][-1]:.2%}")
print(f"Final val_accuracy: {history.history['val_accuracy'][-1]:.2%}")
```

### Run Training:

```bash
# Install requirements
pip install tensorflow tensorflowjs pillow

# Organize your dataset
# dataset/train/normal/*.jpg
# dataset/train/polyps/*.jpg
# etc.

# Train model
python train_kvasir_model.py

# Model will be saved to: Source code/web/models/gi_disease_model/
```

---

## 🧪 Step 7: Test the Model

### Test Script:

**test_model.py**:
```python
import tensorflow as tf
import numpy as np
from PIL import Image

# Load model
model = tf.keras.models.load_model('gi_disease_model')

# Disease classes
classes = [
    'normal', 'polyps', 'ulcerative_colitis', 'esophagitis',
    'hemorrhoids', 'crohns_disease', 'barretts_esophagus',
    'gastric_ulcers', 'diverticulosis'
]

# Load and preprocess image
img = Image.open('test_image.jpg')
img = img.resize((224, 224))
img_array = np.array(img) / 255.0
img_array = np.expand_dims(img_array, axis=0)

# Predict
predictions = model.predict(img_array)
predicted_class = classes[np.argmax(predictions)]
confidence = np.max(predictions)

print(f"Predicted: {predicted_class}")
print(f"Confidence: {confidence:.2%}")
print("\nAll predictions:")
for i, (cls, conf) in enumerate(zip(classes, predictions[0])):
    print(f"{cls}: {conf:.2%}")
```

---

## 📊 Expected Results

### With Real Trained Model:
- ✅ **Esophagitis**: Correctly detected
- ✅ **Polyps**: Accurately identified
- ✅ **Ulcerative Colitis**: Proper classification
- ✅ **Accuracy**: 85-95%
- ✅ **Confidence**: Realistic scores

### Performance:
- **Training Time**: 2-4 hours (with GPU)
- **Inference Time**: < 2 seconds per image
- **Model Size**: 10-50 MB
- **Accuracy**: 85-95% (with good dataset)

---

## 🚀 Quick Start (No Training)

### Use Pre-trained MobileNet (Temporary):

1. **Update `ai-model-loader.js`** line 11:
```javascript
this.modelPath = 'https://storage.googleapis.com/tfjs-models/tfjs/mobilenet_v1_0.25_224/model.json';
```

2. **Update disease mapping** (approximate):
```javascript
processPredictions(predictionArray) {
    // MobileNet has 1000 classes
    // Map to medical conditions (approximate)
    const topIndices = this.getTopK(predictionArray, 5);
    
    // Simple heuristic mapping
    return this.mapToMedicalConditions(topIndices);
}
```

3. **Refresh page** - Model loads automatically!

**Note**: This won't be medically accurate but shows AI integration works.

---

## ✅ Verification Checklist

- [ ] Model files downloaded
- [ ] Converted to TensorFlow.js format
- [ ] Placed in `Source code/web/models/` folder
- [ ] Disease classes updated in code
- [ ] Model loads without errors
- [ ] Predictions return results
- [ ] Confidence scores are reasonable
- [ ] Tested with sample images

---

## 🔍 Troubleshooting

### "Model not found":
- Check file path: `models/gi_disease_model/model.json`
- Verify files exist
- Check browser console

### "CORS error":
- Run local server: `python -m http.server 8000`
- Don't use `file://` protocol

### "Prediction fails":
- Check input size (224x224)
- Verify preprocessing
- Check disease class count

### "Low accuracy":
- Need more training data
- Increase epochs
- Use data augmentation
- Fine-tune base model

---

## 📚 Resources

### Datasets:
- **Kvasir**: https://datasets.simula.no/kvasir/
- **HyperKvasir**: https://datasets.simula.no/hyper-kvasir/
- **Kvasir-SEG**: https://datasets.simula.no/kvasir-seg/

### Pre-trained Models:
- **TensorFlow Hub**: https://tfhub.dev/
- **Hugging Face**: https://huggingface.co/models
- **Model Zoo**: https://modelzoo.co/

### Tools:
- **TensorFlow.js**: https://www.tensorflow.org/js
- **Converter**: https://github.com/tensorflow/tfjs/tree/master/tfjs-converter
- **Google Colab**: https://colab.research.google.com/ (Free GPU)

---

## 🎯 Recommended Approach

### For Immediate Results:
1. Download Kvasir pre-trained model
2. Convert to TensorFlow.js
3. Place in models folder
4. Test with your images

### For Best Accuracy:
1. Collect/download medical images
2. Organize by disease class
3. Train model using script above
4. Validate with test set
5. Deploy to your system

### For Quick Demo:
1. Use MobileNet temporarily
2. Show AI integration works
3. Explain real model needed
4. Train proper model later

---

## ✅ Summary

**To get accurate detection**:
1. ✅ Get pre-trained Kvasir model OR train your own
2. ✅ Convert to TensorFlow.js format
3. ✅ Place in `models/gi_disease_model/` folder
4. ✅ Refresh page - automatic detection!

**Your system is ready** - just needs the model files!

**Training your own model takes 2-4 hours but gives best results for your specific diseases.**

Would you like help with:
- Finding specific Kvasir model downloads?
- Setting up training environment?
- Converting existing models?
