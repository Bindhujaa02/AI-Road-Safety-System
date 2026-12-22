from ultralytics import YOLO
import cv2
import pyttsx3
import socket
import pynmea2
import threading
import time
import csv
import os

# YOLO model
model = YOLO(
    r"C:\Users\admin\Desktop\AI_Road_Safety\dataset\Pothole.v1-raw.yolov8\runs\detect\train\weights\best.pt"
)

# Voice
engine = pyttsx3.init()
engine.setProperty("rate", 150)

# GPS
GPS_IP = "172.20.10.1"
GPS_PORT = 11123

latitude = None
longitude = None


# GPS reader
def gps_reader():
    global latitude, longitude

    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.connect((GPS_IP, GPS_PORT))

        print("GPS connected.")

        buffer = ""

        while True:
            data = sock.recv(4096).decode("ascii", errors="ignore")
            buffer += data

            while "\n" in buffer:
                line, buffer = buffer.split("\n", 1)
                line = line.strip()

                if line.startswith("$GPRMC") or line.startswith("$GNRMC"):
                    try:
                        msg = pynmea2.parse(line)

                        if msg.latitude and msg.longitude:
                            latitude = msg.latitude
                            longitude = msg.longitude

                    except:
                        pass

    except Exception as e:
        print("GPS connection error:", e)


# Voice alert
def voice_alert():
    engine.say(
        "Warning! Pothole detected. Please drive carefully."
    )
    engine.runAndWait()


# Create CSV file
csv_file = "pothole_locations.csv"

if not os.path.exists(csv_file):
    with open(csv_file, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([
            "Date_Time",
            "Latitude",
            "Longitude"
        ])

print("Pothole GPS logging system started.")

# Start GPS
gps_thread = threading.Thread(
    target=gps_reader,
    daemon=True
)

gps_thread.start()

# Camera
cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Cannot access webcam")
    exit()

last_alert = 0

print("Camera started. Press Q to quit.")

while True:

    ret, frame = cap.read()

    if not ret:
        print("Cannot read webcam")
        break

    results = model(frame, conf=0.35, verbose=False)

    annotated = results[0].plot()

    # Pothole detected
    if len(results[0].boxes) > 0:

        if time.time() - last_alert > 5:

            # Check GPS
            if latitude is not None and longitude is not None:

                current_time = time.strftime(
                    "%Y-%m-%d %H:%M:%S"
                )

                # Save GPS location
                with open(
                    csv_file,
                    "a",
                    newline=""
                ) as file:

                    writer = csv.writer(file)

                    writer.writerow([
                        current_time,
                        latitude,
                        longitude
                    ])

                print("\nPOTHOLE DETECTED")
                print("Latitude :", latitude)
                print("Longitude:", longitude)
                print("Location saved to pothole_locations.csv")

            else:

                print("\nPOTHOLE DETECTED")
                print("GPS not available.")

            # Voice
            threading.Thread(
                target=voice_alert,
                daemon=True
            ).start()

            last_alert = time.time()

    cv2.imshow(
        "AI Road Safety - GPS Pothole Logger",
        annotated
    )

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break


cap.release()
cv2.destroyAllWindows()

print("System stopped.")