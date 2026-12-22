from ultralytics import YOLO
import cv2
import pyttsx3
import time

model = YOLO(
    r"C:\Users\admin\Desktop\AI_Road_Safety\dataset\Pothole.v1-raw.yolov8\runs\detect\train\weights\best.pt"
)

engine = pyttsx3.init()
engine.setProperty("rate", 150)

cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Cannot access webcam")
    exit()

last_alert = 0

print("YOLO + Voice started. Press Q to quit.")

while True:
    ret, frame = cap.read()

    if not ret:
        print("Cannot read webcam")
        break

    results = model(frame, conf=0.35, verbose=False)

    annotated = results[0].plot()

    if len(results[0].boxes) > 0:

        print("POTHOLE DETECTED!")

        if time.time() - last_alert > 5:

            print("VOICE ALERT STARTED")

            engine.say(
                "Warning! Pothole detected. Please drive carefully."
            )

            engine.runAndWait()

            print("VOICE ALERT FINISHED")

            last_alert = time.time()

    cv2.imshow(
        "AI Road Safety - Pothole Detection",
        annotated
    )

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()