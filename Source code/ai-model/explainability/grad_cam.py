import cv2
import numpy as np
import torch
import torch.nn.functional as F
from PIL import Image
import matplotlib.pyplot as plt
import matplotlib.cm as cm

class GradCAM:
    """
    Grad-CAM implementation for explainable AI in medical image analysis
    """
    
    def __init__(self, model, target_layer_name='model.22'):
        self.model = model
        self.target_layer_name = target_layer_name
        self.gradients = None
        self.activations = None
        self.hooks = []
        
        # Register hooks
        self._register_hooks()
    
    def _register_hooks(self):
        """Register forward and backward hooks"""
        def forward_hook(module, input, output):
            self.activations = output
        
        def backward_hook(module, grad_input, grad_output):
            self.gradients = grad_output[0]
        
        # Find target layer and register hooks
        for name, module in self.model.named_modules():
            if name == self.target_layer_name:
                self.hooks.append(module.register_forward_hook(forward_hook))
                self.hooks.append(module.register_backward_hook(backward_hook))
                break
    
    def generate_cam(self, image_path, class_idx=None, save_path=None):
        """
        Generate Grad-CAM heatmap for given image
        
        Args:
            image_path: Path to input image
            class_idx: Target class index (if None, uses predicted class)
            save_path: Path to save heatmap image
            
        Returns:
            dict: Contains heatmap array, overlay image path, and metadata
        """
        try:
            # Load and preprocess image
            original_image = cv2.imread(image_path)
            original_image = cv2.cvtColor(original_image, cv2.COLOR_BGR2RGB)
            
            # Prepare image for model
            image = cv2.resize(original_image, (640, 640))
            image_tensor = torch.from_numpy(image).permute(2, 0, 1).float().unsqueeze(0) / 255.0
            
            # Forward pass
            self.model.eval()
            output = self.model(image_tensor)
            
            # Get predicted class if not specified
            if class_idx is None:
                class_idx = output.argmax(dim=1).item()
            
            # Backward pass
            self.model.zero_grad()
            class_score = output[0, class_idx]
            class_score.backward()
            
            # Generate CAM
            gradients = self.gradients[0]  # [C, H, W]
            activations = self.activations[0]  # [C, H, W]
            
            # Global average pooling of gradients
            weights = torch.mean(gradients, dim=(1, 2))  # [C]
            
            # Weighted combination of activation maps
            cam = torch.zeros(activations.shape[1:], dtype=torch.float32)
            for i, w in enumerate(weights):
                cam += w * activations[i]
            
            # Apply ReLU
            cam = F.relu(cam)
            
            # Normalize CAM
            cam = cam - cam.min()
            cam = cam / cam.max()
            
            # Resize CAM to original image size
            cam_resized = F.interpolate(
                cam.unsqueeze(0).unsqueeze(0),
                size=original_image.shape[:2],
                mode='bilinear',
                align_corners=False
            ).squeeze().numpy()
            
            # Create heatmap overlay
            heatmap = cm.jet(cam_resized)[:, :, :3]  # Remove alpha channel
            heatmap = (heatmap * 255).astype(np.uint8)
            
            # Create overlay
            overlay = cv2.addWeighted(original_image, 0.6, heatmap, 0.4, 0)
            
            # Save overlay if path provided
            overlay_path = save_path
            if save_path:
                # Create side-by-side comparison
                comparison = np.hstack([original_image, heatmap, overlay])
                cv2.imwrite(save_path, cv2.cvtColor(comparison, cv2.COLOR_RGB2BGR))
                overlay_path = save_path
            
            return {
                'status': 'success',
                'heatmap_array': cam_resized,
                'overlay_path': overlay_path,
                'predicted_class': class_idx,
                'confidence': float(torch.softmax(output, dim=1)[0, class_idx]),
                'explanation_method': 'grad_cam'
            }
            
        except Exception as e:
            return {
                'status': 'error',
                'error': str(e)
            }
    
    def generate_multiple_cams(self, image_path, top_k=3, save_dir=None):
        """
        Generate Grad-CAM for top-k predicted classes
        
        Args:
            image_path: Path to input image
            top_k: Number of top predictions to explain
            save_dir: Directory to save heatmaps
            
        Returns:
            list: List of CAM results for each class
        """
        try:
            results = []
            
            # Get model predictions
            image = cv2.imread(image_path)
            image = cv2.resize(image, (640, 640))
            image_tensor = torch.from_numpy(image).permute(2, 0, 1).float().unsqueeze(0) / 255.0
            
            with torch.no_grad():
                output = self.model(image_tensor)
                probabilities = torch.softmax(output, dim=1)[0]
                top_k_indices = torch.topk(probabilities, top_k).indices
            
            # Generate CAM for each top-k class
            for i, class_idx in enumerate(top_k_indices):
                save_path = None
                if save_dir:
                    save_path = f"{save_dir}/gradcam_class_{class_idx.item()}.jpg"
                
                cam_result = self.generate_cam(image_path, class_idx.item(), save_path)
                cam_result['rank'] = i + 1
                results.append(cam_result)
            
            return results
            
        except Exception as e:
            return [{
                'status': 'error',
                'error': str(e)
            }]
    
    def cleanup(self):
        """Remove hooks to prevent memory leaks"""
        for hook in self.hooks:
            hook.remove()
        self.hooks = []

