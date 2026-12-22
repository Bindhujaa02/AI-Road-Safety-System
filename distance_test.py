import csv
import math


def calculate_distance(lat1, lon1, lat2, lon2):

    R = 6371000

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

    c = 2 * math.atan2(
        math.sqrt(a),
        math.sqrt(1 - a)
    )

    return R * c


# Read saved pothole location
with open("pothole_locations.csv", "r") as file:

    rows = list(csv.DictReader(file))


if len(rows) == 0:

    print("No pothole locations found.")

else:

    pothole = rows[-1]

    pothole_lat = float(pothole["Latitude"])
    pothole_lon = float(pothole["Longitude"])

    print("\nSaved pothole:")
    print("Latitude :", pothole_lat)
    print("Longitude:", pothole_lon)

    # Test current position
    # Change these two values later to your live GPS.
    current_lat = pothole_lat + 0.001
    current_lon = pothole_lon

    distance = calculate_distance(
        current_lat,
        current_lon,
        pothole_lat,
        pothole_lon
    )

    print("\nCurrent position:")
    print("Latitude :", current_lat)
    print("Longitude:", current_lon)

    print("\nDistance to pothole:")
    print(round(distance, 2), "meters")

    if distance <= 50:
        print("WARNING: Pothole is very close!")

    elif distance <= 200:
        print("WARNING: Pothole within 200 meters!")

    elif distance <= 500:
        print("WARNING: Pothole within 500 meters!")

    else:
        print("Pothole is more than 500 meters away.")