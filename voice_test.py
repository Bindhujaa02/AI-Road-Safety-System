import pyttsx3

engine = pyttsx3.init()
engine.setProperty("rate", 150)

engine.say("Warning! Pothole detected ahead. Please drive carefully.")
engine.runAndWait()