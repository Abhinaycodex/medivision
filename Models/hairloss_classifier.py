"""
MediVision Hair Loss Classification Model
==========================================
Detects hair loss conditions from scalp images using MobileNetV3.

Classes:
- Bald
- Not Bald

Author: MediVision Team
Date: November 2025
"""

import torch
import torch.nn as nn
from torchvision import models, transforms
from PIL import Image
import logging

logger = logging.getLogger(__name__)


class HairLossClassifier:
    """Hair loss detection model wrapper."""
    
    CLASS_NAMES = ['bald', 'notbald']
    
    # Additional info for each class
    CLASS_INFO = {
        'bald': {
            'name': 'Hair Loss Detected',
            'description': 'Significant hair thinning or baldness pattern detected',
            'severity': 'Requires attention',
            'recommendations': [
                'Consult a dermatologist or trichologist',
                'Consider hair loss treatments (Minoxidil, Finasteride)',
                'Check for underlying conditions (thyroid, iron deficiency)',
                'Improve diet (protein, biotin, vitamins)',
                'Manage stress levels'
            ]
        },
        'notbald': {
            'name': 'Healthy Hair',
            'description': 'No significant hair loss detected',
            'severity': 'Healthy',
            'recommendations': [
                'Maintain current hair care routine',
                'Use gentle shampoos',
                'Avoid excessive heat styling',
                'Eat a balanced diet rich in proteins and vitamins',
                'Regular scalp massage to promote circulation'
            ]
        }
    }
    
    def __init__(self, model_path='hairloss_model.pth', device='cpu'):
        """
        Initialize hair loss classifier.
        
        Args:
            model_path: Path to trained model weights
            device: 'cpu' or 'cuda'
        """
        self.device = torch.device(device)
        self.model = self._load_model(model_path)
        self.transform = self._get_transform()
        
    def _load_model(self, model_path):
        """Load the trained MobileNetV3 model."""
        model = models.mobilenet_v3_small(weights=None)
        model.classifier[3] = nn.Linear(model.classifier[3].in_features, 2)
        
        try:
            model.load_state_dict(torch.load(model_path, map_location=self.device))
            model.to(self.device)
            model.eval()
            logger.info("Hair loss model loaded successfully")
            return model
        except Exception as e:
            logger.error(f"Failed to load hair loss model: {e}")
            raise
    
    def _get_transform(self):
        """Get image preprocessing transforms."""
        return transforms.Compose([
            transforms.Resize((224, 224)),
            transforms.ToTensor(),
            transforms.Normalize([0.485, 0.456, 0.406], [0.229, 0.224, 0.225])
        ])
    
    def predict(self, image: Image.Image, return_top_k: int = 2) -> dict:
        """
        Predict hair loss condition from image.
        
        Args:
            image: PIL Image of scalp/hair
            return_top_k: Number of top predictions to return
            
        Returns:
            Dictionary with prediction results
        """
        try:
            # Preprocess image
            img_tensor = self.transform(image).unsqueeze(0).to(self.device)
            
            # Get prediction
            with torch.no_grad():
                outputs = self.model(img_tensor)
                probabilities = torch.nn.functional.softmax(outputs, dim=1)
                probs = probabilities[0].cpu().numpy()
            
            # Get top predictions
            top_indices = probs.argsort()[-return_top_k:][::-1]
            
            predictions = []
            for idx in top_indices:
                class_name = self.CLASS_NAMES[idx]
                class_info = self.CLASS_INFO[class_name]
                
                predictions.append({
                    'condition': class_info['name'],
                    'class_id': class_name,
                    'confidence': float(probs[idx]),  # Return as decimal (0-1) for consistency with other models
                    'confidence_percent': f"{float(probs[idx]) * 100:.2f}%",
                    'description': class_info['description'],
                    'severity': class_info['severity']
                })
            
            primary = predictions[0]
            
            # Generate user-friendly message (matching skin/dental format)
            condition_name = primary['condition']
            confidence = primary['confidence']
            
            if primary['class_id'] == 'bald' and confidence > 0.7:
                message = (f"Analysis complete: {condition_name} detected "
                          f"with {confidence:.1%} confidence. "
                          f"Consider consulting a dermatologist or trichologist for treatment options.")
            else:
                message = (f"Analysis complete: {condition_name} detected "
                          f"with {confidence:.1%} confidence. "
                          f"Continue maintaining your current hair care routine.")
            
            return {
                'success': True,
                'message': message,
                'primary_prediction': primary,
                'all_predictions': predictions,
                'recommendations': self.CLASS_INFO[primary['class_id']]['recommendations'],
                'model_info': {
                    'name': 'MobileNetV3 Hair Loss Classifier',
                    'accuracy': '~90%',
                    'classes': len(self.CLASS_NAMES)
                }
            }
            
        except Exception as e:
            logger.error(f"Prediction error: {e}")
            return {
                'success': False,
                'error': str(e)
            }


def get_hairloss_model(device='cpu'):
    """
    Convenience function to get hair loss model instance.
    
    Args:
        device: 'cpu' or 'cuda'
        
    Returns:
        HairLossClassifier instance
    """
    import os
    model_path = os.path.join(os.path.dirname(__file__), 'hairloss_model.pth')
    return HairLossClassifier(model_path=model_path, device=device)

