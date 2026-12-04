
import cv2
from ultralytics import YOLO

model = YOLO("best.pt")

def detect_objects(image_path):

    image = cv2.imread(image_path)

    if image is None:
        raise ValueError("Image could not be loaded.")

    results = model.predict(
        source=image,
        conf=0.25,
        iou=0.45,
        imgsz=960,
        agnostic_nms=True,
        verbose=False
    )

    detections = []

    for result in results:
        for box in result.boxes:

            class_id = int(box.cls[0])
            class_name = model.names[class_id]

            confidence = float(box.conf[0])

            x1, y1, x2, y2 = map(
                int,
                box.xyxy[0].tolist()
            )

            cropped_image = image[y1:y2, x1:x2].copy()

            detections.append({
                "id": len(detections) + 1,
                "class_name": class_name,
                "confidence": confidence,
                "coordinates": [x1, y1, x2, y2],
                "cropped_image": cropped_image
                })


    annotated_image = image.copy()

    for detection in detections:

        x1, y1, x2, y2 = detection["coordinates"]

        cv2.rectangle(
            annotated_image,
            (x1, y1),
            (x2, y2),
            (0, 255, 255),
            2
        )

        label = (
            f"Object {detection['id']} - "
            f"{detection['class_name']}"
        )

        cv2.putText(
            annotated_image,
            label,
            (x1, max(y1 - 10, 15)),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.5,
            (0, 255, 255),
            2
        )

    return annotated_image, detections


