import pyttsx3
import time

# Initialize voice engine
engine = pyttsx3.init()

# Set voice speed
engine.setProperty("rate", 160)


def speak(message):
    print("🔊", message)
    engine.say(message)
    engine.runAndWait()


print("=" * 50)
print("      AI ROAD SAFETY ALERT SYSTEM")
print("=" * 50)

print("\n🚗 Vehicle simulation started...")
print("📍 One accident-prone area detected ahead.")

# Simulated distance values
distances = [500, 200, 50]

for distance in distances:

    print("\n" + "-" * 50)
    print(f"📍 Distance to accident-prone area: {distance} meters")

    if distance == 500:
        print("🟡 WARNING")
        speak("Warning. Accident-prone area ahead in 500 meters.")

    elif distance == 200:
        print("🟠 CAUTION")
        speak("Caution. Accident-prone area ahead in 200 meters.")

    elif distance == 50:
        print("🔴 DANGER")
        speak("Danger zone ahead. Please slow down.")

    time.sleep(3)

print("\n" + "=" * 50)
print("🚨 Vehicle has entered the accident-prone area.")
print("=" * 50)

speak("You are entering an accident-prone area. Please drive carefully.")