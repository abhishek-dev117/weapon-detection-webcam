"""
webcam_demo.py - Standalone script for weapon detection using YOLOv8 and webcam
"""
import cv2
import winsound
from ultralytics import YOLO
import numpy as np

# Load YOLOv8 model (pretrained on COCO, but you can fine-tune for weapons)
model = YOLO('yolov8n.pt')  # Use yolov8n.pt for speed, or yolov8s.pt/yolov8m.pt for accuracy

# Define weapon classes (COCO: 67=cell phone, 73=knife, 74=spoon, 75=fork, 76=knife, 77=scissors, 85=gun)
WEAPON_CLASSES = ['knife', 'scissors', 'gun']

# Open webcam
cap = cv2.VideoCapture(0)
if not cap.isOpened():
    print("Error: Could not open webcam.")
    exit()

print("Starting weapon detection. Press 'q' to quit.")

while True:
    ret, frame = cap.read()
    if not ret:
        break

    # Run YOLOv8 inference
    results = model(frame)
    weapon_found = False

    for result in results:
        boxes = result.boxes
        for box in boxes:
            cls_id = int(box.cls[0])
            conf = float(box.conf[0])
            label = model.names[cls_id]
            if label in WEAPON_CLASSES and conf > 0.4:
                weapon_found = True
                x1, y1, x2, y2 = map(int, box.xyxy[0])
                cv2.rectangle(frame, (x1, y1), (x2, y2), (0,0,255), 2)
                cv2.putText(frame, f'{label} {conf:.2f}', (x1, y1-10), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0,0,255), 2)

    if weapon_found:
        cv2.putText(frame, 'WEAPON DETECTED!', (20,40), cv2.FONT_HERSHEY_SIMPLEX, 1.2, (0,0,255), 3)
        print("Weapon detected!")
        winsound.Beep(1000, 500)  # Frequency=1000Hz, Duration=500ms

    cv2.imshow('Weapon Detection - Webcam', frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
