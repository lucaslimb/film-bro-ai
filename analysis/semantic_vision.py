from transformers import DetrImageProcessor, DetrForObjectDetection
from PIL import Image
import torch
import cv2


class SemanticVision:
    CONFIDENCE_THRESHOLD = 0.75

    def __init__(self):
        self.processor = DetrImageProcessor.from_pretrained(
            "facebook/detr-resnet-50"
        )
        self.model = DetrForObjectDetection.from_pretrained(
            "facebook/detr-resnet-50"
        )
        self.model.eval()

    def analyze(self, frame):
        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        image = Image.fromarray(rgb)

        inputs = self.processor(images=image, return_tensors="pt")

        with torch.no_grad():
            outputs = self.model(**inputs)

        target_sizes = torch.tensor([image.size[::-1]])
        results = self.processor.post_process_object_detection(
            outputs,
            threshold=self.CONFIDENCE_THRESHOLD,
            target_sizes=target_sizes
        )[0]

        # Aggregate detections: keep highest confidence per label
        best = {}
        for score, label_id in zip(results["scores"], results["labels"]):
            label = self.model.config.id2label[label_id.item()]
            confidence = float(score)
            if label not in best or confidence > best[label]:
                best[label] = confidence

        # Sort by confidence descending
        detected = sorted(
            [{"label": label, "confidence": round(conf, 3)}
             for label, conf in best.items()],
            key=lambda x: x["confidence"],
            reverse=True
        )

        return {"detected_objects": detected}