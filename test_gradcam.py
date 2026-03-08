from detector import DeepFakeDetector
from gradcam import generate_heatmap
from PIL import Image
import cv2

# Load detector
detector = DeepFakeDetector()

# Load image
image = Image.open("test.jpg")

# Run prediction
prediction, confidence, model, image_tensor, image_np, target_layer = detector.predict(image)

# Generate heatmap
heatmap = generate_heatmap(model, image_tensor, image_np, target_layer)

# Save heatmap
cv2.imwrite("heatmap_result.jpg", heatmap)

print("Prediction:", prediction)
print("Confidence:", confidence)
print("Heatmap saved as heatmap_result.jpg")