class SimpleGradCAM:
    """
    Simplified Grad-CAM for YOLOv8 models (demonstration purposes)
    """
    
    def __init__(self):
        self.disease_classes = [
            'normal', 'polyps', 'ulcerative_colitis', 
            'esophagitis', 'hemorrhoids', 'crohns_disease',
            'barretts_esophagus', 'gastric_ulcers', 'diverticulosis'
        ]
    
    def generate_mock_heatmap(self, image_path, prediction_result, save_path=None):
        """
        Generate mock heatmap for demonstration
        (Replace with actual Grad-CAM when model is available)
        """
        try:
            # Load original image
            original_image = cv2.imread(image_path)
            original_image = cv2.cvtColor(original_image, cv2.COLOR_BGR2RGB)
            h, w = original_image.shape[:2]
            
            # Create mock heatmap based on bounding box
            heatmap = np.zeros((h, w), dtype=np.float32)
            
            # If there are predictions with bounding boxes
            if prediction_result.get('predictions'):
                for pred in prediction_result['predictions']:
                    bbox = pred.get('bounding_box')
                    if bbox:
                        x1, y1, x2, y2 = int(bbox['x1']), int(bbox['y1']), int(bbox['x2']), int(bbox['y2'])
                        # Scale coordinates to original image size
                        x1 = int(x1 * w / 640)
                        y1 = int(y1 * h / 640)
                        x2 = int(x2 * w / 640)
                        y2 = int(y2 * h / 640)
                        
                        # Create gaussian-like heatmap around bounding box
                        center_x, center_y = (x1 + x2) // 2, (y1 + y2) // 2
                        for i in range(h):
                            for j in range(w):
                                dist = np.sqrt((i - center_y)**2 + (j - center_x)**2)
                                if x1 <= j <= x2 and y1 <= i <= y2:
                                    heatmap[i, j] = max(heatmap[i, j], pred['confidence_score'] * np.exp(-dist/50))
            
            # Normalize heatmap
            if heatmap.max() > 0:
                heatmap = heatmap / heatmap.max()
            
            # Create colored heatmap
            heatmap_colored = cm.jet(heatmap)[:, :, :3]
            heatmap_colored = (heatmap_colored * 255).astype(np.uint8)
            
            # Create overlay
            overlay = cv2.addWeighted(original_image, 0.7, heatmap_colored, 0.3, 0)
            
            # Save if path provided
            if save_path:
                # Create comparison image
                comparison = np.hstack([original_image, heatmap_colored, overlay])
                cv2.imwrite(save_path, cv2.cvtColor(comparison, cv2.COLOR_RGB2BGR))
            
            return {
                'status': 'success',
                'heatmap_path': save_path,
                'explanation_method': 'mock_grad_cam',
                'heatmap_array': heatmap
            }
            
        except Exception as e:
            return {
                'status': 'error',
                'error': str(e)
            }