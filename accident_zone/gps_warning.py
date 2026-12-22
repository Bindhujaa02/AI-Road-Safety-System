import math
import time
import pyttsx3

# -----------------------------
# Voice setup
# -----------------------------
engine = pyttsx3.init()
engine.setProperty("rate", 160)

def speak(message):
    print("🔊 " + message)
    engine.say(message)
    engine.runAndWait()


# -----------------------------
# Accident-prone area
# -----------------------------
ACCIDENT_LAT = 13.0000
ACCIDENT_LON = 80.0000

# -----------------------------
# Simulated vehicle positions
# These represent the vehicle
# moving closer to the danger zone.
# -----------------------------
vehicle_positions = [
    (12.9955, 80.0000),
    (12.9982, 80.0000),
    (12.99955, 80.0000),
    (13.0000, 80.0000)
]


# -----------------------------
# Calculate distance
# -----------------------------
def calculate_distance(lat1, lon1, lat2, lon2):

    R = 6371000  # Earth radius in meters

    lat1 = math.radians(lat1)
    lat2 = math.radians(lat2)

    dlat = lat2 - lat1
    dlon = math.radians(lon2 - lon1)

    a = (
        math.sin(dlat / 2) ** 2
        + math.cos(lat1)
        * math.cos(lat2)
        * math.sin(dlon / 2) ** 2
    )

    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))

    return R * c


# -----------------------------
# Start system
# -----------------------------
print("=" * 55)
print("       AI ROAD SAFETY ALERT SYSTEM")
print("=" * 55)

print("\n📍 Accident-prone area registered.")
print("🚗 Vehicle movement simulation started.\n")


previous_level = None


for lat, lon in vehicle_positions:

    distance = calculate_distance(
        lat,
        lon,
        ACCIDENT_LAT,
        ACCIDENT_LON
    )

    distance = round(distance)

    print("-" * 55)
    print(f"🚗 Vehicle location: {lat}, {lon}")
    print(f"📍 Distance to accident zone: {distance} meters")

    # -----------------------------
    # Warning levels
    # -----------------------------

    if distance <= 50:

        level = "danger"

        print("🔴 DANGER")
        print("Accident-prone area is very close.")

        if previous_level != level:
            speak(
                "Danger zone ahead. "
                "Please slow down."
            )

    elif distance <= 200:

        level = "caution"

        print("🟠 CAUTION")

        if previous_level != level:
            speak(
                "Caution. Accident-prone area "
                "ahead in approximately 200 meters."
            )

    elif distance <= 500:

        level = "warning"

        print("🟡 WARNING")

        if previous_level != level:
            speak(
                "Warning. Accident-prone area "
                "ahead in approximately 500 meters."
            )

    else:

        level = "safe"

        print("🟢 SAFE")
        print("No immediate danger.")

    previous_level = level

    time.sleep(3)


print("\n" + "=" * 55)
print("🚨 VEHICLE ENTERED THE ACCIDENT-PRONE AREA")
print("=" * 55)

speak(
    "You are entering an accident-prone area. "
    "Please drive carefully."
)