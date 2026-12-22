import cv2
import socket
import threading
import time
import csv
import os
import math
from datetime import datetime

import pynmea2
import pyttsx3
from ultralytics import YOLO


# =========================
# SETTINGS
# =========================

MODEL_PATH = r"C:\Users\admin\Desktop\AI_Road_Safety\dataset\Pothole.v1-raw.yolov8\runs\detect\train\weights\best.pt"

GPS_IP = "172.20.10.1"
GPS_PORT = 11123

CSV_FILE = r"C:\Users\admin\Desktop\AI_Road_Safety\pothole_locations.csv"

WARNING_DISTANCE = 500       # meters
WARNING_COOLDOWN = 20        # seconds


# =========================
# LOAD YOLO MODEL
# =========================

print("Loading YOLO model...")

model = YOLO(MODEL_PATH)

print("YOLO model loaded.")


# =========================
# GPS VARIABLES
# =========================

current_lat = None
current_lon = None

gps_lock = threading.Lock()


# =========================
# DISTANCE FUNCTION
# =========================

def calculate_distance(lat1, lon1, lat2, lon2):

    R = 6371000

    lat1 = math.radians(lat1)
    lon1 = math.radians(lon1)
    lat2 = math.radians(lat2)
    lon2 = math.radians(lon2)

    dlat = lat2 - lat1
    dlon = lon2 - lon1

    a = (
        math.sin(dlat / 2) ** 2
        + math.cos(lat1)
        * math.cos(lat2)
        * math.sin(dlon / 2) ** 2
    )

    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))

    return R * c


# =========================
# VOICE ALERT
# =========================

def speak(message):

    def voice():

        try:
            engine = pyttsx3.init()
            engine.setProperty("rate", 150)

            engine.say(message)
            engine.runAndWait()

            engine.stop()

        except Exception as e:
            print("Voice error:", e)

    threading.Thread(
        target=voice,
        daemon=True
    ).start()


# =========================
# GPS READER
# =========================

def gps_reader():

    global current_lat
    global current_lon

    while True:

        try:

            print("Connecting to GPS...")

            sock = socket.socket(
                socket.AF_INET,
                socket.SOCK_STREAM
            )

            sock.connect(
                (GPS_IP, GPS_PORT)
            )

            print("GPS connected.")

            buffer = ""

            while True:

                data = sock.recv(4096)

                if not data:
                    break

                buffer += data.decode(
                    "ascii",
                    errors="ignore"
                )

                lines = buffer.split("\n")

                buffer = lines[-1]

                for line in lines[:-1]:

                    line = line.strip()

                    if line.startswith("$GPRMC") or line.startswith("$GNRMC"):

                        try:

                            msg = pynmea2.parse(line)

                            if msg.status == "A":

                                with gps_lock:

                                    current_lat = float(
                                        msg.latitude
                                    )

                                    current_lon = float(
                                        msg.longitude
                                    )

                                print(
                                    f"GPS: {current_lat:.6f}, "
                                    f"{current_lon:.6f}"
                                )

                        except Exception:
                            pass

        except Exception as e:

            print("GPS connection error:", e)
            print("Trying again...")

            time.sleep(3)


# =========================
# CREATE CSV
# =========================

if not os.path.exists(CSV_FILE):

    with open(
        CSV_FILE,
        "w",
        newline=""
    ) as file:

        writer = csv.writer(file)

        writer.writerow(
            [
                "Date_Time",
                "Latitude",
                "Longitude"
            ]
        )


# =========================
# SAVE POTHOLE LOCATION
# =========================

def save_pothole(lat, lon):

    with open(
        CSV_FILE,
        "a",
        newline=""
    ) as file:

        writer = csv.writer(file)

        writer.writerow(
            [
                datetime.now().strftime(
                    "%Y-%m-%d %H:%M:%S"
                ),
                f"{lat:.6f}",
                f"{lon:.6f}"
            ]
        )

    print("Pothole GPS location saved.")


# =========================
# START GPS THREAD
# =========================

gps_thread = threading.Thread(
    target=gps_reader,
    daemon=True
)

gps_thread.start()


# =========================
# START CAMERA
# =========================

cap = cv2.VideoCapture(0)

if not cap.isOpened():

    print("Cannot access webcam.")
    exit()

print()
print("==============================")
print("AI ROAD SAFETY SYSTEM STARTED")
print("==============================")
print("Press Q to quit.")
print()


last_pothole_time = 0


# =========================
# MAIN LOOP
# =========================

while True:

    ret, frame = cap.read()

    if not ret:

        print("Cannot read webcam.")
        break


    results = model(
        frame,
        conf=0.35,
        verbose=False
    )

    annotated = results[0].plot()


    # Check if pothole detected

    pothole_detected = False

    for box in results[0].boxes:

        pothole_detected = True
        break


    if pothole_detected:

        current_time = time.time()

        # Prevent repeated alerts

        if current_time - last_pothole_time >= WARNING_COOLDOWN:

            with gps_lock:

                lat = current_lat
                lon = current_lon


            if lat is not None and lon is not None:

                print()
                print("POTHOLE DETECTED")

                print(
                    f"Current GPS: "
                    f"{lat:.6f}, {lon:.6f}"
                )


                save_pothole(
                    lat,
                    lon
                )


                speak(
                    "Warning! Pothole detected. Please drive carefully."
                )


                last_pothole_time = current_time

            else:

                print(
                    "Pothole detected, but GPS not available."
                )


    cv2.imshow(
        "AI Road Safety - YOLOv8",
        annotated
    )


    key = cv2.waitKey(1) & 0xFF

    if key == ord("q"):

        break


# =========================
# CLEAN UP
# =========================

cap.release()

cv2.destroyAllWindows()

print()
print("AI Road Safety System stopped.")