import csv
import math
import os
import socket
import threading
import time
import pyttsx3
import pynmea2

# =========================
# SETTINGS
# =========================

GPS_IP = "172.20.10.1"
GPS_PORT = 11123

CSV_FILE = r"C:\Users\admin\Desktop\AI_Road_Safety\pothole_locations.csv"

WARNING_DISTANCE = 500
WARNING_COOLDOWN = 20


# =========================
# GPS VARIABLES
# =========================

current_lat = None
current_lon = None


# =========================
# DISTANCE CALCULATION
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
        +
        math.cos(lat1)
        * math.cos(lat2)
        * math.sin(dlon / 2) ** 2
    )

    c = 2 * math.atan2(
        math.sqrt(a),
        math.sqrt(1 - a)
    )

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
# LOAD SAVED POTHOLES
# =========================

def load_potholes():

    potholes = []

    if not os.path.exists(CSV_FILE):

        print("Pothole CSV file not found.")
        return potholes

    with open(
        CSV_FILE,
        "r",
        newline=""
    ) as file:

        reader = csv.DictReader(file)

        for row in reader:

            try:

                lat = float(row["Latitude"])
                lon = float(row["Longitude"])

                potholes.append(
                    (lat, lon)
                )

            except Exception:
                pass

    return potholes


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

                    if (
                        line.startswith("$GPRMC")
                        or
                        line.startswith("$GNRMC")
                    ):

                        try:

                            msg = pynmea2.parse(line)

                            if msg.status == "A":

                                current_lat = float(
                                    msg.latitude
                                )

                                current_lon = float(
                                    msg.longitude
                                )

                        except Exception:
                            pass

        except Exception as e:

            print("GPS connection error.")
            print("Retrying...")

            time.sleep(3)


# =========================
# START GPS THREAD
# =========================

gps_thread = threading.Thread(
    target=gps_reader,
    daemon=True
)

gps_thread.start()


print()
print("==============================")
print("AI ROAD SAFETY DISTANCE TEST")
print("==============================")
print("Waiting for GPS...")
print()


last_warning_time = 0


# =========================
# MAIN LOOP
# =========================

while True:

    time.sleep(3)

    if (
        current_lat is None
        or
        current_lon is None
    ):
        continue

    potholes = load_potholes()

    if len(potholes) == 0:

        print("No saved pothole locations found.")
        continue


    nearest_distance = None


    # Find nearest saved pothole

    for pothole_lat, pothole_lon in potholes:

        distance = calculate_distance(
            current_lat,
            current_lon,
            pothole_lat,
            pothole_lon
        )

        if (
            nearest_distance is None
            or
            distance < nearest_distance
        ):

            nearest_distance = distance


    print(
        f"Current GPS: "
        f"{current_lat:.6f}, "
        f"{current_lon:.6f} | "
        f"Nearest pothole: "
        f"{nearest_distance:.1f} m"
    )


    # =========================
    # 500 METER WARNING
    # =========================

    current_time = time.time()

    if (
        nearest_distance <= WARNING_DISTANCE
        and
        current_time - last_warning_time
        >= WARNING_COOLDOWN
    ):

        distance_m = int(
            nearest_distance
        )

        message = (
            f"Warning! Pothole detected "
            f"{distance_m} meters away. "
            f"Please drive carefully."
        )

        print()
        print("WARNING!")
        print(message)
        print()

        speak(message)

        last_warning_time = current_time