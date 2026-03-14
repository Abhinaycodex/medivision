from transformers import pipeline
from PIL import Image
import torch

# Load the classifier pipeline
classifier = pipeline("image-classification", model="prithivMLmods/tooth-agenesis-siglip2")

# Load your teeth image (replace with your file path)
image = Image.open("path/to/your/teeth_image.jpg")

# Run inference
results = classifier(image)
print(results)  # Outputs top predictions with scores, e.g., [{'label': 'Caries', 'score': 0.85}]