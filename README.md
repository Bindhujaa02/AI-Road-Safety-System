# 🚦 AI-Powered Accident-Prone Area Detection and Road Safety Alert System

An AI-based road safety monitoring prototype that detects potholes using YOLOv8, captures GPS coordinates, provides voice alerts, and displays recorded pothole detections on a live web dashboard.

## 📌 Project Overview

Poor road conditions, especially potholes, can create dangerous driving situations. This project uses computer vision and GPS integration to identify potholes and record their approximate locations.

The system combines real-time pothole detection, GPS tracking, voice notifications, cloud database storage, and a Streamlit dashboard to support road hazard monitoring.

## ✨ Key Features

- **AI Pothole Detection:** Detects potholes using a custom-trained YOLOv8 model.
- **Live Webcam Monitoring:** Processes live camera frames for pothole detection.
- **GPS Tracking:** Captures the current GPS coordinates when a pothole is detected.
- **Voice Alerts:** Provides automatic audio notifications during detection.
- **Local Data Logging:** Stores detection timestamps and GPS coordinates in CSV format.
- **Cloud Database:** Uploads detection records to Supabase.
- **Live Dashboard:** Displays detection statistics, approximate map locations, and detection history.
- **Automatic Refresh:** Updates the dashboard every 10 seconds.

## 🛠️ Technologies Used

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Deep Learning | YOLOv8 |
| Computer Vision | OpenCV |
| GPS | GPS2IP Lite, NMEA |
| Voice Alerts | pyttsx3 |
| Cloud Database | Supabase |
| Dashboard | Streamlit |
| Data Processing | Pandas |
| Version Control | Git and GitHub |

## 🏗️ System Architecture

1. **Video Input:** A webcam captures live road footage.
2. **AI Detection:** The trained YOLOv8 model processes video frames and identifies potholes.
3. **GPS Integration:** The system reads the current GPS coordinates.
4. **Voice Notification:** An audio alert is triggered when a pothole is detected.
5. **Data Storage:** Detection time and GPS coordinates are stored in CSV and uploaded to Supabase.
6. **Visualization:** The Streamlit dashboard retrieves cloud records and displays statistics, map points, and detection history.

## 📂 Project Structure

```text
AI-Road-Safety-System/
│
├── accident_zone/          # Accident-prone area analysis
├── model/
│   └── best.pt             # Trained YOLOv8 model
│
├── app.py                  # Streamlit dashboard
├── gps_yolo_voice.py       # Integrated AI, GPS and voice system
├── camera_test.py          # Camera testing
├── webcam_test.py          # Webcam testing
├── voice_test.py           # Voice alert testing
├── yolo_voice.py           # YOLO detection with voice alerts
├── pothole_gps.py          # Pothole GPS logging
├── distance_test.py        # Distance testing
├── distance_warning.py     # Distance warning prototype
├── merge_rdd.py            # Dataset preparation
├── supabase_test.py        # Supabase connectivity testing
├── requirements.txt        # Python dependencies
├── .gitignore              # Git ignored files
└── README.md               # Project documentation
```

**Local development files not included in GitHub:**
- `dataset/` – Training and validation dataset
- `runs/` – Model training results
- `images/` and `labels/` – Local image and annotation files
- `test_videos/` – Testing videos
- `Lenv/` – Local Python environment
- `.env` – Private Supabase credentials
- `pothole_locations.csv` – Local GPS detection records
- `yolov8n.pt` – Base YOLOv8 model weights

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Bindhujaa02/AI-Road-Safety-System.git
cd AI-Road-Safety-System
```

### 2. Create a Python Environment

```bash
conda create -n road-safety python=3.11
conda activate road-safety
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Supabase

Create a Supabase project and configure the following environment variables in a local `.env` file:

```env
SUPABASE_URL=your_supabase_project_url
SUPABASE_KEY=your_supabase_secret_key
```

Never upload `.env` or expose database secret keys on GitHub.

Create a table named `pothole_detections` with fields for detection time, latitude, longitude, and detection source.

### 5. Run the Detection System

Connect the GPS source and webcam, configure the GPS connection settings, and execute:

```bash
python gps_yolo_voice.py
```

### 6. Run the Dashboard

```bash
streamlit run app.py
```

## 🌐 Deployment

**Live Dashboard:** https://ai-road-safety-bindhujaa.streamlit.app/

**GitHub Repository:** https://github.com/Bindhujaa02/AI-Road-Safety-System

The dashboard is deployed using Streamlit Community Cloud and retrieves detection records from Supabase.

## 📊 Project Output

The system provides:

- Real-time pothole detection through a webcam.
- Voice notifications during pothole detection.
- GPS-tagged detection records.
- Cloud-based detection history.
- Approximate pothole location visualization.
- Detection-count-based prototype risk grouping.

## ⚠️ Limitations

- GPS coordinates represent the device's current location at detection time, not the exact physical position of a pothole ahead of the vehicle.
- Detection accuracy depends on lighting, camera quality, viewing angle, and model performance.
- Prototype risk levels are based on grouped detection counts and do not represent verified accident probabilities.
- The system requires suitable camera and GPS connectivity for live operation.

## 🚀 Future Enhancements

- Improve pothole detection accuracy with larger and more diverse datasets.
- Add distance estimation and forward hazard warning.
- Integrate historical road accident datasets.
- Improve accident-prone zone analysis using verified road safety data.
- Develop a mobile-friendly monitoring interface.

## 👩‍💻 Project Team

- Bindhujaa S
- Obelesh
- Harshana

**Department:** Artificial Intelligence and Data Science

**Institution:** Saveetha Engineering College

---

*Developed as an academic project to explore AI-based road hazard detection and road safety monitoring.*
