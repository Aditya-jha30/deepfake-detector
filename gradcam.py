# gradcam.py
# Member 2 - Explainability (Grad-CAM Heatmap)

import cv2
import numpy as np
import torch
from pytorch_grad_cam import GradCAM
from pytorch_grad_cam.utils.image import show_cam_on_image


# -------------------------------------------
# Generate GradCAM heatmap
# -------------------------------------------
def generate_heatmap(model, image_tensor, image_np, target_layer):

    """
    model: trained deepfake detection model
    image_tensor: processed image tensor for the model
    image_np: original image in numpy format
    target_layer: last convolution / transformer layer
    """

    cam = GradCAM(model=model, target_layers=[target_layer])

    # Generate grayscale heatmap
    grayscale_cam = cam(input_tensor=image_tensor)

    grayscale_cam = grayscale_cam[0]

    # Overlay heatmap on image
    visualization = show_cam_on_image(image_np, grayscale_cam, use_rgb=True)

    return visualization


# -------------------------------------------
# Overlay heatmap on original image
# -------------------------------------------
def overlay_heatmap(original_image, heatmap):

    heatmap = cv2.resize(
        heatmap,
        (original_image.shape[1], original_image.shape[0])
    )

    blended = cv2.addWeighted(original_image, 0.6, heatmap, 0.4, 0)

    return blended


# -------------------------------------------
# Create explanation text
# -------------------------------------------
def explain_prediction(prediction, confidence):

    if prediction == "Fake":
        explanation = (
            f"Prediction: FAKE\n"
            f"Confidence: {confidence:.2f}\n\n"
            "Highlighted regions show where the model detected "
            "possible deepfake artifacts such as unnatural textures "
            "or inconsistencies in facial features."
        )

    else:
        explanation = (
            f"Prediction: REAL\n"
            f"Confidence: {confidence:.2f}\n\n"
            "The model did not detect strong deepfake patterns. "
            "Highlighted regions show areas the AI considered "
            "while verifying image authenticity."
        )

    return explanation