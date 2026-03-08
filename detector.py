import torch
import timm
from PIL import Image
from torchvision import transforms


class DeepFakeDetector:

    def __init__(self):

        # Binary classifier model
        self.model = timm.create_model("resnet50", pretrained=True)

        # Modify final layer for 2 classes (REAL / FAKE)
        self.model.fc = torch.nn.Linear(self.model.fc.in_features, 2)

        self.model.eval()

        self.transform = transforms.Compose([
            transforms.Resize((224,224)),
            transforms.ToTensor(),
        ])

    def predict(self, image):

        image = image.convert("RGB")
        img_tensor = self.transform(image).unsqueeze(0)

        with torch.no_grad():
            outputs = self.model(img_tensor)

        probs = torch.softmax(outputs, dim=1)

        confidence, predicted = torch.max(probs, 1)

        if predicted.item() == 1:
            label = "FAKE"
        else:
            label = "REAL"

        return label, confidence.item(), None, None, None, None