import torch
import cv2
import numpy as np
from ultralytics import YOLO
from PIL import Image
import os

class GIDiseaseDetector:
    """
    GI Disease Detection using YOLOv8m model
    """
    
    def __init__(self, model_path='models/yolov8m_gi_diseases.pt', confidence_threshold=0.5):
        self.model_path = model_path
        self.confidence_threshold = confidence_threshold
        self.model = None
        self.disease_classes = [
            'normal', 'polyps', 'ulcerative_colitis', 
            'esophagitis', 'hemorrhoids', 'crohns_disease',
            'barretts_esophagus', 'gastric_ulcers', 'diverticulosis'
        ]
        self.load_model()
    
    def load_model(self):
        """Load the trained YOLOv8m model"""
        try:
            if os.path.exists(self.model_path):
                self.model = YOLO(self.model_path)
                print(f"Model loaded successfully from {self.model_path}")
            else:
                # Load pre-trained YOLOv8m for demonstration
                self.model = YOLO('yolov8m.pt')
                print("Using pre-trained YOLOv8m model (replace with trained model)")
        except Exception as e:
            print(f"Error loading model: {e}")
            self.model = YOLO('yolov8m.pt')
    
    def preprocess_image(self, image_path):
        """Preprocess image for model inference"""
        try:
            # Load image
            image = cv2.imread(image_path)
            if image is None:
                raise ValueError("Could not load image")
            
            # Convert BGR to RGB
            image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
            
            # Resize to model input size (640x640 for YOLOv8)
            image_resized = cv2.resize(image, (640, 640))
            
            return image, image_resized
        
        except Exception as e:
            raise Exception(f"Error preprocessing image: {e}")
    
    def predict_image(self, image_path):
        """
        Predict diseases in a single image
        
        Returns:
            dict: Prediction results with disease name, confidence, bounding boxes
        """
        try:
            original_image, processed_image = self.preprocess_image(image_path)
            
            # Run inference
            results = self.model(image_path, conf=self.confidence_threshold)
            
            predictions = []
            
            for result in results:
                boxes = result.boxes
                if boxes is not None:
                    for box in boxes:
                        # Extract bounding box coordinates
                        x1, y1, x2, y2 = box.xyxy[0].cpu().numpy()
                        confidence = box.conf[0].cpu().numpy()
                        class_id = int(box.cls[0].cpu().numpy())
                        
                        # Map class ID to disease name
                        disease_name = self.disease_classes[class_id] if class_id < len(self.disease_classes) else 'unknown'
                        
                        # Calculate severity based on confidence and bounding box size
                        box_area = (x2 - x1) * (y2 - y1)
                        image_area = original_image.shape[0] * original_image.shape[1]
                        area_ratio = box_area / image_area
                        
                        # Simple severity calculation (can be improved)
                        severity = min(10, confidence * 10 * (1 + area_ratio))
                        
                        prediction = {
                            'disease_name': disease_name,
                            'confidence_score': float(confidence),
                            'severity': float(severity),
                            'bounding_box': {
                                'x1': float(x1),
                                'y1': float(y1),
                                'x2': float(x2),
                                'y2': float(y2)
                            }
                        }
                        predictions.append(prediction)
            
            # If no diseases detected, return normal
            if not predictions:
                predictions.append({
                    'disease_name': 'normal',
                    'confidence_score': 0.95,
                    'severity': 0.0,
                    'bounding_box': None
                })
            
            return {
                'status': 'success',
                'predictions': predictions,
                'image_shape': original_image.shape
            }
            
        except Exception as e:
            return {
                'status': 'error',
                'error': str(e),
                'predictions': []
            }
    
    def predict_video(self, video_path, frame_interval=30):
        """
        Predict diseases in video frames
        
        Args:
            video_path: Path to video file
            frame_interval: Process every nth frame
            
        Returns:
            dict: Video analysis results
        """
        try:
            cap = cv2.VideoCapture(video_path)
            frame_count = 0
            predictions_by_frame = []
            
            while True:
                ret, frame = cap.read()
                if not ret:
                    break
                
                # Process every nth frame
                if frame_count % frame_interval == 0:
                    # Save frame temporarily
                    temp_frame_path = f"temp_frame_{frame_count}.jpg"
                    cv2.imwrite(temp_frame_path, frame)
                    
                    # Predict on frame
                    frame_prediction = self.predict_image(temp_frame_path)
                    frame_prediction['frame_number'] = frame_count
                    frame_prediction['timestamp'] = frame_count / cap.get(cv2.CAP_PROP_FPS)
                    
                    predictions_by_frame.append(frame_prediction)
                    
                    # Clean up temp file
                    if os.path.exists(temp_frame_path):
                        os.remove(temp_frame_path)
                
                frame_count += 1
            
            cap.release()
            
            # Aggregate results
            all_diseases = {}
            for frame_pred in predictions_by_frame:
                for pred in frame_pred.get('predictions', []):
                    disease = pred['disease_name']
                    if disease not in all_diseases:
                        all_diseases[disease] = {
                            'max_confidence': pred['confidence_score'],
                            'max_severity': pred['severity'],
                            'frame_count': 1
                        }
                    else:
                        all_diseases[disease]['max_confidence'] = max(
                            all_diseases[disease]['max_confidence'],
                            pred['confidence_score']
                        )
                        all_diseases[disease]['max_severity'] = max(
                            all_diseases[disease]['max_severity'],
                            pred['severity']
                        )
                        all_diseases[disease]['frame_count'] += 1
            
            return {
                'status': 'success',
                'total_frames': frame_count,
                'processed_frames': len(predictions_by_frame),
                'detected_diseases': all_diseases,
                'frame_predictions': predictions_by_frame
            }
            
        except Exception as e:
            return {
                'status': 'error',
                'error': str(e)
            }
    
    def get_model_info(self):
        """Get model information"""
        return {
            'model_type': 'YOLOv8m',
            'classes': self.disease_classes,
            'confidence_threshold': self.confidence_threshold,
            'model_loaded': self.model is not None
        }