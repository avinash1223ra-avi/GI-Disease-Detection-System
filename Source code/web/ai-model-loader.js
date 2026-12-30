// ============================================
// REAL AI MODEL INTEGRATION - TensorFlow.js
// ============================================

class GIDiseaseAIModel {
    constructor() {
        this.model = null;
        this.modelLoaded = false;
        this.modelPath = 'models/gi_disease_model/model.json';
        
        // Disease classes (update based on your model)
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
        
        this.inputSize = 224; // Standard for most medical models
    }
    
    // Load the pre-trained model
    async loadModel() {
        try {
            console.log('Loading AI model...');
            
            // Load TensorFlow.js model
            this.model = await tf.loadLayersModel(this.modelPath);
            
            console.log('Model loaded successfully!');
            console.log('Model summary:', this.model.summary());
            
            this.modelLoaded = true;
            
            // Warm up the model with a dummy prediction
            await this.warmUp();
            
            return true;
        } catch (error) {
            console.error('Error loading model:', error);
            console.warn('Falling back to demo mode');
            this.modelLoaded = false;
            return false;
        }
    }
    
    // Warm up model for faster first prediction
    async warmUp() {
        if (!this.modelLoaded) return;
        
        try {
            const dummyInput = tf.zeros([1, this.inputSize, this.inputSize, 3]);
            const prediction = await this.model.predict(dummyInput);
            prediction.dispose();
            dummyInput.dispose();
            console.log('Model warmed up');
        } catch (error) {
            console.error('Warm up failed:', error);
        }
    }
    
    // Preprocess image for model input
    preprocessImage(imageElement) {
        return tf.tidy(() => {
            // Convert image to tensor
            let tensor = tf.browser.fromPixels(imageElement);
            
            // Resize to model input size
            tensor = tf.image.resizeBilinear(tensor, [this.inputSize, this.inputSize]);
            
            // Normalize pixel values to [0, 1] or [-1, 1] depending on model
            tensor = tensor.div(255.0);
            
            // Add batch dimension
            tensor = tensor.expandDims(0);
            
            return tensor;
        });
    }
    
    // Make prediction on image
    async predict(imageElement) {
        if (!this.modelLoaded) {
            console.warn('Model not loaded, using demo mode');
            return this.demoModePrediction();
        }
        
        try {
            // Preprocess image
            const inputTensor = this.preprocessImage(imageElement);
            
            // Run inference
            const predictions = await this.model.predict(inputTensor);
            
            // Get prediction values
            const predictionArray = await predictions.data();
            
            // Clean up tensors
            inputTensor.dispose();
            predictions.dispose();
            
            // Find top prediction
            const results = this.processPredictions(predictionArray);
            
            return results;
            
        } catch (error) {
            console.error('Prediction error:', error);
            return this.demoModePrediction();
        }
    }
    
    // Process model predictions
    processPredictions(predictionArray) {
        const results = [];
        
        // Create array of {disease, confidence} objects
        for (let i = 0; i < predictionArray.length; i++) {
            results.push({
                disease: this.diseaseClasses[i],
                confidence: predictionArray[i],
                severity: this.calculateSeverity(this.diseaseClasses[i], predictionArray[i])
            });
        }
        
        // Sort by confidence
        results.sort((a, b) => b.confidence - a.confidence);
        
        return {
            topPrediction: results[0],
            allPredictions: results,
            modelUsed: 'TensorFlow.js',
            timestamp: new Date().toISOString()
        };
    }
    
    // Calculate severity based on disease and confidence
    calculateSeverity(disease, confidence) {
        const severityMap = {
            'normal': 0,
            'polyps': 4,
            'ulcerative_colitis': 7,
            'esophagitis': 5,
            'hemorrhoids': 3,
            'crohns_disease': 8,
            'barretts_esophagus': 6,
            'gastric_ulcers': 6,
            'diverticulosis': 3
        };
        
        const baseSeverity = severityMap[disease] || 5;
        return baseSeverity * confidence;
    }
    
    // Demo mode fallback (when model not available)
    demoModePrediction() {
        const diseases = [
            { disease: 'polyps', confidence: 0.75, severity: 4.2 },
            { disease: 'ulcerative_colitis', confidence: 0.70, severity: 6.1 },
            { disease: 'esophagitis', confidence: 0.72, severity: 5.0 },
            { disease: 'normal', confidence: 0.85, severity: 0.0 }
        ];
        
        const selected = diseases[Math.floor(Math.random() * diseases.length)];
        
        return {
            topPrediction: selected,
            allPredictions: diseases,
            modelUsed: 'Demo Mode',
            timestamp: new Date().toISOString(),
            warning: 'Using demo mode - real model not loaded'
        };
    }
    
    // Analyze grid-based detection
    async analyzeGrid(imageElement, gridNumber) {
        // Extract grid region
        const gridCanvas = this.extractGridRegion(imageElement, gridNumber);
        
        // Predict on grid
        const result = await this.predict(gridCanvas);
        
        return {
            gridNumber: gridNumber,
            ...result
        };
    }
    
    // Extract specific grid region from image
    extractGridRegion(imageElement, gridNumber) {
        const canvas = document.createElement('canvas');
        const ctx = canvas.getContext('2d');
        
        // Calculate grid position (3x3 grid)
        const row = Math.floor((gridNumber - 1) / 3);
        const col = (gridNumber - 1) % 3;
        
        const gridWidth = imageElement.width / 3;
        const gridHeight = imageElement.height / 3;
        
        canvas.width = gridWidth;
        canvas.height = gridHeight;
        
        // Draw grid region
        ctx.drawImage(
            imageElement,
            col * gridWidth, row * gridHeight, gridWidth, gridHeight,
            0, 0, gridWidth, gridHeight
        );
        
        return canvas;
    }
    
    // Analyze all 9 grids
    async analyzeAllGrids(imageElement) {
        const gridResults = [];
        
        for (let i = 1; i <= 9; i++) {
            const result = await this.analyzeGrid(imageElement, i);
            gridResults.push(result);
        }
        
        // Find grid with highest disease confidence
        let maxConfidence = 0;
        let detectedGrid = null;
        
        gridResults.forEach(result => {
            if (result.topPrediction.disease !== 'normal' && 
                result.topPrediction.confidence > maxConfidence) {
                maxConfidence = result.topPrediction.confidence;
                detectedGrid = result;
            }
        });
        
        // If no disease found, return normal
        if (!detectedGrid) {
            detectedGrid = gridResults[4]; // Center grid
            detectedGrid.topPrediction = {
                disease: 'normal',
                confidence: 0.90,
                severity: 0
            };
        }
        
        return {
            detectedGrid: detectedGrid,
            allGrids: gridResults,
            timestamp: new Date().toISOString()
        };
    }
}

// Global instance
let aiModel = null;

// Initialize AI model on page load
async function initializeAIModel() {
    console.log('Initializing AI Model...');
    
    aiModel = new GIDiseaseAIModel();
    
    // Try to load model
    const loaded = await aiModel.loadModel();
    
    if (loaded) {
        console.log('✅ Real AI model loaded successfully!');
        showToast('AI Model loaded successfully!', 'success');
    } else {
        console.warn('⚠️ Running in demo mode - model files not found');
        showToast('Running in demo mode - for real predictions, add model files', 'warning');
    }
    
    return aiModel;
}

// Export for use in main script
if (typeof module !== 'undefined' && module.exports) {
    module.exports = { GIDiseaseAIModel, initializeAIModel };
}
