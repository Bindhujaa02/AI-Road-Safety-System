
from ultralytics import YOLO
import cv2

model = YOLO(
    r"C:\Users\admin\Desktop\AI_Road_Safety\dataset\Pothole.v1-raw.yolov8\runs\detect\train\weights\best.pt"
)

cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Cannot access webcam")
    exit()

print("Webcam started. Press Q to quit.")

while True:
    ret, frame = cap.read()

    if not ret:
        print("Cannot read webcam")
        break

    results = model(frame, conf=0.35, verbose=False)
    print("Inference time:", results[0].speed["inference"], "ms")
    annotated = results[0].plot()

    cv2.imshow("YOLOv8 Pothole Detection", annotated)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
